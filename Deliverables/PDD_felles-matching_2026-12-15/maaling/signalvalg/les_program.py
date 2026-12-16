import json,glob,collections,statistics as st
P={}
for f in glob.glob('/private/tmp/claude-501/s/929040329163/scratchpad/ark/*.json'):
    for s in json.load(open(f)).get('sessionRecords',[]): P[s['id']]=s
