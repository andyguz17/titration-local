"""python3 variant.py <label> <model tier> <effort|-> <reps> <flows>: restarts this stack's assistant with that model and measures it from the same start."""
import json, os, pathlib, re, subprocess, sys, time, urllib.error, urllib.request

label, tier, effort, reps, flows = sys.argv[1:6]
AGENT = pathlib.Path("services/assistant/.agent/agents/assistant.md")
MAIN = pathlib.Path("services/assistant/src/main.ts")
kept = AGENT.read_text()
kept_main = MAIN.read_text()


def clean():
    """Takes off the view an earlier measure had the Assistant save in this stack, so every run starts with the same views."""
    request = urllib.request.Request("http://localhost:5970/ViewDefinition/patients", method="DELETE", headers={"X-Tenant-ID": "northgate-health"})
    try:
        urllib.request.urlopen(request, timeout=30)
        print("removed the view patients", flush=True)
    except urllib.error.HTTPError as error:
        print("view patients:", error.code, flush=True)


def health():
    return json.load(urllib.request.urlopen("http://localhost:3800/health", timeout=5))


try:
    lines = f"model: {tier}" + ("" if effort == "-" else f"\neffort: {effort}")
    AGENT.write_text(re.sub(r"^model: .*$", lines, kept, count=1, flags=re.M))
    before = health()["started_at"]
    MAIN.write_text(kept_main + f"// measured as {label}\n")
    for _ in range(60):
        time.sleep(2)
        try:
            if health()["started_at"] != before:
                break
        except Exception:
            pass
    else:
        sys.exit("the assistant did not restart")
    time.sleep(4)
    for rep in range(int(reps)):
        clean()
        time.sleep(2)
        subprocess.run([sys.executable, ".claude/bench/bench.py", f"{label}-{rep + 1}", "1", flows], check=False)
finally:
    AGENT.write_text(kept)
    MAIN.write_text(kept_main)
