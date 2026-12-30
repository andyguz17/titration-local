#!/bin/sh
# Test data of this ticket: one recorded question with every kind of step, two of them failed.
# Usage: seed.sh          creates it (again, if it is there)
#        seed.sh remove   removes it
set -eu
db=$(docker ps --filter publish=5532 --format '{{.Names}}')
[ -n "$db" ] || { echo "no database container on port 5532" >&2; exit 1; }
sql() { docker exec -i "$db" sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" exec psql -U postgres -d assistant -v ON_ERROR_STOP=1 -q'; }

sql <<'SQL'
delete from study_tool_calls where conversation_id = 'steps-colour-check';
delete from study_requests where conversation_id = 'steps-colour-check';
delete from study_questions where conversation_id = 'steps-colour-check';
SQL
if [ "${1:-}" = remove ]; then echo removed; exit 0; fi

sql <<'SQL'
begin;
create temp table t on commit drop as select now() - interval '10 minutes' as at;

insert into study_questions (organization_id, conversation_id, turn_id, user_id, asked, started_at, ended_at, outcome, worked_ms)
select 'validation', 'steps-colour-check', 'q1', 'validator', 'Which service ordered the most tests?', at, at + interval '30 seconds', 'answered', 30000 from t;

insert into study_requests (organization_id, conversation_id, turn_id, id, agent, agent_instance, provider, model, started_at, duration_ms, thinking_ms, outcome, added, answer)
select 'validation', 'steps-colour-check', 'q1', v.id, 'assistant', 'assistant', 'validation', 'validation', at + v.after, v.ms, 0, v.outcome, '{}', v.answer
from t, (values
  ('r1', interval '0 seconds', 5000, 'ok', 'Look at the orders'),
  ('r2', interval '10 seconds', 4000, 'error', ''),
  ('r3', interval '24 seconds', 6000, 'ok', 'Cardiology ordered the most.')
) as v(id, after, ms, outcome, answer);

insert into study_tool_calls (organization_id, conversation_id, turn_id, call_id, agent, tool, source, started_at, duration_ms, ok, input, result, error)
select 'validation', 'steps-colour-check', 'q1', v.id, 'assistant', v.tool, 'mcp', at + v.after, 3000, v.ok, '{}', v.result::jsonb, v.error
from t, (values
  ('k1', 'hfs_run_sql', interval '6 seconds', false, null, 'column does not exist'),
  ('k2', 'titration_read_the_definition_of_one_saved_analysis', interval '15 seconds', true, '[{"type":"text","text":"done"}]', null),
  ('k3', 'titration_edit_page', interval '20 seconds', true, '[{"type":"text","text":"{\"check\":{\"passed\":true}}"}]', null)
) as v(id, tool, after, ok, result, error);
commit;
SQL
echo seeded
