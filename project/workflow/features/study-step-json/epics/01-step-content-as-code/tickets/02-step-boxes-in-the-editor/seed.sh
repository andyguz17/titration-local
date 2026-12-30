#!/bin/sh
# Test data of this ticket: one recorded question whose steps carry each kind of content.
# Usage: seed.sh          creates it (again, if it is there)
#        seed.sh remove   removes it
set -eu
db=$(docker ps --filter publish=5632 --format '{{.Names}}')
[ -n "$db" ] || { echo "no database container on port 5632" >&2; exit 1; }
sql() { docker exec -i "$db" sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" exec psql -U postgres -d assistant -v ON_ERROR_STOP=1 -q'; }

sql <<'SQL'
delete from study_tool_calls where conversation_id = 'step-json-check';
delete from study_requests where conversation_id = 'step-json-check';
delete from study_questions where conversation_id = 'step-json-check';
SQL
if [ "${1:-}" = remove ]; then echo removed; exit 0; fi

sql <<'SQL'
begin;
create temp table t on commit drop as select now() - interval '10 minutes' as at;

insert into study_questions (organization_id, conversation_id, turn_id, user_id, asked, started_at, ended_at, outcome, worked_ms)
select 'validation', 'step-json-check', 'q1', 'validator', 'Which service ordered the most tests?', at, at + interval '40 seconds', 'answered', 40000 from t;

insert into study_requests (organization_id, conversation_id, turn_id, id, agent, agent_instance, provider, model, started_at, duration_ms, thinking_ms, outcome, added, answer)
select 'validation', 'step-json-check', 'q1', v.id, 'assistant', 'assistant', 'validation', 'validation', at + v.after, 4000, 0, 'ok', v.added::json, v.answer
from t, (values
  ('r1', interval '0 seconds', json_build_object('system', repeat('Answer with the data of the Organization. ', 40), 'messages', json_build_array('Which service ordered the most tests?'))::text, 'Look at the orders'),
  ('r2', interval '34 seconds', '{}', 'Cardiology ordered the most.')
) as v(id, after, added, answer);

insert into study_tool_calls (organization_id, conversation_id, turn_id, call_id, agent, tool, source, started_at, duration_ms, ok, input, result, error)
select 'validation', 'step-json-check', 'q1', v.id, 'assistant', v.tool, 'mcp', at + v.after, 3000, v.ok, v.input::jsonb, v.result, v.error
from t, (values
  ('k1', 'hfs_run_sql', interval '6 seconds', true, '{"limit":100,"peek":false}',
    jsonb_build_array(jsonb_build_object('text', '{"line":"Read 2 rows","data":{"rows":[{"service":"Cardiology","orders":42},{"service":"Oncology","orders":17}],"truncated":false}}')), null),
  ('k2', 'hfs_run_sql', interval '12 seconds', false, '{"limit":5}', null, 'column "requester_service" does not exist'),
  ('k3', 'titration_get_document', interval '18 seconds', true, '{"id":"d1"}',
    jsonb_build_array(jsonb_build_object('text', 'Section 4.2 names the ordering service.')), null),
  ('k4', 'titration_list_views', interval '24 seconds', true, '{"all":true}',
    (select jsonb_build_array(jsonb_build_object('text', json_build_object('line', 'Many rows', 'rows', json_agg(json_build_object('service', 'Service ' || n, 'orders', n, 'open', n % 2 = 0)))::text)) from generate_series(1, 3000) n), null)
) as v(id, tool, after, ok, input, result, error);
commit;
SQL
echo seeded
