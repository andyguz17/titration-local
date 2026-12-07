#!/usr/bin/env bash
# Test data for the validations of analysis-artifact: a conversation, a page analysis in it, three calculations and a page.
# Usage: make.sh <tag> [page file] [origin json]   Prints: CID=<conversation> A1=<analysis> V1=<view>
set -euo pipefail
T=http://localhost:5462; A=http://localhost:3300
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
HERE="$(cd "$(dirname "$0")" && pwd)"
TAG="$1"; PAGE="${2:-$HERE/page.jsx}"; ORIGIN="${3:-}"
if [ -z "$ORIGIN" ]; then ORIGIN='{"kind":"assistant"}'; fi
js() { python3 -c "import json,sys; d=json.load(sys.stdin); $1"; }
CID=$(curl -sf -X POST $A/conversations "${H[@]}" -d '{"origin":{"path":"/","label":"Conversation"}}' | js 'print(d["id"])')
V1=$(curl -sf $T/analyses/views "${H[@]}" | js 'v=d if isinstance(d,list) else d.get("views") or d.get("items"); print(v[0]["name"])')
A1=$(python3 -c "import json,sys; print(json.dumps({'title':'VAL '+sys.argv[1],'conversationId':sys.argv[2],'origin':json.loads(sys.argv[3])}))" "$TAG" "$CID" "$ORIGIN" | curl -sf -X POST $T/analyses/pages "${H[@]}" -d @- | js 'print(d["id"])')
put() { python3 -c "import json,sys; print(json.dumps({'language':sys.argv[1],'code':sys.argv[2],'parameters':json.loads(sys.argv[3]),'reads':[]}))" "$2" "$3" "$4" | curl -sf -o /dev/null -X PUT $T/analyses/$A1/calculations/$1 "${H[@]}" -d @-; }
put totals sql "select count(*) as n from $V1" '[]'
put echo sql "select :label as label, count(*) as n from $V1" '[{"name":"label","type":"text"}]'
put boom python 'raise ValueError("val boom")' '[]'
python3 -c "import json,sys; print(json.dumps({'source':open(sys.argv[1]).read()}))" "$PAGE" | curl -sf -o /dev/null -X PUT $T/analyses/$A1/page "${H[@]}" -d @-
echo "CID=$CID A1=$A1 V1=$V1"
