import soundfile as sf, re, os
from kokoro_onnx import Kokoro
exec(open('shots.py').read())
k=Kokoro('../tts/kokoro.onnx','../tts/voices.bin')
V_={'nar':('am_michael',.95,'en-us'),'walt':('bm_george',.9,'en-gb'),'radio':('am_onyx',.95,'en-us'),'nora':('af_sarah',.95,'en-us'),'mia':('af_nicole',1.0,'en-us'),'pham':('bf_emma',.9,'en-gb'),'eli':('am_puck',1.1,'en-us'),'ruth':('af_heart',.95,'en-us'),'finn':('am_liam',1.0,'en-us'),'summit':('af_nova',.9,'en-us'),'ana':('af_bella',.95,'en-us'),'tomas':('am_echo',1.05,'en-us'),'bran':('bm_fable',.88,'en-gb'),'nina':('af_kore',1.0,'en-us'),'greta':('bf_isabella',.92,'en-gb'),'pip':('af_sky',1.05,'en-us'),'rosa':('af_river',.98,'en-us'),'benno':('bm_lewis',.9,'en-gb'),'juno':('bf_lily',1.02,'en-gb'),'medic':('af_alloy',1.0,'en-us'),'lia':('af_jessica',.97,'en-us'),'mat':('am_adam',.95,'en-us'),'oda':('bf_alice',.9,'en-gb'),'luka':('am_puck',1.08,'en-us'),'mara':('af_aoede',.95,'en-us'),'pilot':('am_eric',.95,'en-us'),'hedda':('bf_emma',.95,'en-gb'),'oscar':('am_puck',1.12,'en-us'),'karl':('bm_lewis',.86,'en-gb'),'idris':('bm_daniel',.9,'en-gb'),'nell':('af_sky',1.04,'en-us'),'cat':('af_kore',1.0,'en-us'),'mum':('af_heart',.82,'en-us'),'dot':('bf_isabella',.95,'en-gb'),'leo':('am_liam',1.0,'en-us'),'edda':('bf_emma',.9,'en-gb'),'tor':('am_fenrir',1.0,'en-us'),'ilse':('af_sarah',.88,'en-us'),'arne':('bm_lewis',.82,'en-gb'),'lina':('bf_lily',1.12,'en-gb'),'gus':('bm_daniel',.84,'en-gb'),'tilda':('af_sky',1.1,'en-us'),'ove':('bm_george',.82,'en-gb'),'hanne':('af_nicole',.95,'en-us'),'gunnar':('am_puck',1.04,'en-us')}
def prep(t):
    return t.replace('’',"'").replace('‘',"'").replace('“','').replace('”','').replace('…','...').replace('J. U. M. P.','J... U... M... P.')
os.makedirs('vo',exist_ok=True)
for i,s in enumerate(S):
    if not s['text'] or os.path.exists(f'vo/{i:03d}.wav'): continue
    v,sp,lg=V_[s.get('voice','nar')]
    a,sr=k.create(prep(s['text']),voice=v,speed=sp,lang=lg); sf.write(f'vo/{i:03d}.wav',a,sr)
print('done',len(S))
