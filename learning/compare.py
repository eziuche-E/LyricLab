"""Run from LyricLab. Original files remain in the adjacent Snowfall directory."""
from pathlib import Path
import av,cv2 as cv,numpy as np,csv,hashlib,subprocess,os,json
dest=Path('learning')
sources=['Snowfall-With-Music.mp4','Snowfall-20s.mp4','Half-A-Man.mp4']
meta=[]
for id,name in enumerate(sources,1):
 path=Path('../Snowfall')/name
 out=dest/f'preview-{id}.mp4'
 subprocess.run([os.getenv('FFMPEG','ffmpeg'),'-y','-loglevel','error','-i',str(path),'-vf','scale=320:320','-c:v','libx264','-crf','29','-pix_fmt','yuv420p','-c:a','aac','-ac','1','-b:a','48k','-movflags','+faststart',str(out)],check=True)
 with av.open(str(path)) as file:
  stream=file.streams.video[0];fps=round(float(stream.average_rate));n=stream.frames
  sheet=np.zeros(((n+fps-1)//fps*32,fps*32,3),np.uint8)
  prev=None;rows=[]
  for i,f in enumerate(file.decode(video=0)):
   assert abs(f.time-i/fps)<.0001
   im=f.reformat(width=160,height=160,format='bgr24').to_ndarray()
   x,y=i%fps*32,i//fps*32
   sheet[y:y+32,x:x+32]=cv.resize(im,(32,32),interpolation=cv.INTER_AREA)
   gray=cv.cvtColor(im,cv.COLOR_BGR2GRAY)
   change=dx=dy=motion=0
   if prev is not None:
    change=cv.absdiff(prev,gray).mean()
    flow=cv.calcOpticalFlowFarneback(prev,gray,None,.5,2,13,2,5,1.1,0)[::4,::4]
    dx,dy=np.median(flow,axis=(0,1))*fps
    motion=np.median(np.linalg.norm(flow,axis=2))*fps
   rows.append([i,*[round(float(v),5) for v in (f.time,gray.mean(),change,dx,dy,motion)]])
   prev=gray
  assert n==len(rows)
  with open(dest/f'frames-{id}.csv','w',newline='') as fp:
   w=csv.writer(fp,lineterminator='\n');w.writerow('frame seconds luma change dx_per_s dy_per_s motion_per_s'.split());w.writerows(rows)
  assert cv.imwrite(str(dest/f'strip-{id}.jpg'),sheet,[cv.IMWRITE_JPEG_QUALITY,92])
 with av.open(str(out)) as check:
  assert sum(1 for f in check.decode(video=0))==n and check.streams.audio
 meta.append(dict(file=name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),fps=fps,frames=n,preview_bytes=out.stat().st_size))
 print(id,n,fps,out.stat().st_size,flush=True)
(dest/'versions.json').write_text(json.dumps(meta,indent=2))
def still(path,i):
 with av.open(str(path)) as a:
  st=a.streams.video[0];a.seek(int(i/float(st.average_rate)/float(st.time_base)),stream=st)
  for f in a.decode(video=0):
   if round(f.time*float(st.average_rate))==i:
    im=f.to_ndarray(format='bgr24')
    return cv.resize(im,(240,240),interpolation=cv.INTER_AREA)
 raise RuntimeError(i)
def tile(path,i,txt):
 im=cv.copyMakeBorder(still(path,i),0,31,0,0,cv.BORDER_CONSTANT,value=(44,28,21))
 cv.putText(im,txt,(9,261),cv.FONT_HERSHEY_SIMPLEX,.49,(182,218,255),1,cv.LINE_AA)
 return im
def ours(j,t):
 i=round(meta[j-1]['fps']*t)
 return tile(Path('../Snowfall')/sources[j-1],i,f'V{j}    {t:.2f}s    #{i}')
cv.imwrite(str(dest/'versions.jpg'),np.vstack([np.hstack([ours(j,t) for j in (1,2,3)]) for t in (1,3.25,5,8)]))
refs=list(json.loads(Path('catalog.json').read_text()).values())
def ref(j,i):return tile(Path('source')/refs[j-1]['file'],i,f'Ref {j:02}    {i/30:.2f}s    #{i}')
cv.imwrite(str(dest/'comparison.jpg'),np.vstack([np.hstack([ref(j,a),ref(j,b),ours(3,t),ours(3,u)]) for j,a,b,t,u in [(11,401,452,2.5,3.5),(5,195,214,12.9,14.4),(7,496,544,54,61.5)]]))

