import json,cv2 as c,numpy as np
data=list(json.load(open('catalog.json')).values())
def pic(id,i):
 a=c.imread(f'local/{id}-{i//100:03}.jpg')
 h=len(a)//10
 b=a[i%100//10*h:(i%100//10+1)*h,i%10*120:(i%10+1)*120]
 b=c.resize(b,(120,120));c.putText(b,id+' '+str(i),(2,116),0,.35,(0,255,255),1)
 return b
for k in range(0,len(data),4):
 c.imwrite(f'local/detail{k}.jpg',np.vstack([np.hstack([pic(d['id'],int(t*(d['frames']-100))) for t in [.05,.16,.27,.38,.49,.60,.71,.82]]) for d in data[k:k+4]]))
