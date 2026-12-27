import subprocess,sys,json
import numpy as np
path=sys.argv[1]
raw=subprocess.check_output(['ffmpeg','-v','error','-i',path,'-vf','fps=10,scale=320:180,format=gray','-f','rawvideo','-'])
n=len(raw)//(320*180); frames=np.frombuffer(raw[:n*320*180],dtype=np.uint8).reshape(n,180,320).astype(np.float32)
luma=frames.mean(axis=(1,2)); diff=np.abs(np.diff(frames,axis=0)).mean(axis=(1,2))
black=np.where(luma<10)[0].tolist(); frozen=[]; i=0
while i<len(diff):
    if diff[i]<0.02:
        j=i
        while j<len(diff) and diff[j]<0.02: j+=1
        if j-i>=2: frozen.append([round(i/10,1),round(j/10,1)])
        i=j
    else: i+=1
pops=np.where(diff>25)[0]
print(json.dumps({'bins_0.1s':int(n),'black_count':len(black),'frozen_spans':frozen,'diff_median':float(np.median(diff)),'diff_p99':float(np.percentile(diff,99)),'pop_count_gt25':int(len(pops)),'pop_times':[round(float(x/10),1) for x in pops]},indent=1))
