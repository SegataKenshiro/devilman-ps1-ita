"""riascolta.py <serie> n,n,n : seconda trascrizione con i nomi come suggerimento, su audio amplificato e filtrato in piu' varianti"""
import sys,mlx_whisper,os,subprocess,tempfile
L=os.path.dirname(os.path.abspath(__file__))+'/../lavoro/voci/wav/'
P='デビルマン。不動明、飛鳥了、牧村美樹、タレちゃん、サッちゃん、ススム君。デーモン族、勇者アモン、大魔王ゼノン、魔将軍ザン、アグウェル、ゲルマー、ジンメン、シレーヌ、カイム、サイコジェニー。甲羅、人殺し、虫けら、生き地獄。'
for n in sys.argv[2].split(','):
    f=f'{L}{sys.argv[1]}_{int(n):03d}.wav';r=[]
    for flt in('loudnorm','loudnorm,atempo=0.85,adelay=600'):
        t=tempfile.mktemp(suffix='.wav');subprocess.run(['ffmpeg','-v','error','-i',f,'-af',flt,'-ar','16000',t]);
        x=mlx_whisper.transcribe(t,path_or_hf_repo=sys.argv[3] if len(sys.argv)>3 else 'mlx-community/whisper-large-v3-mlx',language='ja',initial_prompt=P,condition_on_previous_text=False,temperature=0)
        os.remove(t);r.append(x['text'].strip()[:90])
    print(n,' || '.join(r),flush=True)
