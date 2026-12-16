from pathlib import Path
import av,cv2 as cv,numpy as np,csv,hashlib,json
cv.setNumThreads(1)
for name in ['source','frames','local']:Path(name).mkdir(exist_ok=True)
index=Path('catalog.json')
data=json.loads(index.read_text()) if index.exists() else {}
for path in sorted(Path('source').glob('*.mp4')):
 sha=hashlib.sha256(path.read_bytes()).hexdigest()
 if sha in data and Path('local/'+data[sha]['id']+'.jpg').exists():continue
 id=data[sha]['id'] if sha in data else f'{len(data)+1:02}'
 with av.open(str(path)) as file:
  stream=file.streams.video[0]
  stream.thread_type='AUTO'
  n=stream.frames
  assert n and stream.average_rate==30
  audio=np.zeros(n)
  with av.open(str(path)) as af:
   for sample in af.decode(audio=0):
    i=round(sample.time*30)
    if 0<=i<n:audio[i]=max(audio[i],np.sqrt(np.mean(sample.to_ndarray().astype(float)**2)))
  w=120;h=round(w*stream.height/stream.width)
  strip=np.zeros((((n+29)//30)*22,660,3),np.uint8)
  sheet=np.zeros((h*10,w*10,3),np.uint8)
  rows=[];prev=None
  for i,f in enumerate(file.decode(stream)):
   assert abs(f.time-i/30)<.0001,(i,f.time)
   im=f.reformat(width=w,height=h,format='bgr24').to_ndarray()
   gray=cv.cvtColor(im,cv.COLOR_BGR2GRAY)
   x,y=i%30*22,i//30*22
   strip[y:y+22,x:x+22]=cv.resize(im,(22,22),interpolation=cv.INTER_AREA)
   x,y=i%10*w,(i//10%10)*h
   sheet[y:y+h,x:x+w]=im
   if i%100==99 or i==n-1:
    assert cv.imwrite(f'local/{id}-{i//100:03}.jpg',sheet)
    sheet.fill(0)
   change=dx=dy=zoom=speed=0
   if prev is not None:
    change=cv.absdiff(gray,prev).mean()
    flow=cv.calcOpticalFlowFarneback(prev,gray,None,.5,2,13,2,5,1.1,0)[::4,::4]
    dx,dy=np.median(flow,axis=(0,1))
    speed=np.median(np.linalg.norm(flow,axis=2))
    Y,X=np.mgrid[:h:4,:w:4];X=X-w/2;Y=Y-h/2
    zoom=np.median((flow[:,:,0]*X+flow[:,:,1]*Y)/(X*X+Y*Y+1))
   rows.append([i,f.pts,*[round(float(v),5) for v in (f.time,gray.mean(),change,dx,dy,speed,zoom,audio[i])]])
   prev=gray
  assert len(rows)==n
  assert cv.imwrite(f'local/{id}.jpg',strip)
  with open(f'frames/{id}.csv','w',newline='') as out:
   writer=csv.writer(out,lineterminator='\n');writer.writerow('frame pts seconds luma change dx dy motion expansion audio_rms'.split());writer.writerows(rows)
  data[sha]=dict(id=id,file=path.name,frames=n,size=[stream.width,stream.height],fps=30,timebase=str(stream.time_base))
  index.write_text(json.dumps(data,indent=2))
  print(id,n,flush=True)

