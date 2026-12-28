"""python3 patch_shots.py gg12 s_soup,s_slow : draws only these shots of a Short again and sets them into the two finished halves in out/v (a minute instead of ten). Then mix and join as in fin3d.sh."""
import sys,subprocess,importlib,os
sys.path.insert(0,'/home/claude/studio'); os.chdir('/home/claude/studio')
ep,names=sys.argv[1],sys.argv[2].split(','); sys.argv=['x']; E=importlib.import_module(ep); import gg_base as GB
H=int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'out/v/{ep}-1.mp4'],capture_output=True,text=True).stdout.strip().strip(',')); N=round(E.TOTAL*30)     # where the first half really ends: rounding can move it by a frame
for half,(a0,b0) in enumerate(((0,H),(H,N)),1):
    P=[]
    for i,(a,f) in enumerate(E.SHOTS):
        if f.__name__ in names:
            fa=-(-round(E.STARTS[i]*30*1000)//1000); fb=-(-round(E.STARTS[i+1]*30*1000)//1000); fa,fb=max(fa,a0),min(fb,b0)
            if fa<fb: P.append((fa,fb))
    if not P: continue
    src=f'out/v/{ep}-{half}.mp4'; inp=['-i',src]; fl=[]; lab=[]; cur=a0; k=1
    for fa,fb in P:
        if fa>cur: fl.append(f'[0:v]trim=start_frame={cur-a0}:end_frame={fa-a0},setpts=PTS-STARTPTS[p{len(lab)}]'); lab.append(f'[p{len(lab)}]')
        q=f'out/v/{ep}-x{fa}.mp4'; GB.render(q,fa/30,fb/30); inp+=['-i',q]; fl.append(f'[{k}:v]setpts=PTS-STARTPTS[p{len(lab)}]'); lab.append(f'[p{len(lab)}]'); k+=1; cur=fb
    if cur<b0: fl.append(f'[0:v]trim=start_frame={cur-a0},setpts=PTS-STARTPTS[p{len(lab)}]'); lab.append(f'[p{len(lab)}]')
    out=src.replace('.mp4','.new.mp4'); subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-filter_complex',';'.join(fl)+';'+''.join(lab)+f'concat=n={len(lab)}:v=1[v]','-map','[v]','-r','30','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','30000',out],check=True)
    n=subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',out],capture_output=True,text=True).stdout.strip(); print(half,n,b0-a0); assert int(n.strip(','))==b0-a0; os.replace(out,src)
