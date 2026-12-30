#!/usr/bin/env python3
"""The Aspire stack of one feature worktree, on that feature's slot.

    python3 <root>/.claude/workflow/stack.py <slug> up [--no-wait]   preflight, shift the ports, start, wait for health
    python3 <root>/.claude/workflow/stack.py <slug> down [--purge] [--prune]
                                                                    stop, kill what the worktree left, remove its containers,
                                                                    revert the shift (--purge: also its volumes; --prune: dangling
                                                                    Docker volumes when nothing else runs)
    python3 <root>/.claude/workflow/stack.py <slug> status           what is up and what answers
    python3 <root>/.claude/workflow/stack.py <slug> revert           undo the port shift without touching the stack
    python3 <root>/.claude/workflow/stack.py <slug> preflight        the orphan sweep alone

Every port of the slot is `base + slot*100` (state.js `ports`), applied as uncommitted edits to eight files of the
worktree and reverted by `down`; the committer refuses to commit them. Secrets shared by every worktree live in
secrets/secrets.json next to this file: the Anthropic key, the Postgres password and the two python-runtime consumer
tokens. Sharing the tokens is what lets a second stack reuse the python-runtime container instead of recreating it.
The stack runs detached from the shell that started it; the log is features/<slug>/stack.log.
"""
import json
import os
import re
import secrets as secretlib
import signal
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path("/home/andres/Helios/titration")
WORKFLOW = Path(__file__).resolve().parent
SECRETS = WORKFLOW / "secrets" / "secrets.json"
# The newest installed Node 26 (a pinned patch version broke `up` when nvm moved to 26.13.1, 2026-11-20).
NODE_BIN = max(
    Path("/home/andres/.nvm/versions/node").glob("v26.*"),
    key=lambda d: tuple(int(n) for n in d.name[1:].split(".")),
) / "bin"
PATH = (
    f"{NODE_BIN}:/home/andres/.dotnet:/home/andres/.dotnet/tools:"
    f"{ROOT}/.claude/toolchain/bin:/home/andres/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"
)
ENV = {
    "PATH": PATH,
    "DOTNET_ROOT": "/home/andres/.dotnet",
    "SSL_CERT_DIR": "/home/andres/.aspnet/dev-certs/trust:/usr/lib/ssl/certs",
    "DOTNET_CLI_TELEMETRY_OPTOUT": "1",
}
ASPIRE_LABEL = "com.microsoft.developer.usvc-dev.creatorProcessId"
COMPOSE_LABEL = "com.docker.compose.project"
TEST_CONTAINER_PREFIXES = ("ss-ingest-", "il-ingest-", "pf-", "titration-runs-test-", "ingest-custody-test-", "profile-journal-")
PYTHON_RUNTIME_INPUTS = [
    "apphost/python_runtime_setup.py", "apphost/build_helpers.sh", "apphost/helpers.Dockerfile",
    "apphost/python-runtime.compose.yaml", "apphost/python-runtime.release.json", "packages/titration-transforms",
]
HEALTH_TIMEOUT_S = 30 * 60


def say(line):
    print(line, flush=True)


def fail(line):
    say(f"ERROR · {line}")
    sys.exit(1)


def run(argv, cwd=None, check=True, env=None, timeout=None, capture=True):
    merged = {**os.environ, **ENV, **(env or {})}
    done = subprocess.run(argv, cwd=cwd, env=merged, text=True, capture_output=capture, timeout=timeout)
    if check and done.returncode:
        fail(f"{' '.join(argv)} failed: {(done.stderr or done.stdout or '').strip()[-400:]}")
    return done


# ---------------------------------------------------------------- slot and files

def feature_info(slug):
    done = run(["node", str(WORKFLOW / "state.js"), slug, "ports", "--json"])
    info = json.loads(done.stdout)
    if not info.get("worktree"):
        fail(f"{slug} has no worktree; features built in the main checkout run on the apphost's own ports")
    if not info["slot"]:
        fail(f"{slug} has no slot; run `node state.js {slug} slot auto` first")
    info["worktree"] = Path(info["worktree"])
    if not info["worktree"].is_dir():
        fail(f"worktree folder missing: {info['worktree']}")
    return info


def shifts(info):
    """file -> [(pattern on the HEAD text, replacement)]; every pattern must match at least once on HEAD."""
    p, v = info["ports"], info["volumes"]
    return {file: rules for file, rules in all_shifts(p, v).items() if in_head(info["worktree"], file)}


def in_head(worktree, file):
    """False for a file the branch no longer has (main removed SqlServerHosting and PythonRuntimeHosting in #159)."""
    return run(["git", "cat-file", "-e", f"HEAD:{file}"], cwd=worktree, check=False).returncode == 0


def all_shifts(p, v):
    return {
        "apphost/apphost.cs": [
            (r"port: 5170,", f"port: {p['hfs']},"),
            (r"port: 5171,", f"port: {p['hie']},"),
            (r"port: 5172,", f"port: {p['cds']},"),
            (r"endpoint\.Port = 5174", f"endpoint.Port = {p['web']}"),
            (r"port: 3000,", f"port: {p['assistant']},"),
            (r"port: 6006,", f"port: {p['storybook']},"),
        ],
        "apphost/PostgresHosting.cs": [
            (r"port: 5432\)", f"port: {p['postgres']})"),
            (r'= "titration-postgres-data";', f'= "{v["postgres"]}";'),
            (r'= "titration-hfs-data";', f'= "{v["hfs"]}";'),
            (r'= "titration-hie-data";', f'= "{v["hie"]}";'),
            (r'= "titration-cds-data";', f'= "{v["cds"]}";'),
        ],
        "apphost/SnapshotSecrets.cs": [
            (r"Port=5432;", f"Port={p['postgres']};"),
            # One helper builds the localhost and the container address since edc387d34: only localhost moves, a container always
            # reaches PostgreSQL on 5432. The first alternative is the text of the branches older than that commit.
            (r"@(localhost|\{host\}):5432/", lambda m: f"@localhost:{p['postgres']}/" if m[1] == "localhost"
                else f'@{{host}}:{{(host == "localhost" ? {p["postgres"]} : 5432)}}/'),
            (r"endpoint\.Port != 5432", f"endpoint.Port != {p['postgres']}"),
        ],
        "apphost/SqlServerHosting.cs": [(r"Port = 1433;", f"Port = {p['sqlserver']};")],
        "apphost/PythonRuntimeHosting.cs": [(r"RegistryPort = 8792;", f"RegistryPort = {p['registry']};")],
        "services/titration/Titration.Api/Properties/launchSettings.json": [(r"localhost:5162", f"localhost:{p['titration']}")],
        "services/ingest/Ingest.Api/Properties/launchSettings.json": [(r"localhost:5163", f"localhost:{p['ingest']}")],
        "services/mcp/Properties/launchSettings.json": [(r"localhost:5160", f"localhost:{p['mcp']}")],
    }


def head_text(worktree, file):
    done = run(["git", "show", f"HEAD:{file}"], cwd=worktree)
    return done.stdout


def shifted_text(head, rules, file):
    text = head
    for pattern, replacement in rules:
        text, count = re.subn(pattern, replacement, text)
        if count == 0:
            fail(f"{file}: the literal `{pattern}` is gone from HEAD; update shifts() in stack.py")
    return text


def apply_shift(info):
    worktree = info["worktree"]
    changed = []
    for file, rules in shifts(info).items():
        head = head_text(worktree, file)
        expected = shifted_text(head, rules, file)
        current = (worktree / file).read_text()
        if current == expected:
            continue
        if current != head:
            fail(f"{file} has other uncommitted changes; commit or revert them before `up` (the port shift must be the only edit)")
        (worktree / file).write_text(expected)
        changed.append(file)
    say(f"ports · slot {info['slot']} applied to {len(changed)} files" if changed else f"ports · slot {info['slot']} already applied")


def revert_shift(info):
    worktree = info["worktree"]
    reverted, kept = [], []
    for file, rules in shifts(info).items():
        head = head_text(worktree, file)
        expected = shifted_text(head, rules, file)
        current = (worktree / file).read_text()
        if current == expected:
            (worktree / file).write_text(head)
            reverted.append(file)
        elif current != head:
            kept.append(file)
    say(f"ports · shift reverted on {len(reverted)} files" if reverted else "ports · no shift to revert")
    if kept:
        say(f"WARNING · left as they are (other uncommitted changes): {', '.join(kept)}")


def shift_applied(info):
    worktree = info["worktree"]
    return any((worktree / f).read_text() != head_text(worktree, f) for f in shifts(info))


# ---------------------------------------------------------------- secrets

def load_secrets():
    data = json.loads(SECRETS.read_text()) if SECRETS.exists() else {}
    changed = False
    if not data.get("anthropic-api-key"):
        key = os.environ.get("ANTHROPIC_API_KEY") or key_from_main_apphost()
        if not key:
            fail(f"no Anthropic key: set ANTHROPIC_API_KEY once or write it to {SECRETS} under \"anthropic-api-key\"")
        data["anthropic-api-key"] = key
        changed = True
    for name, length in (("postgres-password", 32), ("python-runtime-titration-token", 43), ("python-runtime-ingest-token", 43)):
        if not data.get(name):
            data[name] = "".join(secretlib.choice("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") for _ in range(length))
            changed = True
    if changed:
        SECRETS.parent.mkdir(exist_ok=True)
        os.chmod(SECRETS.parent, 0o700)
        SECRETS.write_text(json.dumps(data, indent=2) + "\n")
        os.chmod(SECRETS, 0o600)
        say(f"secrets · written to {SECRETS}")
    return data


def key_from_main_apphost():
    match = re.search(r'"(sk-ant-[A-Za-z0-9_-]+)"', (ROOT / "apphost" / "apphost.cs").read_text())
    return match.group(1) if match else None


# ---------------------------------------------------------------- processes

def proc_field(pid, name):
    try:
        return (Path("/proc") / str(pid) / name).read_text()
    except OSError:
        return ""


def proc_comm(pid):
    return proc_field(pid, "comm").strip()


def proc_ppid(pid):
    for line in proc_field(pid, "status").splitlines():
        if line.startswith("PPid:"):
            return int(line.split()[1])
    return 0


def proc_cwd(pid):
    try:
        return os.readlink(f"/proc/{pid}/cwd")
    except OSError:
        return ""


def proc_cmdline(pid):
    return proc_field(pid, "cmdline").replace("\0", " ").strip()


def alive(pid):
    return Path("/proc", str(pid)).exists()


def all_pids():
    return [int(p.name) for p in Path("/proc").iterdir() if p.name.isdigit()]


def ancestors(pid):
    seen = []
    while pid > 1 and pid not in seen:
        seen.append(pid)
        pid = proc_ppid(pid)
    return seen


def has_live_claude_ancestor(pid):
    return any(proc_comm(a) == "claude" for a in ancestors(pid)[1:])


def session_pids():
    return set(ancestors(os.getpid()))


def terminate(pids, why):
    pids = [p for p in pids if alive(p) and p not in session_pids()]
    if not pids:
        return 0
    for pid in pids:
        try:
            os.kill(pid, signal.SIGTERM)
        except OSError:
            pass
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline and any(alive(p) for p in pids):
        time.sleep(0.5)
    for pid in pids:
        if alive(pid):
            try:
                os.kill(pid, signal.SIGKILL)
            except OSError:
                pass
    say(f"processes · {len(pids)} {why} stopped")
    return len(pids)


def live_stack_worktrees():
    """Worktrees whose stack.pid is alive: their build nodes belong to a running stack, not to a dead session."""
    out = []
    for pid_file in (WORKFLOW / "features").glob("*/stack.pid"):
        try:
            pid = int(pid_file.read_text().strip() or 0)
        except ValueError:
            continue
        if pid and alive(pid):
            out.append(proc_cwd(pid).removesuffix("/apphost"))
    return [w for w in out if w]


def orphan_processes():
    """Build nodes, test hosts and `dotnet run` left by a session that is gone: no live `claude` above them and
    not working under a worktree whose stack is up."""
    found = []
    live = live_stack_worktrees()
    for pid in all_pids():
        if pid in session_pids():
            continue
        if any(proc_cwd(pid).startswith(w) for w in live):
            continue
        cmd = proc_cmdline(pid)
        if not cmd:
            continue
        is_build = "MSBuild.dll" in cmd and "/nodemode:" in cmd
        is_test = "testhost" in cmd or "vstest.console" in cmd or ("dotnet" in cmd and " test " in cmd)
        is_tmp_run = "dotnet run --project /tmp/" in cmd or ("dotnet" in cmd and "/tmp/pf-model-" in cmd)
        if (is_build or is_test or is_tmp_run) and not has_live_claude_ancestor(pid):
            found.append(pid)
    return found


def tests_running():
    return any(("testhost" in proc_cmdline(p) or "vstest" in proc_cmdline(p)) for p in all_pids())


def aspire_runs():
    out = []
    for pid in all_pids():
        cmd = proc_cmdline(pid)
        if cmd.startswith("aspire run") or (" aspire run" in cmd and proc_comm(pid) == "aspire"):
            out.append((pid, proc_cwd(pid)))
    return out


def worktree_processes(worktree, extra=()):
    prefix = str(worktree.resolve())
    pids = set(extra)
    for pid in all_pids():
        if pid in session_pids():
            continue
        if proc_cwd(pid).startswith(prefix) and not has_live_claude_ancestor(pid):
            pids.add(pid)
    return pids


# ---------------------------------------------------------------- docker

def docker(*args, check=False):
    return run(["docker", *args], check=check)


def containers():
    done = docker("ps", "-a", "--format", "{{json .}}")
    rows = []
    for line in done.stdout.splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        labels = dict(part.split("=", 1) for part in row.get("Labels", "").split(",") if "=" in part)
        row["labels"] = labels
        rows.append(row)
    return rows


def container_mounts(cid):
    done = docker("inspect", "--format", "{{range .Mounts}}{{.Name}} {{end}}", cid)
    return done.stdout.split()


def remove_containers(ids, why):
    ids = [i for i in ids if i]
    if ids:
        docker("rm", "-f", *ids)
        say(f"containers · {len(ids)} {why} removed")
    return len(ids)


def orphan_test_containers():
    if tests_running():
        return []
    return [c["ID"] for c in containers()
            if COMPOSE_LABEL not in c["labels"] and ASPIRE_LABEL not in c["labels"]
            and c["Names"].startswith(TEST_CONTAINER_PREFIXES)]


def dead_aspire_containers():
    return [c["ID"] for c in containers() if ASPIRE_LABEL in c["labels"] and not alive(int(c["labels"][ASPIRE_LABEL] or 0))]


def slot_containers(info):
    wanted = set(info["volumes"].values())
    return [c["ID"] for c in containers() if ASPIRE_LABEL in c["labels"] and wanted & set(container_mounts(c["ID"]))]


def python_runtime_running():
    done = docker("ps", "--filter", "name=python-runtime-python-runtime-1", "--filter", "status=running", "--format", "{{.Names}}")
    return bool(done.stdout.strip())


# ---------------------------------------------------------------- ports and health

def listening():
    done = run(["ss", "-ltnp"], check=False)
    holders = {}
    for line in done.stdout.splitlines()[1:]:
        parts = line.split()
        if len(parts) < 4:
            continue
        port = parts[3].rsplit(":", 1)[-1]
        match = re.search(r'users:\(\("([^"]+)",pid=(\d+)', line)
        if port.isdigit():
            holders[int(port)] = f"{match.group(1)} pid {match.group(2)}" if match else "?"
    return holders


def taken_ports(info):
    holders = listening()
    return {name: (port, holders[port]) for name, port in info["ports"].items() if port in holders}


def http(url, timeout=5):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return response.status, response.read(2000).decode(errors="replace")
    except Exception as error:  # noqa: BLE001
        return None, str(error)[:120]


def health(info):
    p = info["ports"]
    return {
        "web": http(f"http://localhost:{p['web']}/"),
        "titration": http(f"http://localhost:{p['titration']}/health"),
        "ingest": http(f"http://localhost:{p['ingest']}/health"),
        "assistant": http(f"http://localhost:{p['assistant']}/health"),
        "hfs": http(f"http://localhost:{p['hfs']}/health"),
    }


def healthy(report):
    web, titration, assistant = report["web"], report["titration"], report["assistant"]
    body = titration[1].replace(" ", "").replace("\n", "")
    # Both shapes of titration's /health: the flat `"database":"unavailable"` and, since health-version-and-fixes,
    # the aggregate `"database":{"status":"unavailable"}`.
    database_down = '"database":"unavailable"' in body or '"database":{"status":"unavailable"' in body
    return web[0] == 200 and titration[0] == 200 and not database_down and assistant[0] == 200


# ---------------------------------------------------------------- commands

def preflight(info=None):
    say("preflight")
    for pid, cwd in aspire_runs():
        say(f"  aspire run pid {pid} in {cwd}" + ("  (THIS worktree)" if info and cwd.startswith(str(info['worktree'])) else ""))
    terminate(orphan_processes(), "orphan build or test processes")
    remove_containers(orphan_test_containers(), "orphan test containers")
    remove_containers(dead_aspire_containers(), "containers of dead stacks")
    if info:
        taken = taken_ports(info)
        if taken:
            lines = ", ".join(f"{name} {port} ({who})" for name, (port, who) in taken.items())
            fail(f"slot {info['slot']} ports in use: {lines}")
        say(f"  slot {info['slot']} ports free")


def runtime_inputs_changed(info):
    done = run(["git", "diff", "--quiet", "origin/main", "--", *PYTHON_RUNTIME_INPUTS], cwd=info["worktree"], check=False)
    return done.returncode != 0


def up(info, wait=True):
    feature_dir = WORKFLOW / "features" / info["feature"]
    log = feature_dir / "stack.log"
    pid_file = feature_dir / "stack.pid"
    if pid_file.exists() and alive(int(pid_file.read_text() or 0)):
        fail(f"a stack of {info['feature']} is already running (pid {pid_file.read_text().strip()}); use status or down")
    preflight(info)
    secrets = load_secrets()
    if python_runtime_running():
        say("python-runtime · shared container is running; " + (
            "this feature CHANGES its inputs, so it will be re-provisioned (about 15 min) and other stacks lose it until then"
            if runtime_inputs_changed(info) else "reused as is"))
    else:
        say("python-runtime · not running; this stack provisions it (about 15 min on first boot)")
    apply_shift(info)
    worktree = info["worktree"]
    if not (worktree / "node_modules").is_dir():
        say("pnpm install --frozen-lockfile (no node_modules in the worktree)")
        run(["pnpm", "install", "--frozen-lockfile"], cwd=worktree, timeout=900)
    p = info["ports"]
    env = {
        **ENV,
        "Parameters__anthropic-api-key": secrets["anthropic-api-key"],
        "Parameters__postgres-password": secrets["postgres-password"],
        "Parameters__python-runtime-titration-token": secrets["python-runtime-titration-token"],
        "Parameters__python-runtime-ingest-token": secrets["python-runtime-ingest-token"],
        "ASPNETCORE_URLS": f"https://localhost:{p['dashboard']};http://localhost:{p['dashboard-http']}",
        "ASPIRE_DASHBOARD_OTLP_ENDPOINT_URL": f"https://localhost:{p['otlp']}",
        "ASPIRE_RESOURCE_SERVICE_ENDPOINT_URL": f"https://localhost:{p['resource-service']}",
    }
    argv = [
        "aspire", "run", "--",
        "--Assistant:Enabled=true", "--Titration:SeedSamples=true",
        f"--ASPNETCORE_URLS={env['ASPNETCORE_URLS']}",
        f"--ASPIRE_DASHBOARD_OTLP_ENDPOINT_URL={env['ASPIRE_DASHBOARD_OTLP_ENDPOINT_URL']}",
        f"--ASPIRE_RESOURCE_SERVICE_ENDPOINT_URL={env['ASPIRE_RESOURCE_SERVICE_ENDPOINT_URL']}",
    ]
    with open(log, "wb") as handle:
        child = subprocess.Popen(argv, cwd=worktree / "apphost", env={**os.environ, **env}, stdin=subprocess.DEVNULL,
                                 stdout=handle, stderr=subprocess.STDOUT, start_new_session=True)
    pid_file.write_text(f"{child.pid}\n")
    say(f"aspire · started pid {child.pid} in {worktree / 'apphost'} · log {log}")
    say(f"urls · web http://localhost:{p['web']} · titration http://localhost:{p['titration']} · assistant http://localhost:{p['assistant']} · dashboard https://localhost:{p['dashboard']}")
    if not wait:
        return
    started = time.monotonic()
    last = 0
    while time.monotonic() - started < HEALTH_TIMEOUT_S:
        if child.poll() is not None:
            tail = log.read_text(errors="replace")[-1500:]
            fail(f"aspire exited with {child.returncode}; log tail:\n{tail}")
        report = health(info)
        if healthy(report):
            say(f"healthy after {int(time.monotonic() - started)} s · titration {report['titration'][1].strip()[:160]}")
            return
        elapsed = int(time.monotonic() - started)
        if elapsed - last >= 60:
            last = elapsed
            state = " ".join(f"{k}={v[0] or '-'}" for k, v in report.items())
            say(f"  waiting {elapsed} s · {state}")
        time.sleep(10)
    fail(f"not healthy after {HEALTH_TIMEOUT_S // 60} min; see {log}")


def stop_aspire(info):
    feature_dir = WORKFLOW / "features" / info["feature"]
    pid_file = feature_dir / "stack.pid"
    apphost = info["worktree"] / "apphost" / "apphost.cs"
    done = run(["aspire", "stop", "--apphost", str(apphost)], cwd=info["worktree"] / "apphost", check=False, timeout=180)
    say("aspire · stop " + ("ok" if done.returncode == 0 else f"said: {(done.stdout or done.stderr).strip()[-200:]}"))
    extra = set()
    if pid_file.exists():
        try:
            pid = int(pid_file.read_text().strip() or 0)
        except ValueError:
            pid = 0
        if pid and alive(pid):
            try:
                os.killpg(os.getpgid(pid), signal.SIGTERM)
            except OSError:
                pass
            extra.add(pid)
        pid_file.unlink(missing_ok=True)
    return extra


def down(info, purge=False, prune=False):
    extra = stop_aspire(info)
    time.sleep(3)
    terminate(worktree_processes(info["worktree"], extra), "processes of the worktree")
    remove_containers(slot_containers(info) + dead_aspire_containers(), "containers of the stack")
    remove_containers(orphan_test_containers(), "orphan test containers")
    if purge:
        existing = docker("volume", "ls", "--format", "{{.Name}}").stdout.split()
        mine = [v for v in info["volumes"].values() if v in existing]
        if mine:
            docker("volume", "rm", *mine)
            say(f"volumes · removed {' '.join(mine)}")
    else:
        say(f"volumes · kept {' '.join(info['volumes'].values())} (down --purge removes them)")
    if prune:
        if aspire_runs() or tests_running():
            say("prune · skipped: another stack or test run is alive")
        else:
            out = docker("volume", "prune", "-f").stdout.strip().splitlines()
            say(f"prune · {out[-1] if out else 'done'}")
    revert_shift(info)
    taken = taken_ports(info)
    if taken:
        lines = ", ".join(f"{name} {port} ({who})" for name, (port, who) in taken.items())
        fail(f"not pristine: ports still in use: {lines}")
    say(f"pristine · slot {info['slot']} ports free, no containers of {info['feature']}, shift reverted")


def status(info):
    feature_dir = WORKFLOW / "features" / info["feature"]
    pid_file = feature_dir / "stack.pid"
    pid = pid_file.read_text().strip() if pid_file.exists() else ""
    say(f"aspire · pid {pid or 'none recorded'} {'alive' if pid and alive(int(pid)) else 'not running'}")
    say(f"shift · {'applied' if shift_applied(info) else 'not applied'}")
    say(f"python-runtime · {'running' if python_runtime_running() else 'not running'}")
    for name, (code, body) in health(info).items():
        say(f"  {name} {info['ports'][name]} → {code or 'no answer'} {body.strip()[:120] if code else body}")
    for pid_, cwd in aspire_runs():
        say(f"other aspire run · pid {pid_} in {cwd}")


def main():
    if len(sys.argv) < 3:
        say(__doc__)
        sys.exit(1)
    slug, command, *flags = sys.argv[1:]
    if command == "preflight":
        preflight(feature_info(slug) if slug != "-" else None)
        return
    info = feature_info(slug)
    if command == "up":
        up(info, wait="--no-wait" not in flags)
    elif command == "down":
        down(info, purge="--purge" in flags, prune="--prune" in flags)
    elif command == "status":
        status(info)
    elif command == "revert":
        revert_shift(info)
    else:
        say(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
