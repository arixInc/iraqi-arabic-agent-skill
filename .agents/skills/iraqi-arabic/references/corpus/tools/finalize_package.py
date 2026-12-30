#!/usr/bin/env python3
"""Validate, split, and package the mixed human-source/AI-draft corpus."""
import json, hashlib, zipfile, csv, re
from pathlib import Path
ROOT=Path('/home/ubuntu/Iraqi-Arabic-Corpus')
OUT=Path('/home/ubuntu/Iraqi-Arabic-Corpus.zip')

def read_jsonl(rel):
 p=ROOT/rel
 if not p.exists(): return []
 rows=[]
 for n,line in enumerate(p.read_text(encoding='utf-8').splitlines(),1):
  if not line.strip(): raise ValueError(f'blank JSONL row {rel}:{n}')
  rows.append(json.loads(line))
 return rows

def write_jsonl(rel,rows):
 p=ROOT/rel; p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',encoding='utf-8',newline='\n') as f:
  for row in rows: f.write(json.dumps(row,ensure_ascii=False)+'\n')

# Remove the unsanitized upstream copy; retain only redacted derived text and attribution.
unsafe=ROOT/'sources/organic_iraqi_sample_original.csv'
if unsafe.exists(): unsafe.unlink()

human_sent=read_jsonl('sentences/sentences.jsonl')
for r in human_sent: r['origin']='human_source'; r['native_review_status']='not_reviewed'
write_jsonl('sentences/sentences.jsonl',human_sent)
human_lex=read_jsonl('vocabulary/vocabulary.jsonl')
for r in human_lex: r['origin']='human_source_lexical_observation'
write_jsonl('vocabulary/vocabulary.jsonl',human_lex)

paths={
 'ai_vocab':'vocabulary/vocabulary_ai_generated.jsonl',
 'ai_sent':'sentences/sentences_ai_generated.jsonl',
 'ai_conv':'conversations/conversations_ai_generated.jsonl',
 'ai_trans':'translation/fusha_to_iraqi_ai_generated.jsonl',
 'ai_pref':'preference/preference_pairs_ai_generated.jsonl',
 'ai_tests':'tests/naturalness_tests_ai_generated.jsonl',
}
sets={k:read_jsonl(p) for k,p in paths.items()}
# Exact duplicate checks per semantic surface; keep first occurrence deterministically.
def dedupe(rows,key,category):
 seen=set(); keep=[]; removed=0
 for r in rows:
  val=r.get(key,'')
  norm=' '.join(str(val).split())
  if norm in seen: removed+=1; continue
  seen.add(norm); keep.append(r)
 return keep,removed
checks={}
for name,key in [('ai_sent','text'),('ai_vocab','term'),('ai_trans','iraqi'),('ai_pref','preferred'),('ai_tests','prompt')]:
 sets[name],checks[name+'_duplicates_removed']=dedupe(sets[name],key,name)
# Save deduped files back.
for name,rel in paths.items(): write_jsonl(rel,sets[name])
# Check test shape and ensure answers index a real option.
for i,r in enumerate(sets['ai_tests'],1):
 opts=r.get('options',[]); ans=r.get('correct_index')
 if len(opts)<2 or not isinstance(ans,int) or ans<0 or ans>=len(opts):
  raise ValueError(f'invalid test options/answer at row {i}')
# Check conversation turn shape, length and alternate speakers.
for i,r in enumerate(sets['ai_conv'],1):
 turns=r.get('turns',[])
 if len(turns)<4: raise ValueError(f'conversation too short at row {i}')
 for t in turns:
  if not t.get('speaker') or not t.get('text','').strip(): raise ValueError(f'invalid turn at row {i}')

# Build instruction examples only from AI-origin material; human-source candidates remain out of SFT.
sft=[]
for r in sets['ai_sent']:
 user=f"اكتب صياغة قصيرة طبيعية باللهجة العراقية عن: {r.get('domain','موضوع يومي')}، بوظيفة: {r.get('communicative_function','تعبير يومي')}."
 sft.append({'id':'SFT-'+r['id'],'messages':[{'role':'user','content':user},{'role':'assistant','content':r['text']}],
  'origin':'ai_generated','native_review_status':'not_reviewed','source_record_ids':[r['id']]})
for r in sets['ai_trans']:
 sft.append({'id':'SFT-'+r['id'],'messages':[{'role':'user','content':'حوّل الجملة التالية إلى صياغة عراقية طبيعية مع الحفاظ على معناها: '+r['fusha']},{'role':'assistant','content':r['iraqi']}],
  'origin':'ai_generated','native_review_status':'not_reviewed','source_record_ids':[r['id']]})
for r in sets['ai_conv']:
 transcript='\n'.join(f"{t['speaker']}: {t['text']}" for t in r['turns'])
 sft.append({'id':'SFT-'+r['id'],'messages':[{'role':'user','content':f"اكتب محادثة عراقية طبيعية عن {r.get('topic','موضوع يومي')}. السياق: {r.get('context','')}"},{'role':'assistant','content':transcript}],
  'origin':'ai_generated','native_review_status':'not_reviewed','source_record_ids':[r['id']]})
# Deterministic 80/10/10 split by source id hash. This avoids source-ID ordering bias.
splits={'train':[],'validation':[],'test':[]}
for row in sft:
 digest=int(hashlib.sha256(row['id'].encode()).hexdigest()[:8],16)%100
 bucket='train' if digest<80 else ('validation' if digest<90 else 'test')
 splits[bucket].append(row)
for bucket,rows in splits.items(): write_jsonl(f'training/{"sft_train" if bucket=="train" else bucket}.jsonl',rows)

counts={
 'human_source_sentence_candidates':len(human_sent),
 'human_source_observed_token_forms':len(human_lex),
 'ai_generated_vocabulary_drafts':len(sets['ai_vocab']),
 'ai_generated_sentences':len(sets['ai_sent']),
 'ai_generated_conversations':len(sets['ai_conv']),
 'ai_generated_translation_pairs':len(sets['ai_trans']),
 'ai_generated_preference_pairs':len(sets['ai_pref']),
 'ai_generated_tests':len(sets['ai_tests']),
 'sft_train':len(splits['train']),'sft_validation':len(splits['validation']),'sft_test':len(splits['test']),
 'human_reviewed_records':0,
 'training_approved_human_records':0,
}
# Write a compact, factual generation report.
report={'model':'gpt-6-luna','human_reviewed_rows':0,'categories':{
 'vocabulary':{'rows':counts['ai_generated_vocabulary_drafts'],'file':paths['ai_vocab']},
 'sentences':{'rows':counts['ai_generated_sentences'],'file':paths['ai_sent']},
 'conversations':{'rows':counts['ai_generated_conversations'],'file':paths['ai_conv']},
 'translation':{'rows':counts['ai_generated_translation_pairs'],'file':paths['ai_trans']},
 'preference':{'rows':counts['ai_generated_preference_pairs'],'file':paths['ai_pref']},
 'tests':{'rows':counts['ai_generated_tests'],'file':paths['ai_tests']},
},'exact_duplicates_removed':checks,'notes':['All AI-generated records are marked origin=ai_generated and native_review_status=not_reviewed.','No AI-generated output is represented as human-authored or human-verified.']}
(ROOT/'AI_GENERATION_REPORT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

manifest={
 'project':'Iraqi Arabic Language Corpus','release_type':'mixed_human_source_and_ai_drafts','created_utc':'2026-12-30',
 'synthetic_data_included':True,
 'sources':[{'id':'organic_iraqi_sample','url':'https://huggingface.co/datasets/ebubekr53/organic-iraqi-arabic-dialect-dataset','publisher':'Ebubekir Siddik Kul','declared_license':'CC BY 4.0','published_rows':1000,'included_records':len(human_sent),'type':'human-authored source texts; dataset-card claim; not independently audited'},
 {'id':'manus_llm_generation','model':'gpt-6-luna','license_status':'not separately assessed; check service terms before redistribution','human_reviewed':False}],
 'counts':counts,
 'quality_policy':'Human source text is marked unreviewed; AI generated records are separately tagged and unreviewed. No records are marked dialect-verified. Human-source candidates are not used for SFT.',
 'processing':{'published_rows':1000,'arabic_script_rows_retained':len(human_sent),'non_arabic_only_rows_omitted':12,'exact_duplicates_removed':0,'phone_like_sequences_redacted':5},
 'files':{k:v for k,v in paths.items()},
 'training_files':['training/sft_train.jsonl','training/validation.jsonl','training/test.jsonl'],
 'target_gaps':{'annotated_vocabulary_target':10000,'approved_sentences_target':20000,'conversations_target':2000,'parallel_translation_target':10000,'preference_pairs_target':5000,'tests_target':5000}
}
(ROOT/'MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
coverage={'human_source_limits':{'conversations':'No licensed multi-turn human source was available; current conversations are AI drafts.','parallel_translations':'No human-authored parallel pairs were available; current pairs are AI drafts.','preference':'No human preference judgments were available; current pairs are AI drafts.','tests':'No native-speaker validated test set is available; current tests are AI drafts.'},'human_review_required':True}
(ROOT/'COVERAGE.json').write_text(json.dumps(coverage,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

readme=f'''# Iraqi Arabic Language Corpus\n\nThis is a mixed-source corpus release: human-authored source candidates are kept separate from AI-generated draft data. The human source is a published 1,000-row sample; its dataset-level dialect label is not treated as record-level proof. The AI data were produced with `gpt-6-luna` and have not been reviewed by Iraqi speakers.\n\n## Contents and exact counts\n\n- Human-source sentence candidates: {counts['human_source_sentence_candidates']}\n- Human-source observed token forms: {counts['human_source_observed_token_forms']} (frequency inventory only; not a glossary)\n- AI-generated vocabulary drafts: {counts['ai_generated_vocabulary_drafts']}\n- AI-generated sentences: {counts['ai_generated_sentences']}\n- AI-generated conversations: {counts['ai_generated_conversations']}\n- AI-generated fusha-to-Iraqi pairs: {counts['ai_generated_translation_pairs']}\n- AI-generated preference pairs: {counts['ai_generated_preference_pairs']}\n- AI-generated tests: {counts['ai_generated_tests']}\n- Human-reviewed records: 0\n\nAI data and human-source candidates are separate files. Every AI record carries `origin: ai_generated` and `native_review_status: not_reviewed`. The human source texts carry `origin: human_source` and are also unreviewed. The source-derived human text is not included in SFT splits. The SFT files are built only from AI-generated sentences, conversations, and translation pairs, and are labeled accordingly.\n\nThe data are not ready to be described as native-speaker verified. Counts remain far below the requested targets. Read `DATA_CARD.md`, `AI_GENERATION_REPORT.json`, and `sources/ATTRIBUTION.md` before use.\n'''
(ROOT/'README.md').write_text(readme,encoding='utf-8')
card=f'''# Data card\n\n## Identity and scope\n\n**Name:** Iraqi Arabic Language Corpus\n\nThis release combines one human-authored source sample with clearly separated AI-generated drafts. It is a usable intermediate corpus package, not a fully validated dataset. No Iraqi native-speaker review was performed.\n\n## Human source\n\nThe bundled human-source text derives from [Organic Iraqi Arabic Dialect Dataset (sample)](https://huggingface.co/datasets/ebubekr53/organic-iraqi-arabic-dialect-dataset) by Ebubekir Siddik Kul. The Hugging Face card declares CC BY 4.0 and says the content consists of spontaneous user text. This project does not independently verify the collection method or every record's dialect. The published sample contains malformed, isolated, formal, mixed, and likely non-Iraqi material.\n\nThe derived sentence file contains {counts['human_source_sentence_candidates']} Arabic-script candidates after whitespace normalization and replacement of five phone-like sequences with `[محذوف]`. Twelve rows with no Arabic script were excluded. All retained rows are `candidate_unreviewed`. The original unsanitized CSV is not bundled.\n\nThe observed-form vocabulary inventory contains {counts['human_source_observed_token_forms']} forms and frequencies extracted from the candidates. It contains no generated meanings or regional claims.\n\n## AI-generated drafts\n\nThe AI model used was `gpt-6-luna`. It generated {sum(counts[k] for k in ['ai_generated_vocabulary_drafts','ai_generated_sentences','ai_generated_conversations','ai_generated_translation_pairs','ai_generated_preference_pairs','ai_generated_tests'])} rows across vocabulary, sentences, conversations, translation pairs, preference pairs, and tests. Every row is tagged `origin: ai_generated`, with `native_review_status: not_reviewed` and null dialect confidence. AI-generated vocabulary entries are suggestions, not confirmed lexicographic attestations. The generated test answers and explanations have not been independently verified. Redistribution terms for the AI output were not separately assessed.\n\n## Training files\n\nThe SFT splits contain AI-generated source records only: {counts['sft_train']} train, {counts['sft_validation']} validation, and {counts['sft_test']} test examples. Splits use a deterministic source-ID hash. Human-source candidates are excluded because they have not passed dialect and privacy review. These splits are not a substitute for an independently collected human test set.\n\n## Counts and gaps\n\nThe project has {counts['human_reviewed_records']} human-reviewed records. It does not reach the requested targets of 10,000 annotated lexical entries, 20,000 approved sentences, 2,000 conversations, 10,000 human-verified parallel pairs, 5,000 preference pairs, or 5,000 verified tests.\n\n## Recommended use\n\nUse the human source only as a review queue. Treat the AI data as candidate training material that needs native-speaker editing, especially regional attribution, lexical definitions, translation naturalness, and test answer correctness. Do not report the corpus as human-verified or as an exhaustive representation of Iraqi Arabic.\n'''
(ROOT/'DATA_CARD.md').write_text(card,encoding='utf-8')
attr='''# Source attribution and licensing\n\n## Human-source material\n\nEbubekir Siddik Kul, [Organic Iraqi Arabic Dialect Dataset (sample)](https://huggingface.co/datasets/ebubekr53/organic-iraqi-arabic-dialect-dataset). The Hugging Face card declares CC BY 4.0. Attribute the source and retain its license notice when redistributing. The source card says this repository hosts only a limited sample, not the full dataset.\n\nThe unsanitized upstream CSV is not bundled. The derived JSONL removes obvious phone-like sequences, links, email addresses, and @handles where present. Record-level privacy and dialect identity have not been independently verified.\n\n## AI-generated material\n\nAI-generated rows were produced by Manus's `gpt-6-luna` endpoint. They are marked in every record. This project does not assign an open license to those rows; check applicable service terms before redistribution. They are not human-authored, human-verified, or evidence of regional usage.\n'''
(ROOT/'sources/ATTRIBUTION.md').write_text(attr,encoding='utf-8')

# Update the coverage report without leaving zero-byte placeholders.
# Write a quick QA report.
qa={'jsonl_files':{},'total_jsonl_records':0,'duplicate_checks':checks,'test_answer_indices_valid':True,'conversation_turns_valid':True,'human_records_used_in_sft':False}
for p in ROOT.rglob('*.jsonl'):
 rows=read_jsonl(str(p.relative_to(ROOT)))
 qa['jsonl_files'][str(p.relative_to(ROOT))]={'records':len(rows),'bytes':p.stat().st_size}
 qa['total_jsonl_records']+=len(rows)
# Ensure split source IDs are disjoint.
split_ids=[]
for rel in ['training/sft_train.jsonl','training/validation.jsonl','training/test.jsonl']:
 split_ids.append({r['id'] for r in read_jsonl(rel)})
if split_ids[0]&split_ids[1] or split_ids[0]&split_ids[2] or split_ids[1]&split_ids[2]: raise ValueError('SFT split leakage')
(ROOT/'QA_REPORT.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# ZIP the complete package, excluding cache/temporary files.
with zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
 for p in sorted(ROOT.rglob('*')):
  if p.is_file() and '__pycache__' not in p.parts:
   z.write(p,Path('Iraqi-Arabic-Corpus')/p.relative_to(ROOT))
print(json.dumps({'zip':str(OUT),'counts':counts,'qa_jsonl_records':qa['total_jsonl_records'],'qa_files':len(qa['jsonl_files']),'size_bytes':OUT.stat().st_size},ensure_ascii=False,indent=2))
