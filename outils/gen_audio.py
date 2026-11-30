import re, sys, subprocess, os, shutil
script, out = sys.argv[1], sys.argv[2]
title = sys.argv[3] if len(sys.argv)>3 else 'Coffre-Fort'
track = sys.argv[4] if len(sys.argv)>4 else '1'
VD = os.environ.get('VOICES_DIR','/tmp/tts')
V = {'THOMAS': VD+'/vits-piper-fr_FR-tom-medium/fr_FR-tom-medium.onnx',
     'ÉLISE': VD+'/vits-piper-fr_FR-siwis-medium/fr_FR-siwis-medium.onnx'}
SUB = [('Coffre-Fort','Coffre-Fort'),('Finary','Finari'),('Kubera','Koubéra'),('getquin','guette-kouine'),
 ('Sharesight','Chère-saïte'),('Portfolio Performance','Portfolio Perforemance'),('Ghostfolio','Gostfolio'),
 ('Banktivity','Banque-tivité'),('Wealthica','Ouelthica'),('ProjectionLab','Projection Labe'),('Pralana','Pralana'),
 ('Wealthfolio','Ouelthfolio'),('Maybe Finance','Méï-bi Faïnance'),('Sure ','Chour '),('Sure,','Chour,'),
 ('macOS','mac O S'),('Touch ID','Toutch aï di'),('Apple Silicon','Apeul Silicone'),('Apple','Apeul'),
 ('Mac','Mac'),('CELIAPP','céli-app'),('CELI','céli'),('REER','R E E R'),('Monte-Carlo','Monté-Carlo')]
tmp='/tmp/tts-seg'; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
segs=[]
for line in open(script, encoding='utf-8'):
    line=line.strip()
    if line.startswith('## ') and segs: segs.append(('PAUSE',1.2)); continue
    m=re.match(r'^(THOMAS|ÉLISE):\s*(.+)$', line)
    if not m: continue
    t=m.group(2).replace('«','').replace('»','')
    for a,b in SUB: t=t.replace(a,b)
    segs.append((m.group(1),t))
files=[]
for i,(who,t) in enumerate(segs):
    f=f'{tmp}/{i:03d}.wav'
    if who=='PAUSE':
        subprocess.run(['ffmpeg','-y','-loglevel','error','-f','lavfi','-i','anullsrc=r=22050:cl=mono','-t',str(t),f],check=True)
    else:
        raw=f'{tmp}/{i:03d}_raw.wav'
        subprocess.run([sys.executable,'-m','piper','-m',V[who],'--sentence-silence','0.35','--length-scale','1.05' if who=='THOMAS' else '1.0','-f',raw],input=t.encode(),check=True,capture_output=True)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',raw,'-af','apad=pad_dur=0.45','-ar','22050','-ac','1',f],check=True)
    files.append(f)
with open(f'{tmp}/list.txt','w') as l:
    for f in files: l.write(f"file '{f}'\n")
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{tmp}/list.txt','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','44100','-ac','1','-codec:a','libmp3lame','-b:a','96k',
  '-metadata','title='+title,'-metadata','artist=Coffre-Fort','-metadata','track='+track,out],check=True)
print(len(segs),'segments')
