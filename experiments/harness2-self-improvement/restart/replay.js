// Work functions.exec. Start in a clean directory containing lab/ with the sources.
const trial = async (order)=>{let log=[];for(let [i,v] of [...order].entries()){
let steps=['cat '+v+'.txt task.txt','sh ../make.sh','python3 ../check.py'];let dir='run'+i+v;let commands=['cd lab && mkdir '+dir+' && '+steps[0],...(v=='A'?steps.slice(1):[steps.slice(1).join(' && ')]).map(s=>'cd lab/'+dir+' && '+s)];let start=Date.now(),calls=[];for(let cmd of commands){let r=await tools.exec_command({cmd,max_output_tokens:20000});if(r.exit_code!==0)throw Error(r.output);calls.push({cmd,ms:Date.now()-start,output:r.output.startsWith('PASS')?r.output:r.output.length})}let row={dir,calls,ms:Date.now()-start};log.push(row);text([dir,row.ms,calls.map(x=>x.ms)])}store('log',log)}
const control = async (order)=>{let log=[];for(let [i,v] of [...order].entries()){
let steps=['cat '+v+'.txt task.txt','sh ../make.sh','python3 ../check.py'];let dir='ctrl'+i+v;let commands=['cd lab && mkdir '+dir+' && '+steps[0],...(false?steps.slice(1):[steps.slice(1).join(' && ')]).map(s=>'cd lab/'+dir+' && '+s)];let start=Date.now(),calls=[];for(let cmd of commands){let r=await tools.exec_command({cmd,max_output_tokens:20000});if(r.exit_code!==0)throw Error(r.output);calls.push({cmd,ms:Date.now()-start,output:r.output.startsWith('PASS')?r.output:r.output.length})}let row={dir,calls,ms:Date.now()-start};log.push(row);text([dir,row.ms,calls.map(x=>x.ms)])}store('log',log)}
await trial('ABBAABBA')
store('first',load('log'))
await control('BAABBAAB')
text([...load('first'), ...load('log')])
