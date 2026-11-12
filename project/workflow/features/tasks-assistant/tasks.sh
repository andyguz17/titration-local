#!/usr/bin/env bash
# Validation helper of the tasks-assistant feature (slot 2). Test tooling only: never copied into the repository.
# Every command talks to the titration service of the slot as the default person of Northgate Health.
#   tasks.sh tomorrow                      the day after today in the Organization's time zone (ISO date)
#   tasks.sh today                         today in the Organization's time zone
#   tasks.sh new "<line>" [dueOn] [json]   create a task by hand; optional date and optional reference JSON; prints its id
#   tasks.sh raw "<line>" '<origin json>'  create with that origin; prints the body and the HTTP code
#   tasks.sh note <id> "<text>" [via]     add a note, optionally via assistant; prints the HTTP code
#   tasks.sh field <id> '<python expr>'    print an expression over the task as `d`
#   tasks.sh status <id> <status>          set the status; prints the HTTP code
#   tasks.sh counts                        print "open inProgress done toDo dueTomorrow"
#   tasks.sh ids <status> <text>           ids of the tasks of that status whose line matches the text
#   tasks.sh close <text>                  mark done every open or in-progress task matching the text
set -euo pipefail
T="${TASKS_BASE:-http://localhost:5362}"
ORG="${TASKS_ORG:-northgate-health}"
H=(-H "X-Organization-Id: $ORG" -H "Content-Type: application/json")

day() {
  curl -s "$T/organization/clock" "${H[@]}" | python3 -c "
import json, sys, datetime, zoneinfo
zone = zoneinfo.ZoneInfo(json.load(sys.stdin)['timeZone'])
print((datetime.datetime.now(zone).date() + datetime.timedelta(days=$1)).isoformat())"
}

case "${1:-}" in
  today) day 0 ;;
  tomorrow) day 1 ;;
  new)
    LINE="$2" DUE="${3:-}" REF="${4:-null}" python3 -c "
import json, os
print(json.dumps({'line': os.environ['LINE'], 'details': None, 'dueOn': os.environ['DUE'] or None,
                  'origin': {'kind': 'by-hand', 'page': None}, 'reference': json.loads(os.environ['REF'])}))" \
      | curl -s -X POST "$T/tasks" "${H[@]}" -H "Idempotency-Key: $(uuidgen)" -d @- \
      | python3 -c "import json,sys; print(json.load(sys.stdin)['id'])" ;;
  raw)
    LINE="$2" ORIGIN="$3" python3 -c "
import json, os
print(json.dumps({'line': os.environ['LINE'], 'details': None, 'dueOn': None,
                  'origin': json.loads(os.environ['ORIGIN']), 'reference': None}))" \
      | curl -s -w '\n%{http_code}\n' -X POST "$T/tasks" "${H[@]}" -H "Idempotency-Key: $(uuidgen)" -d @- ;;
  note)
    TEXT="$3" VIA="${4:-}" python3 -c "
import json, os
b = {'text': os.environ['TEXT']}
if os.environ['VIA']: b['via'] = os.environ['VIA']
print(json.dumps(b))" \
      | curl -s -o /dev/null -w '%{http_code}\n' -X POST "$T/tasks/$2/notes" "${H[@]}" -d @- ;;
  field)
    curl -s "$T/tasks/$2" "${H[@]}" | EXPR="$3" python3 -c "
import json, os, sys
d = json.load(sys.stdin)
print(eval(os.environ['EXPR']))" ;;
  status)
    curl -s -o /dev/null -w '%{http_code}\n' -X PUT "$T/tasks/$2/status" "${H[@]}" -d "{\"status\":\"$3\"}" ;;
  counts)
    curl -s "$T/tasks" "${H[@]}" | python3 -c "
import json, sys
d = json.load(sys.stdin); c = d['counts']
print(c['open'], c['inProgress'], c['done'], d['toDo'], d['dueTomorrow'])" ;;
  ids)
    curl -s -G "$T/tasks" --data-urlencode "status=$2" --data-urlencode "q=$3" "${H[@]}" \
      | python3 -c "import json,sys; print(' '.join(t['id'] for t in json.load(sys.stdin)['items']))" ;;
  close)
    for s in open in-progress; do
      for id in $("$0" ids "$s" "$2"); do "$0" status "$id" done >/dev/null; done
    done
    echo closed ;;
  *) echo "usage: tasks.sh today|tomorrow|new|raw|note|field|status|counts|ids|close" >&2; exit 2 ;;
esac
