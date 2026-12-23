# Remove the AI push-in in v11: warp every frame onto the last frame's framing (similarity transform from ORB matches).
import cv2, numpy as np, subprocess
cap=cv2.VideoCapture('v11.mp4'); fps=cap.get(5); F=[]
while True:
    ok,f=cap.read()
    if not ok: break
    F.append(f)
ref=F[-1]; orb=cv2.ORB_create(3000); bf=cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True)
kr,dr=orb.detectAndCompute(cv2.cvtColor(ref,cv2.COLOR_BGR2GRAY),None)
h,w=ref.shape[:2]; out=[]; scales=[]
for f in F:
    k,d=orb.detectAndCompute(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),None)
    m=sorted(bf.match(d,dr),key=lambda x:x.distance)[:600]
    M,_=cv2.estimateAffinePartial2D(np.float32([k[x.queryIdx].pt for x in m]),np.float32([kr[x.trainIdx].pt for x in m]),method=cv2.RANSAC,ransacReprojThreshold=3)
    scales.append(float(np.hypot(M[0,0],M[1,0]))); out.append(M)
# smooth transforms over time so the people's own motion is not dragged by matching noise
A=np.array(out); K=5; Asm=np.array([A[max(0,i-K):i+K+1].mean(0) for i in range(len(A))])
vw=cv2.VideoWriter('tmp_v11.mp4',cv2.VideoWriter_fourcc(*'mp4v'),fps,(w,h))
for f,M in zip(F,Asm): vw.write(cv2.warpAffine(f,M,(w,h),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT))
vw.release()
subprocess.run(['ffmpeg','-v','error','-y','-i','tmp_v11.mp4','-i','v11.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','-c:a','copy','v11s.mp4'],check=True)
print('scale first/mid/last', round(scales[0],3), round(scales[len(scales)//2],3), round(scales[-1],3))
