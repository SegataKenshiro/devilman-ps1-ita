"""Trascrizione locale (Whisper large-v3 gia' sul Mac, senza rete). trascrivi.py <uscita> <wav>..."""
import sys,json,os,glob
os.environ['HF_HUB_OFFLINE']='1'
import mlx_whisper
M=glob.glob(os.path.expanduser('~/.cache/huggingface/hub/models--mlx-community--whisper-large-v3-mlx/snapshots/*'))[0]
PR='デビルマン。不動明、飛鳥了、飛鳥教授、牧村美樹、ススム、タレちゃん、サッちゃん、シレーヌ、カイム、ジンメン、ゲルマー、アグウェル、デーモン、ジョン。'
o=sys.argv[1]; os.makedirs(o,exist_ok=True)
for f in sys.argv[2:]:
    q=f'{o}/{os.path.basename(f)[:-4]}.json'
    if os.path.exists(q): continue
    r=mlx_whisper.transcribe(f,path_or_hf_repo=M,language='ja',word_timestamps=False,condition_on_previous_text=False,initial_prompt=PR)
    s=[dict(da=round(x['start'],2),a=round(x['end'],2),t=x['text'],p=round(x['avg_logprob'],2),ns=round(x['no_speech_prob'],2)) for x in r['segments']]
    json.dump(s,open(q,'w'),ensure_ascii=False)
