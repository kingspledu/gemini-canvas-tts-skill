from pathlib import Path
import html,re,json,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'docs';OUT.mkdir(exist_ok=True)
def inline(s):
 s=html.escape(s)
 s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s)
 s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s)
 def link(m):
  label,url=m.groups();name=url.split('/')[-1]
  anchors={Path(n).name:f'#doc-{i}' for i,(n,_) in enumerate(files)}
  if name in anchors:url=anchors[name]
  elif not url.startswith(('https://','#')):url='https://github.com/kingspledu/gemini-canvas-tts-skill/blob/main/'+url
  return f'<a href="{url}">{label}</a>'
 s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,s)
 return s
def render(s):
 s=re.sub(r'^---\n.*?\n---\n','',s,flags=re.S)
 result=[];code=[];fenced=False;table=False;listing=False
 for line in s.splitlines():
  if not fenced and table and not line.startswith('|'):result.append('</tbody></table></div>');table=False
  if not fenced and listing and not line.startswith('- '):result.append('</ul>');listing=False
  if line.startswith('```'):
   if fenced:result.append('<pre><code>'+html.escape('\n'.join(code))+'</code></pre>');code=[]
   fenced=not fenced;continue
  if fenced:code.append(line);continue
  if line.startswith('|'):
   cells=[c.strip() for c in line.strip().strip('|').split('|')]
   if all(re.fullmatch(r':?-+:?',c) for c in cells):continue
   if not table:
    result.append('<div class="table-wrap"><table><thead><tr>'+''.join('<th>'+inline(c)+'</th>' for c in cells)+'</tr></thead><tbody>');table=True
   else:result.append('<tr>'+''.join('<td>'+inline(c)+'</td>' for c in cells)+'</tr>')
   continue
  if line.startswith('- '):
   if not listing:result.append('<ul>');listing=True
   result.append('<li>'+inline(line[2:])+'</li>');continue
  m=re.match(r'^(#{1,6}) (.*)',line)
  if m:level=min(6,len(m[1])+1);result.append(f'<h{level}>{inline(m[2])}</h{level}>')
  elif line.strip():result.append('<p>'+inline(line)+'</p>')
 if table:result.append('</tbody></table></div>')
 if listing:result.append('</ul>')
 return '\n'.join(result)
files=[('SKILL.md','핵심 제작 원칙'),('references/workflow.md','본문 추출과 연기 설계'),('references/input-and-index.md','입력 스키마와 파일명'),('references/model-and-voices.md','모델·성우·감정 표현'),('references/runtime-and-download.md','실행·저장·실패 진단'),('references/provenance.md','출처와 지원 범위')]
nav=''.join(f'<a href="#doc-{i}">{title}</a>' for i,(_,title) in enumerate(files))
sections=[];manifest={}
for i,(name,title) in enumerate(files):
 data=(ROOT/name).read_bytes();manifest[name]=hashlib.sha256(data).hexdigest()
 text=data.decode('utf8');(OUT/Path(name).name).write_bytes(data)
 sections.append(f'<section id="doc-{i}"><div class="eyebrow">SKILL DOCUMENTATION</div><h2>{title}</h2><a class="source" href="{Path(name).name}" download>원본 Markdown 다운로드</a><div class="document">{render(text)}</div></section>')
page='''<!doctype html><html lang="ko"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Gemini Canvas 드라마 TTS 스킬 상세 가이드. 원문 보존, 고정 성우, 문장별 연기, HTML 제작과 오디오 검증."><title>Gemini Canvas TTS · 제작 가이드</title><style>
:root{color-scheme:dark;--bg:#10151e;--panel:#192232;--text:#ecf1fa;--muted:#b9c5d9;--accent:#89e0ca}*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:30px}body{margin:0;background:var(--bg);color:var(--text);font:17px/1.85 system-ui,sans-serif}a{color:var(--accent);text-underline-offset:4px}header,main,footer{max-width:1280px;margin:auto;padding:32px}header{padding-top:65px}.eyebrow{font-size:14px;letter-spacing:.14em;color:var(--accent);font-weight:700}h1{font-size:clamp(38px,6vw,76px);line-height:1.15;letter-spacing:-.045em;max-width:900px;margin:25px 0}h2{font-size:30px;line-height:1.4}h3{font-size:24px}h4{font-size:20px}.lead{max-width:760px;color:var(--muted);font-size:21px}.actions{display:flex;gap:18px;flex-wrap:wrap;margin:28px 0}.actions a{padding:10px 18px;border:1px solid #4c6579;border-radius:8px;text-decoration:none}.layout{display:grid;grid-template-columns:240px minmax(0,1fr);gap:45px}nav{position:sticky;top:24px;align-self:start}nav a{display:block;padding:10px 0;text-decoration:none;font-size:16px;color:var(--muted)}section{padding:32px 0 48px;border-top:1px solid #344257;scroll-margin-top:25px}.document{overflow-wrap:anywhere}.document p{margin:14px 0}.document h2{font-size:26px}.document h3{margin-top:32px}pre{background:#0a1019;padding:20px;overflow:auto;border:1px solid #334354;border-radius:12px;font-size:14px;line-height:1.7}code{font-family:Consolas,monospace;color:#b6eddf}p code{background:#243044;padding:2px 5px;border-radius:4px}.source{font-size:14px}.note{border-left:3px solid var(--accent);padding:14px 22px;background:var(--panel);margin:30px 0}.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.steps article{background:var(--panel);padding:24px;border-radius:14px}.steps h2{font-size:20px;margin:0}.steps p{color:var(--muted);margin-bottom:0}footer{color:var(--muted);border-top:1px solid #344257}button{background:var(--accent);color:#10251f;border:0;border-radius:8px;padding:12px 18px;font:inherit;cursor:pointer}button:focus-visible,a:focus-visible{outline:3px solid white;outline-offset:5px}@media(max-width:800px){header,main,footer{padding:24px}.layout{display:block}nav{position:static;display:flex;gap:16px;overflow:auto;margin-bottom:25px}nav a{white-space:nowrap}.steps{grid-template-columns:1fr}h1{font-size:42px}}
</style></head><body><header><div class="eyebrow">KINGSPL EDU / AUDIO PRODUCTION</div><h1>글을 목소리로,<br>문장을 연기로.</h1><p class="lead">Gemini Canvas 드라마 TTS 스킬의 상세 제작 가이드. 원문을 보존하면서 화자와 연기를 설계하고, 장별 실행 HTML과 음성 파일 색인을 제작합니다.</p><div class="actions"><a href="#guide">상세 지침 읽기</a><a href="https://github.com/kingspledu/gemini-canvas-tts-skill">GitHub 스킬 저장소</a><a href="https://github.com/kingspledu/gemini-canvas-tts-skill/archive/refs/heads/main.zip">스킬 ZIP 다운로드</a></div><div class="steps"><article><h2>원문과 배역 설계</h2><p>낭독 본문을 추출하고 나레이션·대사·독백을 구분합니다. 배역별 voice와 persona를 고정합니다.</p></article><article><h2>장별 HTML 제작</h2><p>입력 JSON과 실제 템플릿으로 HTML, 대본 JSON, 파일명 색인 JSON·CSV를 생성합니다.</p></article><article><h2>Canvas 실행과 검증</h2><p>자동 검증 후 Canvas에서 음성을 생성하고 저장합니다. 실제 청취 검수는 별도로 수행합니다.</p></article></div><div class="note">이 페이지는 제작 안내서입니다. 여기서 음성을 생성하지 않습니다. API 키를 직접 입력하지 않는 Gemini Canvas 실행 방식을 사용하며, 일반 웹페이지 실행만으로 생성이 보장되지는 않습니다.</div></header><main id="guide" class="layout"><nav aria-label="문서 목차">NAV</nav><div>SECTIONS</div></main><footer>공개 저장소의 지침 원문 6개를 전문 수록했습니다. 마지막 구성 확인: 2026-12-03. <a href="manifest.json">원문 SHA-256 색인</a><br>자동 검증은 실제 Canvas 음성 생성·청취·다운로드 성공을 대신하지 않습니다.</footer></body></html>'''.replace('NAV',nav).replace('SECTIONS',''.join(sections))
page=page.replace('</style>','.table-wrap{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:16px}th,td{text-align:left;vertical-align:top;padding:12px;border:1px solid #344257}th{background:var(--panel)}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}</style>')
(OUT/'index.html').write_text(page,'utf8');(OUT/'.nojekyll').touch();(OUT/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),'utf8')
assert all((OUT/Path(n).name).read_bytes()==(ROOT/n).read_bytes() for n,_ in files)
assert '\ufffd' not in page
print(json.dumps({'status':'PASS','full_source_documents':len(files),'html_bytes':len(page.encode('utf8'))}))
