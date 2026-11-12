# Validation 01 · release.yml

Feature: `ci-release-compose` · Epic: `04-release-workflow` · Ticket: `01-release-yml`

The validator runs exactly these steps and nothing else. It never opens source code and never investigates a failure.

## Setup

Work in `/home/andres/Helios/titration/.claude/worktrees/ci-release-compose`. `gh auth status` logged in. Docker with Linux containers running. The ticket's commit is on the branch and pushed.

```sh
git push origin feat/ci-release-compose
N=$(date +%s); echo "v0.0.1-rc.$N" > /tmp/rel-tag
git tag -a "$(cat /tmp/rel-tag)" -m "Release workflow trial"
git push origin "$(cat /tmp/rel-tag)"
```

Ready when: the tag push printed `[new tag]`. `TAG=$(cat /tmp/rel-tag); V=${TAG#v}` in every shell call below.

## Preconditions

- Docker has at least 3 GB free for the loaded image.

## Steps

| # | Do | Expect |
|---|---|---|
| 1 | `sleep 20; TAG=$(cat /tmp/rel-tag); ID=$(gh run list --event push --limit 1 --json databaseId,headBranch -q ".[] \| select(.headBranch==\"$TAG\") \| .databaseId"); echo $ID > /tmp/rel-id; gh run watch $ID --exit-status --interval 60 > /dev/null; echo "exit $?"` (allow up to 90 minutes) | `exit 0` |
| 2 | `TAG=$(cat /tmp/rel-tag); gh release view $TAG --json isPrerelease -q .isPrerelease` | `true` |
| 3 | `TAG=$(cat /tmp/rel-tag); gh release view $TAG --json assets -q '.assets[].name' \| sort \| tee /tmp/assets.txt \| wc -l` | `14` |
| 4 | `TAG=$(cat /tmp/rel-tag); V=${TAG#v}; for n in titration ingest web assistant mcp fhir-load compose; do grep -q "^titration-$n-$V.tar.gz$" /tmp/assets.txt && grep -q "^titration-$n-$V.tar.gz.sha256$" /tmp/assets.txt && echo "ok $n" \|\| echo "MISSING $n"; done` | seven `ok` lines |
| 5 | `TAG=$(cat /tmp/rel-tag); V=${TAG#v}; rm -rf /tmp/rel && mkdir /tmp/rel && cd /tmp/rel && gh release download $TAG -R HeliosSoftware/titration -p "titration-web-$V.tar.gz*" -p "titration-compose-$V.tar.gz*" && sha256sum -c titration-web-$V.tar.gz.sha256 titration-compose-$V.tar.gz.sha256` | two lines ending in `: OK` |
| 6 | `TAG=$(cat /tmp/rel-tag); V=${TAG#v}; cd /tmp/rel && docker load -i titration-web-$V.tar.gz && docker inspect --format '{{index .Config.Labels "org.opencontainers.image.version"}}' titration/web:$V` | `Loaded image: titration/web:<V>` then `<V>` |
| 7 | `TAG=$(cat /tmp/rel-tag); V=${TAG#v}; cd /tmp/rel && tar -xzf titration-compose-$V.tar.gz && ls compose/compose.yaml compose/.env.example compose/README.md compose/postgres/` | the three files listed and the folder's content, no `No such file` |
| 8 | `TAG=$(cat /tmp/rel-tag); gh release view $TAG --json body -q .body \| grep -c -E "What's Changed\|/pull/\|docker load"` | `2` or more |
| 9 | `grep -c -E "login-action\|ghcr.io\|self-hosted\|DOCKER_HOST\|ssh" .github/workflows/release.yml; grep -c "contains(github.ref_name, '-')" .github/workflows/release.yml` | `0` and `1` |
| 10 | `TAG=$(cat /tmp/rel-tag); gh release view $TAG --json assets -q '[.assets[].size] \| max'` | a number of bytes under `2000000000`; report it |

## Pass

Every step's "Expect" matched.

## Fail

Any step did not match, could not be executed, or timed out. Report the first failing step as `step N: observed <x>, expected <y>`.

## Teardown

```sh
TAG=$(cat /tmp/rel-tag); V=${TAG#v}
gh release delete "$TAG" -R HeliosSoftware/titration --cleanup-tag --yes
git tag -d "$TAG"
docker rmi "titration/web:$V"
rm -rf /tmp/rel /tmp/rel-tag /tmp/rel-id /tmp/assets.txt
```


Note (orchestrator, 2026-10-28): `gh run list --workflow <file>` resolves the workflow on the default branch and answers 404 until the file is merged to `main`, so the steps select the run by event and branch instead.
