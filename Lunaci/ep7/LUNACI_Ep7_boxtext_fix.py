# Replace AI-garbled box lettering with the real "LUNACI / BARCELONA" from the real box photo, tracked per frame.
import cv2, numpy as np, subprocess, sys
REAL=cv2.imread('/home/user/lunaci-Master/Lunaci/ep7/refs/LUNACI_box_real_front_ref.png')[1640:1755,1040:1365]  # LUNACI is 315px wide, starts 5px in
RM=cv2.cvtColor(REAL,cv2.COLOR_BGR2GRAY).astype(np.float32); RM=np.clip((RM-np.percentile(RM,50)-18)/120,0,1)
def run(src,out,t0,t1,roi,tpl,zoom):
    cap=cv2.VideoCapture(src); fps=cap.get(5); frames=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        frames.append(f)
    x0,y0,x1,y1=roi; tx0,ty0,tx1,ty1=tpl
    T=cv2.cvtColor(frames[int(t0*fps)][ty0:ty1,tx0:tx1],cv2.COLOR_BGR2GRAY); s=1.0; cx,cy=(tx0+tx1)/2,(ty0+ty1)/2
    rcx,rcy=(x0+x1)/2-cx,(y0+y1)/2-cy; lw=x1-x0
    for i in range(int(t0*fps),min(len(frames),int(t1*fps)+1)):
        g=cv2.cvtColor(frames[i],cv2.COLOR_BGR2GRAY); best=(-1,)
        for ds in (np.linspace(0.97,1.06,10) if zoom else [1.0]):
            ss=s*ds; Tt=cv2.resize(T,None,fx=ss,fy=ss); h,w=Tt.shape
            sx0,sy0=int(max(0,cx-w/2-30)),int(max(0,cy-h/2-30)); R=g[sy0:sy0+h+60,sx0:sx0+w+60]
            if R.shape[0]<h or R.shape[1]<w: continue
            m=cv2.matchTemplate(R,Tt,cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(m)
            if v>best[0]: best=(v,ss,sx0+p[0]+w/2,sy0+p[1]+h/2)
        _,s,cx,cy=best
        f=frames[i]; tcx,tcy=cx+rcx*s,cy+rcy*s; W=lw*s; H=W*0.36
        X0,Y0,X1,Y1=int(tcx-W*0.66),int(tcy-W*0.30),int(tcx+W*0.66),int(tcy+W*0.55)  # word + the garbled line under it
        reg=cv2.cvtColor(f[Y0:Y1,X0:X1],cv2.COLOR_BGR2GRAY); base=np.percentile(reg,30)
        mask=((reg>base+16)*255).astype(np.uint8); mask=cv2.dilate(mask,np.ones((3,3),np.uint8))
        full=np.zeros(g.shape,np.uint8); full[Y0:Y1,X0:X1]=mask
        f=cv2.inpaint(f,full,3,cv2.INPAINT_TELEA)
        k=W/315; P=cv2.resize(RM,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); ph,pw=P.shape
        px,py=int(tcx-W/2-5*k),int(tcy-H/2-8*k)
        col=np.array([200,212,222],np.float32)*0.82  # warm cream (BGR), dimmed to the clip's exposure
        a=P[...,None]; roi_=f[py:py+ph,px:px+pw].astype(np.float32)
        f[py:py+ph,px:px+pw]=(roi_*(1-a)+col*a).astype(np.uint8); frames[i]=f
    h,w=frames[0].shape[:2]; vw=cv2.VideoWriter('tmp_fix.mp4',cv2.VideoWriter_fourcc(*'mp4v'),fps,(w,h))
    for f in frames: vw.write(f)
    vw.release()
    subprocess.run(['ffmpeg','-v','error','-y','-i','tmp_fix.mp4','-i',src,'-map','0:v','-map','1:a','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','-c:a','copy',out],check=True)
# roi = LUNACI word box on the start frame; tpl = box-face patch used for tracking
run('c08.mp4','c08fx.mp4',2.9,4.2,(402,910,447,925),(360,795,530,960),False)
run('c11.mp4','c11fx.mp4',2.6,4.9,(408,922,452,937),(365,800,535,965),False)
run('c08v2.mp4','c08v2fx.mp4',3.3,4.9,(347,812,433,843),(240,660,520,850),True)
