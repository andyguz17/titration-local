#!/usr/bin/env bash
# Removes what make.sh created. Usage: clean.sh <CID> <A1>
T=http://localhost:5462; A=http://localhost:3300
H=(-H 'X-Organization-Id: northgate-health' -H 'X-User-Id: andy' -H 'X-User-Role: editor' -H 'Content-Type: application/json')
curl -s -o /dev/null -X DELETE $T/analyses/$2 "${H[@]}"
curl -s -o /dev/null -X POST $A/conversations/delete "${H[@]}" -d "{\"ids\":[\"$1\"]}"
