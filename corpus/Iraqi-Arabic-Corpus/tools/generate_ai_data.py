#!/usr/bin/env python3
"""Generate clearly labeled Iraqi Arabic draft records using the live Manus LLM proxy.
No generated record is represented as human-authored or human-verified.
"""
import json, os, requests, concurrent.futures, time, sys
from pathlib import Path

ROOT=Path('/home/ubuntu/Iraqi-Arabic-Corpus')
MODEL='gpt-6-luna'
BASE=os.environ['OPENAI_API_BASE'].rstrip('/')
KEY=os.environ['OPENAI_API_KEY']
SYS=("اكتب مواد عربية عراقية محكية طبيعية ومتنوعة. لا تخلطها بالمصرية أو الشامية أو الخليجية. "
     "لا تفرط في گ/چ ولا تستخدم إن رابطاً في المحادثة اليومية. لا تخترع تعبيرات غريبة أو أمثالاً منسوبة. "
     "لا تدّعِ أن عبارة محلية تخص منطقة بعينها من دون ثقة؛ استخدم وصف غير محدد إقليمياً. "
     "نوّع المفردات والتراكيب والسياقات، وتجنب القوالب المتكررة. كل المخرجات مسودات مولدة آلياً غير مراجعة من متحدث عراقي.")

SPECS={
 'vocabulary':{
  'n':35,'path':'vocabulary/vocabulary_ai_generated.jsonl',
  'schema':{'type':'object','properties':{'items':{'type':'array','items':{'type':'object','properties':{
    'term':{'type':'string'},'meaning_fusha':{'type':'string'},'explanation_iraqi':{'type':'string'},'example':{'type':'string'},
    'part_of_speech':{'type':'string'},'alternatives':{'type':'array','items':{'type':'string'}},'regional_scope':{'type':'string'},
    'usage_notes':{'type':'string'},'confidence_note':{'type':'string'}},'required':['term','meaning_fusha','explanation_iraqi','example','part_of_speech','alternatives','regional_scope','usage_notes','confidence_note'],'additionalProperties':False}}},'required':['items'],'additionalProperties':False},
  'prompt':"أنشئ 35 مدخلاً معجمياً لكلمات أو تعابير عراقية شائعة وموثوقة فقط؛ لا تحاول إكمال العدد بمفردات مشكوك بها. إذا لم تعرف كلمة بثقة عالية فلا تدرجها. أضف معنى فصيحاً وشرحاً عراقياً ومثالاً قصيراً طبيعياً ونوع الكلمة وبدائل معروفة. اجعل regional_scope='unspecified' ما لم تكن واثقاً من نطاق ضيق، واكتب ذلك بتحفظ. لا تدرج أسماء أشخاص أو بيانات خاصة."
 },
 'sentences':{
  'n':60,'path':'sentences/sentences_ai_generated.jsonl',
  'schema':{'type':'object','properties':{'items':{'type':'array','items':{'type':'object','properties':{
    'text':{'type':'string'},'domain':{'type':'string'},'communicative_function':{'type':'string'},'length_type':{'type':'string'},'regional_scope':{'type':'string'}},
    'required':['text','domain','communicative_function','length_type','regional_scope'],'additionalProperties':False}}},'required':['items'],'additionalProperties':False},
  'prompt':"اكتب 60 جملة عراقية أصلية متنوعة، لا حوارات، ولا نسخ لقوالب متكررة. وزعها بين اليومي والعائلة والعمل والدراسة والشراء والمواصلات والصحة والتقنية والطقس والمشاعر والشرح والنصيحة والرفض والاستغراب. اجعل معظمها جمل محكية طبيعية وبعضها رسمية/شبه رسمية عند الحاجة. لا تكرر بداية الجملة أو تركيبها. أعد لكل جملة النص والمجال والوظيفة التداولية وطولها ونطاقها الإقليمي، واجعل النطاق غير محدد إن لم تكن واثقاً."
 },
 'conversations':{
  'n':12,'path':'conversations/conversations_ai_generated.jsonl',
  'schema':{'type':'object','properties':{'items':{'type':'array','items':{'type':'object','properties':{
    'topic':{'type':'string'},'context':{'type':'string'},'regional_scope':{'type':'string'},
    'turns':{'type':'array','items':{'type':'object','properties':{'speaker':{'type':'string'},'text':{'type':'string'}},'required':['speaker','text'],'additionalProperties':False}}},
    'required':['topic','context','regional_scope','turns'],'additionalProperties':False}}},'required':['items'],'additionalProperties':False},
  'prompt':"أنشئ 12 محادثة عراقية مختلفة تماماً، كل واحدة بين شخصين وبها 6 إلى 9 أدوار متبادلة. نوّع المواقف: طلب خدمة، محل، مشكلة هاتف، زيارة عائلية، مواصلات، اعتذار، شرح فكرة، موعد عمل، سؤال صحي عام، موقف يومي، نقاش خفيف، طلب مساعدة. اجعل لكل محادثة مساراً طبيعياً فيه سؤال وجواب أو استيضاح وتطور، لا تبدأ جميعها بتحية. تجنب النكات المصطنعة والبيانات الشخصية."
 },
 'translation':{
  'n':50,'path':'translation/fusha_to_iraqi_ai_generated.jsonl',
  'schema':{'type':'object','properties':{'items':{'type':'array','items':{'type':'object','properties':{
    'fusha':{'type':'string'},'iraqi':{'type':'string'},'reason':{'type':'string'},'formality':{'type':'string'},'context':{'type':'string'}},
    'required':['fusha','iraqi','reason','formality','context'],'additionalProperties':False}}},'required':['items'],'additionalProperties':False},
  'prompt':"أنشئ 50 زوجاً غير مكرر، كل زوج فيه جملة أصلية بالفصحى وصياغة عراقية طبيعية تعيد بناء المعنى ولا تستبدل كلمات فقط. نوّع الوظائف والسياقات (استفسار، خدمة، دراسة، عمل، توجيه، تقني، عائلي، اعتذار، موافقة، اعتراض). تجنب أن تكون الجملة الفصحى نفسها متوقعة أو قوالب متشابهة. أضف سبب الصياغة ودرجة الرسمية والسياق."
 },
 'preference':{
  'n':40,'path':'preference/preference_pairs_ai_generated.jsonl',
  'schema':{'type':'object','properties':{'items':{'type':'array','items':{'type':'object','properties':{
    'preferred':{'type':'string'},'less_natural':{'type':'string'},'reason':{'type':'string'},'context':{'type':'string'},'label':{'type':'string'},'regional_caveat':{'type':'string'}},
    'required':['preferred','less_natural','reason','context','label','regional_caveat'],'additionalProperties':False}}},'required':['items'],'additionalProperties':False},
  'prompt':"أنشئ 40 زوج تفضيل مختلفاً يشرح الفرق بين صياغة عراقية طبيعية وأخرى أقل طبيعية في السياق. لا تصف التنوع الإقليمي بأنه خطأ. استخدم تسميات دقيقة مثل 'ترجمة حرفية'، 'أفصح من السياق'، 'غير عراقي في هذا السياق'، 'محلي محدود'، 'صحيح لكنه أقل شيوعاً'. اجعل الجمل المرفوضة معقولة وغير كاريكاتورية، واذكر تحفظاً إقليمياً. لا تكرر مثالاً بعينه."
 },
 'tests':{
  'n':20,'path':'tests/naturalness_tests_ai_generated.jsonl',
  'schema':{'type':'object','properties':{'items':{'type':'array','items':{'type':'object','properties':{
    'task_type':{'type':'string'},'prompt':{'type':'string'},'options':{'type':'array','items':{'type':'string'}},'correct_index':{'type':'integer'},'explanation':{'type':'string'}},
    'required':['task_type','prompt','options','correct_index','explanation'],'additionalProperties':False}}},'required':['items'],'additionalProperties':False},
  'prompt':"أنشئ 20 سؤال اختبار متعدد الأنماط باللهجة العراقية: اختيار الطبيعي من خيارين أو ثلاثة، اكتشاف الترجمة الحرفية، اختيار مفردة للسياق، وتصحيح تركيب. في كل سجل prompt والسياق والخيارات، correct_index صفري، وتفسير قصير. لا تجعل التمييز قائماً على كلمة واحدة وحدها، وراعِ أن بعض الصيغ صحيحة محلياً. تجنب الأسئلة التي لا جواب لها بوضوح."
 }
}

def call_one(key,spec):
    schema={'name':key+'_batch','strict':True,'schema':spec['schema']}
    body={'model':MODEL,'messages':[{'role':'system','content':SYS},{'role':'user','content':spec['prompt']}],
          'response_format':{'type':'json_schema','json_schema':schema},'max_completion_tokens':4096,
          'reasoning':{'effort':'low'}}
    err=None
    for attempt in range(3):
      try:
        r=requests.post(BASE+'/chat/completions',headers={'Authorization':'Bearer '+KEY,'Content-Type':'application/json'},json=body,timeout=240)
        data=r.json()
        if r.status_code>=400 or 'error' in data: raise RuntimeError(str(data)[:1200])
        choice=data['choices'][0]
        if choice.get('finish_reason')=='length': raise RuntimeError('output_truncated')
        payload=json.loads(choice['message']['content'])
        items=payload['items']
        if not items: raise RuntimeError('empty_items')
        return key,items,{'prompt_tokens':data.get('usage',{}).get('prompt_tokens'),'completion_tokens':data.get('usage',{}).get('completion_tokens')}
      except Exception as e:
        err=str(e); time.sleep(attempt+1)
    raise RuntimeError(f'{key}: {err}')

def write_jsonl(path,items,prefix,kind,usage):
    p=ROOT/path; p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8',newline='\n') as f:
      for i,item in enumerate(items,1):
        item=dict(item)
        item.update({'id':f'{prefix}-{i:05d}','origin':'ai_generated','generation_model':MODEL,
          'native_review_status':'not_reviewed','dialect_confidence':None,
          'license_status':'not separately assessed; check service terms before redistribution'})
        f.write(json.dumps(item,ensure_ascii=False)+'\n')
    return len(items)

if __name__=='__main__':
    selected=set(sys.argv[1:])
    specs={k:v for k,v in SPECS.items() if not selected or k in selected}
    summary={}; failures={}
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
      futures={pool.submit(call_one,key,spec):key for key,spec in specs.items()}
      for fut in concurrent.futures.as_completed(futures):
        key=futures[fut]
        try:
          key,items,usage=fut.result()
          spec=SPECS[key]
          n=write_jsonl(spec['path'],items,key.upper()+'-AI',key,usage)
          summary[key]={'rows':n,'usage':usage,'file':spec['path']}
        except Exception as e:
          failures[key]=str(e)
    report={'model':MODEL,'synthetic_rows':sum(x['rows'] for x in summary.values()),'human_reviewed_rows':0,'categories':summary,'failures':failures}
    (ROOT/'AI_GENERATION_REPORT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))
