"""emotion.json -> a rough timeline_a.json without a voice, to check the picture early. Run from a reel's folder."""
import json
C={}; t=0
for r in json.load(open('emotion.json')):
    t+=r['pause_before']; c=C.setdefault(r['cue'],{'start':t,'words':[]})
    for w in r['text'].split(): c['words'].append([w,round(t,3)]); t+=1/(r['pace']*1.05)+(.15 if w[-1] in ',.' else 0)
    c['end']=t
json.dump({'dur':round(t+1,2),'t0':0,'cues':C},open('timeline_a.json','w')); print(round(t,1))
