"""python3 engine/tts.py <episode>  - voice for script.json, checked by transcribing it back, plus timing.json.
script.json: {"size":[w,h],"pace":1.17,"temperature":0.8,"gap":0.16,"scenes":[{"id","lines":[[spoken, caption, {options}],...]}]}"""
import base64,difflib,hashlib,json,os,re,subprocess,sys,time,urllib.error,urllib.request,uuid,wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));EP=sys.argv[1];D=f'{R}/episodes/{EP}';C=f'{R}/work/tts';os.makedirs(C,exist_ok=True);os.makedirs(D+'/voice',exist_ok=True)
J=json.load(open(D+'/script.json'));SR=48000;KEY=os.environ.get('SARVAM_API_KEY','placeholder')
def post(p,b,ct):
    for a in range(6):
        try:return json.load(urllib.request.urlopen(urllib.request.Request('https://api.sarvam.ai/'+p,b,{'content-type':ct,'api-subscription-key':KEY,'user-agent':'curl/8'}),timeout=60))
        except urllib.error.HTTPError as e:
            if e.code not in(429,500,502,503) or a==5:raise SystemExit(f'{e.code} {e.read()[:300]}')
            time.sleep(2*(a+1))
def say(l):
    o=(l[2] if len(l)>2 else {});b=dict(text=l[0],target_language_code='hi-IN',model='bulbul:v3',speaker=J.get('speaker','shubh'),pace=o.get('pace',J.get('pace',1.17)),temperature=o.get('temperature',J.get('temperature',.8)),speech_sample_rate=SR)
    f=f"{C}/{hashlib.sha1(json.dumps([b,o.get('take',0)],sort_keys=True).encode()).hexdigest()[:16]}.wav"
    if not os.path.exists(f):
        d=base64.b64decode(post('text-to-speech',json.dumps(b).encode(),'application/json')['audios'][0]);open(f,'wb').write(d)
    if not os.path.exists(f+'.txt'):
        k=uuid.uuid4().hex;q=b''.join(f'--{k}\r\nContent-Disposition: form-data; name="{n}"\r\n\r\n{v}\r\n'.encode() for n,v in(('model','saarika:v2.5'),('language_code','hi-IN')))+f'--{k}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n'.encode()+open(f,'rb').read()+f'\r\n--{k}--\r\n'.encode()
        open(f+'.txt','w').write(post('speech-to-text',q,'multipart/form-data; boundary='+k).get('transcript',''))
    w=wave.open(f);a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
    on=np.flatnonzero(np.abs(a)>.012);a=a[max(0,on[0]-SR//50):min(len(a),on[-1]+SR//14)].copy();a*=.1/np.sqrt(np.mean(a[np.abs(a)>.01]**2));k=SR//200;a[:k]*=np.linspace(0,1,k);a[-k:]*=np.linspace(1,0,k)
    return a,open(f+'.txt').read()
syl=lambda w:max(1,len(re.findall(r'[aeiou]+',w.lower())))+.35*len(re.findall(r'[^aeiou\W\d]',w.lower()))+sum(1.6 for _ in re.findall(r'\d',w))
def words(a,cap,t0):
    h=480;e=np.array([np.sqrt((a[i:i+h]**2).mean()) for i in range(0,len(a)-h,h)]);on=e>max(.012,e.max()*.045);N=len(a)/SR;sil=[];k=0
    while k<len(on):
        if on[k]:k+=1;continue
        j=k
        while j<len(on) and not on[j]:j+=1
        if j-k>=8 and k>0 and j<len(on):sil.append((k*h/SR,j*h/SR))
        k=j
    ph=[[]]
    for x in cap.split():
        ph[-1].append(x)
        if x[-1] in ',.?!':ph.append([])
    ph=[p for p in ph if p];We=[sum(map(syl,p)) for p in ph];talk=N-sum(b-a_ for a_,b in sil);sp=lambda t:t-sum(min(b,t)-a_ for a_,b in sil if a_<t);br=[];last=-1;cum=0
    for p in We[:-1]:
        cum+=p;tg=cum/sum(We)*talk;c=[(abs(sp(sil[i][0])-tg)-.6*(sil[i][1]-sil[i][0]),i) for i in range(last+1,len(sil)) if abs(sp(sil[i][0])-tg)<.7]
        if c:last=min(c)[1];br.append(sil[last])
        else:br.append(None)
    st=.02;out=[];cur=[]
    for i,p in enumerate(ph):
        cur+=p;end=N-.07 if i==len(ph)-1 else br[i] and br[i][0]
        if end:
            q=[syl(z) for z in cur];c=0
            for z,s in zip(cur,q):out.append([z,round(t0+st+(end-st)*c/sum(q),3),round(t0+st+(end-st)*(c+s)/sum(q),3)]);c+=s
            if i<len(ph)-1:st=br[i][1];cur=[]
    return out
L=[l for s in J['scenes'] for l in s['lines']];A=iter(list(ThreadPoolExecutor(5).map(say,L)));T=.08;parts=[np.zeros(int(T*SR))];T=len(parts[0])/SR;out=[];gap=J.get('gap',.16);norm=lambda s:re.sub(r'[^\u0900-\u093b\u093d-\u097f]','',s)
for s in J['scenes']:
    sc=dict(id=s['id'],start=round(T,3),lines=[],words=[])
    for i,l in enumerate(s['lines']):
        a,hd=next(A);r=difflib.SequenceMatcher(None,norm(l[0]),norm(hd)).ratio()
        if r<J.get('warn',.9):print(f"{s['id']}.{i} {r:.2f} SAID {l[0]} | HEARD {hd}")
        sc['lines'].append(round(T,3));sc['words']+=words(a,l[1],T);o=l[2] if len(l)>2 else {};g=np.zeros(int(SR*o.get('gap',gap if i<len(s['lines'])-1 else gap+J.get('scene_gap',.06))));parts+=[a,g];T+=(len(a)+len(g))/SR
    sc['end']=round(T,3);out.append(sc)
parts.append(np.zeros(int(SR*J.get('tail',.9))));full=np.concatenate(parts);json.dump(dict(size=J['size'],duration=len(full)/SR,scenes=out),open(D+'/timing.json','w'),indent=1)
subprocess.run(['ffmpeg','-v','error','-y','-f','f64le','-ar',str(SR),'-ac','1','-i','-','-af','highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7,volume=1.3dB,alimiter=limit=0.84:level=false,aresample=48000','-ac','1','-b:a','160k',D+'/voice/voice.mp3'],input=full.tobytes(),check=True)
print('total',round(len(full)/SR,1),[(s['id'],round(s['end']-s['start'],1)) for s in out])
