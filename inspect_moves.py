from detail import *
cases=[('01',705,10),('02',442,6),('03',485,8),('04',450,7),('05',174,8),('06',790,10),('07',460,12),('08',478,10),('09',310,7),('10',660,8),('11',389,9),('12',110,66)]
for k in [0,6]:
 c.imwrite(f'local/m{k}.jpg',np.vstack([np.hstack([pic(i,f+j*d) for j in range(8)]) for i,f,d in cases[k:k+6]]))
print(sum(d['frames'] for d in data))
for d in data:
 a=np.loadtxt('frames/'+d['id']+'.csv',delimiter=',',skiprows=1)
 print(d['id'],np.round(np.percentile(a[:,7],[50,90]),2),np.argsort(a[:,4])[-4:])
