top=[-1]*34+[158,158,159,159,159,159,159,160,160,160,160,160,160,160,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,160,160,160,160,160,160,159,159,159,159,158,158,158,157,157,157,156,156,155,155,155,154,154,153,153,152,152,151,151,150,150,149,149,148,148,147,147,146,146,145,144,144,143,143,142,141,141,140,140,139,138,138,137,136,136,135,135,134,133,133,132,132,131,130,130,129,129,128,127,120,126,126,153,153,154,155,155,156,156,156,157,157,157,158,158,158,158,159,159,159,159,159,160,160,160,160,160,160,160,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,161,160,160,160,160,160,159,159,159,159,158,158,158,157,157,157,156,156,156,155,155,154,154,154,153,153,152,152,151,151,150,150,149,149,148,148,147,146,146,145,145,144,144,143,142,142,141,140,140,139,139,138,137,137,136,136,135,134,134,133,133,132,131,131,130,129,129,128,128,126,126,127,152]
# tooth 2: from the face drop after first tip to the next tip
import json
i0=next(i for i in range(35,len(top)) if top[i]-top[i-1]>15)      # first face drop
i1=next(i for i in range(i0+1,len(top)) if top[i]-top[i-1]>15)    # next face drop
seg=top[i0:i1]
tipy=min(v for v in top[i0-3:i0])
P=i1-i0; Hgt=max(seg)-tipy
print('pitch px',P,'tooth h px',Hgt,'tip y',tipy,'gullet y',max(seg))
print('F (tip->back) px',312-tipy,' F/P',round((312-tipy)/P,3),' H/P',round(Hgt/P,3))
# normalized profile: u in [0,1] from face (just after tip) to next tip; r = rise above gullet / H
prof=[(round(k/P,4), round((max(seg)-v)/Hgt,4)) for k,v in enumerate(seg)]
# the face: tip -> first point after drop
print('face drop from r=1 to r=',prof[0][1])
json.dump({'P':P,'H':Hgt,'F':312-tipy,'prof':prof},open('/private/tmp/claude-501/s/612349509576/scratchpad/profile.json','w'))
print(prof[::6])
