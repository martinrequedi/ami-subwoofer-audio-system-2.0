import json,sys
p='/root/.claude/projects/-home-claude/f1d961d7-96cc-5585-8578-f9d1d2c97411.jsonl'
key=sys.argv[1]
n=int(sys.argv[2]) if len(sys.argv)>2 else 3000
with open(p,encoding='utf-8',errors='replace') as f:
    for i,line in enumerate(f):
        try: d=json.loads(line)
        except Exception: continue
        m=d.get('message') or {}
        role=m.get('role')
        c=m.get('content')
        texts=[]
        if isinstance(c,str): texts=[c]
        elif isinstance(c,list):
            for b in c:
                if isinstance(b,dict) and b.get('type')=='text': texts.append(b.get('text',''))
        for t in texts:
            if key.lower() in t.lower():
                print('-----',i,role,len(t))
                j=t.lower().find(key.lower())
                print(t[max(0,j-200):j+n])
