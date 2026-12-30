import sys,re,json
sys.argv=['bench.py','look','0','none']; src=open('.claude/bench/bench.py').read().split('for r in range(REPS):')[0]; exec(src.replace('pathlib.Path(__file__).parent',"pathlib.Path('.claude/bench').resolve()"))
c=new(); ev=ask('playbook','ask',c,'How many tests are still pending when patients are discharged?'); a=analysis(ev)
ev=ask('options','first set',c,'I would like to see some other charts about the most common test, I am not sure which. What could you show me?',a)
print(c,a)
