import json,sys,urllib.request
diff=open(sys.argv[1],encoding="utf-8").read()[:24000]
prompt="Write a concise conventional commit subject and optional short body. Describe only visible changes; don't claim tests ran.\n\n"+diff
data=json.dumps({"model":"llama3.2","prompt":prompt,"stream":False}).encode()
r=urllib.request.Request("http://localhost:11434/api/generate",data=data,headers={"Content-Type":"application/json"})
with urllib.request.urlopen(r,timeout=120) as x:print(json.loads(x.read())["response"])