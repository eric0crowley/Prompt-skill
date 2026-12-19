#!/usr/bin/env python3
"""Desktop x264 rate-control investigation, not either Android app.
Uses public-domain Xiph webm samples as lossy sources; prepares H.264 proxies.
Does not reproduce MediaCodec, Android metadata, Proton APK, energy or thermal behavior.
"""
import hashlib, json, os, pathlib, re, subprocess, time
from fractions import Fraction

ROOT=pathlib.Path(__file__).resolve().parent
FF=os.environ['FFMPEG']; PROBE=os.environ['FFPROBE']
POLICY=ROOT/'policy'
INPUTS=ROOT/'inputs'; OUTPUT=ROOT/'outputs'; OUTPUT.mkdir(exist_ok=True)

def invoke(cmd, label, capture=True):
    start=time.monotonic()
    p=subprocess.run([str(v) for v in cmd],text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    seconds=round(time.monotonic()-start,3)
    if p.returncode:
        raise RuntimeError(f'{label}: exit {p.returncode}\n{p.stderr[-3000:]}')
    return p,seconds

def hashfile(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for part in iter(lambda:f.read(1048576),b''): h.update(part)
    return h.hexdigest()

def probe(p):
    r,_=invoke([PROBE,'-v','error','-count_frames','-show_entries','format=duration,size,bit_rate:stream=index,codec_type,codec_name,width,height,avg_frame_rate,nb_read_frames,bit_rate,duration','-of','json',p],f'probe {p}')
    return json.loads(r.stdout)

def video(data): return next(s for s in data['streams'] if s['codec_type']=='video')
def nframes(data): return int(video(data)['nb_read_frames'])
def per_video_bps(data):
    v=video(data)
    return int(v['bit_rate']) if v.get('bit_rate') else int(data['format']['bit_rate'])

def lumi_policy(info):
    v=video(info); fps=float(Fraction(v['avg_frame_rate']))
    streams=info['streams']; a=next((x for x in streams if x['codec_type']=='audio'),None)
    ab=int(a.get('bit_rate',0)) if a else 0
    vb=int(v.get('bit_rate',0)); tb=int(info['format'].get('bit_rate',0))
    p,_=invoke(['java','-cp',POLICY,'com.lumi.compress.PolicyRunner',v['width'],v['height'],fps,vb,tb,ab],'Lumi policy')
    return int(p.stdout.strip()),{'width':v['width'],'height':v['height'],'fps':fps,'video_bps':vb,'total_bps':tb,'audio_bps':ab,'provenance':'ffprobe approximates MediaExtractor metadata; actual metadata may differ'}

def encode(inp,out,rate):
    audio=['-c:a','aac','-b:a','128k'] if any(s['codec_type']=='audio' for s in probe(inp)['streams']) else ['-an']
    cmd=[FF,'-hide_banner','-loglevel','error','-y','-i',inp,'-map','0:v:0','-map','0:a:0?', '-c:v','libx264',*rate,'-preset','veryfast','-threads','2',*audio,'-movflags','+faststart',out]
    _,seconds=invoke(cmd,f'encode {out.name}')
    return [str(x) for x in cmd],seconds

def score(src,out,base):
    si,oi=probe(src),probe(out)
    sv,ov=video(si),video(oi)
    assert nframes(si)==nframes(oi), f'frame mismatch {src}: {nframes(si)} vs {nframes(oi)}'
    assert (sv['width'],sv['height'])==(ov['width'],ov['height']), 'dimension mismatch'
    log=OUTPUT/(base+'-vmaf.json')
    vf=f'[0:v]settb=AVTB,setpts=PTS-STARTPTS[d];[1:v]settb=AVTB,setpts=PTS-STARTPTS[r];[d][r]libvmaf=n_threads=2:log_fmt=json:log_path={log}'
    invoke([FF,'-v','error','-i',out,'-i',src,'-filter_complex',vf,'-an','-f','null','-'],f'vmaf {base}')
    vm=json.loads(log.read_text())
    assert len(vm['frames'])==nframes(si), f'VMAF dropped frames: {base}'
    filt='[0:v]settb=AVTB,setpts=PTS-STARTPTS[d];[1:v]settb=AVTB,setpts=PTS-STARTPTS[r];[d][r]ssim'
    r,_=invoke([FF,'-hide_banner','-i',out,'-i',src,'-filter_complex',filt,'-an','-f','null','-'],f'ssim {base}')
    m=re.search(r'SSIM Y:.*All:([0-9.]+)',r.stderr)
    if not m: raise RuntimeError(f'SSIM absent for {base}')
    invoke([FF,'-v','error','-xerror','-i',out,'-map','0:v:0','-map','0:a:0?','-f','null','-'],f'decode {base}')
    return {'sha256':hashfile(out),'bytes':out.stat().st_size,'probe':oi,'vmaf_mean':vm['pooled_metrics']['vmaf']['mean'],'vmaf_frames':len(vm['frames']),'ssim_all':float(m.group(1)),'decode_ok':True,'av_sync_checked':False}

def main():
    names=['FourPeople_1280x720_60','Johnny_1280x720_60','vidyo1_720p_60fps']
    versions={'ffmpeg':invoke([FF,'-version'],'version')[0].stdout.splitlines()[0], 'ffprobe':invoke([PROBE,'-version'],'version')[0].stdout.splitlines()[0]}
    result={'description':'Desktop proxy only: NOT the Proton APK, NOT Lumi MediaCodec. Three face/video-call examples, no audio. Prepared 30 fps H.264 inputs are derived from pre-compressed WebM; VMAF uses those prepared inputs as references.','versions':versions,'cases':{}}
    for name in names:
        raw=INPUTS/(name+'.webm'); source=INPUTS/(name+'-h264.mp4')
        if not raw.is_file(): raise FileNotFoundError(raw)
        prep=[FF,'-v','error','-y','-i',raw,'-an','-vf','fps=30','-c:v','libx264','-preset','veryfast','-crf','18','-threads','2',source]
        invoke(prep,'prepare '+name)
        srcinfo=probe(source); rate,args=lumi_policy(srcinfo)
        entry={'original_url':f'https://media.xiph.org/video/derf/webm/{name}.webm','original_webm_sha256':hashfile(raw),'source_sha256':hashfile(source),'source_probe':srcinfo,'source_preparation_command':[str(x) for x in prep],'lumi_policy_bps':rate,'lumi_policy_metadata':args,'variants':{}}
        for kind,option in [('crf27',['-crf','27']),('lumi_policy_abr',['-b:v',str(rate)])]:
            out=OUTPUT/(name+'-'+kind+'.mp4'); cmd,sec=encode(source,out,option)
            entry['variants'][kind]=dict(score(source,out,name+'-'+kind),command=cmd,desktop_seconds_single_run=sec)
            print(name,kind,entry['variants'][kind]['bytes'],round(entry['variants'][kind]['vmaf_mean'],2),flush=True)
        matched=per_video_bps(entry['variants']['crf27']['probe'])
        out=OUTPUT/(name+'-abr_matched_crf.mp4'); cmd,sec=encode(source,out,['-b:v',str(matched)])
        entry['variants']['abr_matched_crf']=dict(score(source,out,name+'-abr_matched_crf'),command=cmd,desktop_seconds_single_run=sec,requested_video_bps=matched)
        print(name,'abr_matched_crf',entry['variants']['abr_matched_crf']['bytes'],round(entry['variants']['abr_matched_crf']['vmaf_mean'],2),flush=True)
        result['cases'][name]=entry
        (ROOT/'results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False))
    print('ALL_CASES_DONE',flush=True)
if __name__=='__main__': main()
