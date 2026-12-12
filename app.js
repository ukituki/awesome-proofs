'use strict'
const $=s=>document.querySelector(s), els=s=>Array.from(document.querySelectorAll(s))
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const paths={
bookmark:'M6 4Q6 3 7 3H17Q18 3 18 4V21L12 17L6 21Z',
download:'M12 3V15M7 10L12 15L17 10M4 15V20H20V15',
search:'M18 10.5A7.5 7.5 0 1 1 3 10.5A7.5 7.5 0 1 1 18 10.5 M16 16L21 21',
filter:'M3 7H7M11 7H21M3 17H13M17 17H21M11 7A2 2 0 1 1 7 7A2 2 0 1 1 11 7M17 17A2 2 0 1 1 13 17A2 2 0 1 1 17 17',
sort:'M4 6H19M4 12H15M4 18H10',chev:'M6 9L12 15L18 9',cross:'M6 6L18 18M6 18L18 6',
share:'M10 13.5A5 5 0 0 0 17 13.5L20 10.5A5 5 0 0 0 13 3.5L11.5 5M14 10.5A5 5 0 0 0 7 10.5L4 13.5A5 5 0 0 0 11 20.5L12.5 19',
law:'M12 3V21M6 21H18M3 7L21 5M5 7L1.7 14H8.3ZM1.7 14Q5 19 8.3 14M19 5L15.7 12H22.3ZM15.7 12Q19 17 22.3 12',
science:'M13 12A1 1 0 1 1 11 12A1 1 0 1 1 13 12M4.6 4.6C8.5.7 23.3 15.5 19.4 19.4S.7 8.5 4.6 4.6ZM4.6 19.4C.7 15.5 15.5.7 19.4 4.6S8.5 23.3 4.6 19.4Z',
money:'M3 20V4M3 20H21M7 16V13M12 16V10M17 16V8M6 9L11 5L14 6L20 2',
code:'M8 7L3 12L8 17M16 7L21 12L16 17M14 4L10 20',
brain:'M5 5H19V19H5ZM9 9H15V15H9ZM9 2V5M15 2V5M9 19V22M15 19V22M2 9H5M2 15H5M19 9H22M19 15H22',
book:'M12 6Q7 3 2 5V19Q7 17 12 20Q17 17 22 19V5Q17 3 12 6V20',
math:'M18 7V4H6L13 12L6 20H18V17',
repo:'M5 19V5Q5 3 7 3H19V21H7Q5 21 5 19Q5 17 7 17H19M9 7H15M9 10H12',
}
const icon=k=>'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="'+paths[k]+'"/></svg>'
els('[data-icon]').forEach(x=>x.innerHTML=icon(x.dataset.icon))
const palette={
'Law & policy':['law','#7145bb','#f1eafd'],
'Natural sciences':['science','#00786b','#dff7f0'],
'Economics & finance':['money','#b45216','#fff0e1'],
'Computing':['code','#235aca','#e6eeff'],
'AI & statistics':['brain','#a43677','#fce8f4'],
'Mathematics':['math','#4951ba','#ebedff'],
'Society & culture':['book','#ab403c','#ffeaea']}
let sets = []
const definitions={'Formal theory':'Definitions and theorems about a mathematical or conceptual model.','Data audit':'Checks on a particular body of documents or data.','Rule engine':'Rules that compute an outcome from supplied facts.','Verified software':'Reasoning about a program or specification. Coverage varies by component.','Reference library':'Shared definitions, models or results intended for reuse.','Teaching':'Exercises, lectures or guided examples.','Benchmark':'Tasks or statements for evaluating solvers and methods.'}
let all=[],list=[],saved=new Set(),limit=18,localOnly=false,params=new URLSearchParams(location.search)
try{saved=new Set(JSON.parse(localStorage.getItem('awesome-proofs-saved')||'[]'))}catch{localOnly=true}
const dlg=$('#dialog'),query=$('#query'),get=k=>params.get(k)||'',isSaved=()=>get('saved')==='1'
const findRepo=r=>all.find(x=>x.repo===r), collection=()=>sets.find(s=>s[0]===get('collection'))
const url=p=>location.pathname+(p.size?'?'+p:'')
function change(next,mode='push',scroll=false){
 for(const [k,v] of Object.entries(next)){if(v)params.set(k,v);else params.delete(k)}
 history[mode+'State']({},'',url(params));limit=18;render();if(scroll)window.scrollTo(0,0)
}
function home(fields={}){params=new URLSearchParams;change(fields,'push',true)}
const strip=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replaceAll('ł','l').replace(/[’']/g,'')
function selectRows(){
 const words=strip(get('q')).split(/\s+/).filter(Boolean)
 const set=collection()
 const shared=get('selection')?new Set(get('selection').split(',')):null;const rows=all.filter(r=>(!shared||shared.has(r.repo))&&(!set||set[2].includes(r.name))&&(!isSaved()||saved.has(r.repo))&&['group','domain','kind','license'].every(key=>!get(key)||get(key)===(r[key]||'Unclassified'))&&words.every(w=>r.index.includes(w)))
 if(get('sort')==='az'||get('sort')==='za')rows.sort((a,b)=>a.name.localeCompare(b.name)*(get('sort')==='za'?-1:1))
 else if(get('sort')==='domain')rows.sort((a,b)=>a.domain.localeCompare(b.domain)||a.name.localeCompare(b.name))
 else if(set)rows.sort((a,b)=>set[2].indexOf(a.name)-set[2].indexOf(b.name))
 return rows
}
function label(r){let [symbol,tone,tint]=palette[r.group];return '<div class="label" style="--tone:'+tone+';--tint:'+tint+'"><div class="mark">'+icon(symbol)+'</div>'+esc(r.domain)+'</div>'}
function bookmark(r){let is=saved.has(r.repo);return '<button class="save '+(is?'saved':'')+'" aria-label="'+(is?'Unsave ':'Save ')+esc(r.name)+'" aria-pressed="'+is+'" data-save="'+r.repo+'">'+icon('bookmark')+'</button>'}
function card(r){const p=new URLSearchParams(params);p.set('project',r.repo);return '<article class="card"><div class="cardHead">'+label(r)+bookmark(r)+'</div><h3><a data-open="'+r.repo+'" href="'+esc(url(p))+'">'+esc(r.name)+'</a></h3><p>'+esc(r.summary)+'</p><div class="foot"><span class="kind">'+esc(r.kind)+'</span><span class="meta">'+icon('repo')+'<span>'+esc(r.repo.split('/')[0])+'</span></span></div></article>'}
function cards(){
 $('#grid').innerHTML=list.length?list.slice(0,limit).map(card).join(''):'<div class="empty"><h2>'+(isSaved()&&!saved.size?'No saved projects yet':'No matching projects')+'</h2><p>'+(isSaved()&&!saved.size?'Use the bookmark on a project to save it on this device.':'Try a broader search or clear the current filters.')+'</p><button class="border" data-home>Explore all projects</button></div>'
 $('#more').innerHTML=list.length>limit?'<button class="border" id="load">Show more projects</button><span>Showing '+limit+' of '+list.length+'</span>':''
}
const activeKeys=['domain','kind','license']
function render(){
 const page=['collections','about'].includes(get('page'))?get('page'):'explore'
 els('.tabs a').forEach(x=>{x.classList.toggle('on',x.id===page&&!isSaved());if(x.classList.contains('on'))x.setAttribute('aria-current','page');else x.removeAttribute('aria-current')})
 $('#savedNum').textContent=saved.size||'';$('#saved').classList.toggle('on',isSaved())
 $('#directory').hidden=$('#hero').hidden=page!=='explore';$('#page').hidden=page==='explore'
 list=selectRows()
 if(page==='explore'){
 if(query.value!==get('q'))query.value=get('q')
 $('#sort').value=get('sort')
 const groups=['',...Object.keys(palette)]
 $('#groups').innerHTML=groups.map(s=>'<button class="chip '+(get('group')===s?'on':'')+'" aria-pressed="'+(get('group')===s)+'" data-group="'+esc(s)+'">'+(s?esc(s):'All projects')+'</button>').join('')
 $('#number').textContent=list.length+(list.length===1?' project':' projects')
 $('#filterNum').textContent=activeKeys.filter(k=>get(k)).length||''
 $('#active').innerHTML=['selection','saved','collection',...activeKeys,'q'].filter(k=>get(k)).map(k=>'<button class="tag" data-clear="'+k+'">'+esc(k==='selection'?'Shared list':k==='saved'?'Saved on this device':get(k))+' '+icon('cross')+'</button>').join('')+(['selection','saved','collection',...activeKeys,'group','q'].some(k=>get(k))?'<button data-home>Clear all</button>':'')
 cards()
 }else $('#page').innerHTML=page==='about'?about():collectionPage()
 let project=findRepo(get('project'));document.title=(project?project.name:page==='explore'?'Lean in the wild':page==='about'?'About':'Collections')+' · Awesome Proofs'
 if(project)details(project);else if(dlg.open)dlg.close()
}
function collectionPage(){return '<h1>Collections</h1><p>Short reading lists that bring different approaches to the same question together.</p><div class="collectionList">'+sets.map(([title,description,names])=>'<a class="collection" href="?collection='+encodeURIComponent(title)+'">'+label(all.find(r=>r.name===names[0])).replace(/<\/div>[^<]+<\/div>$/,'</div></div>')+'<h3>'+esc(title)+'</h3><p>'+esc(description)+'</p><span class="meta">'+names.length+' projects</span></a>').join('')+'</div>'}
function about(){return '<h1>About Awesome Proofs</h1><p>Lean is a programming language and proof assistant. It can check whether a conclusion follows from explicit definitions and assumptions. This independent directory looks at how people use it across '+new Set(all.map(r=>r.domain)).size+' subjects.</p><h2>How to read an entry</h2><p>Start with the model, then read the scope note. A proof about a tax calculation depends on how the legislation was translated. A proof about software may apply only to its specification. Follow the source link to inspect each project’s own claims and limitations.</p><h2>Selection & sources</h2><p>We selected public repositories with a documented Lean application, library, teaching resource or benchmark, without a publication date cutoff. We used GitHub, project documentation and <a href="https://github.com/lexifina/awesome-formal-law">Awesome Formal Law</a> for discovery. The selection is curated and incomplete. The order highlights examples from different fields and does not rank quality.</p><h2>What was checked</h2><p>Descriptions reflect project documentation and selected source files. We did not rebuild the repositories or audit their proofs. A repository may include open obligations, assumed results or partial models. Counts come from the authors. Legal and financial examples describe research models.</p><h2>Project types</h2>'+Object.entries(definitions).map(([k,v])=>'<p><strong>'+k+'</strong> · '+v+'</p>').join('')+'<h2>Data & reuse</h2><p>Each record has one primary subject and type. Download the <a href="projects.json" download>JSON dataset</a> or export the current selection as CSV. Toolchain values come from linked configuration files. Licence labels reflect file headers, and separate terms can apply to data or code. A missing label means we haven’t classified the file. Check the original terms before reuse.</p><h2>Contribute</h2><p><a href="https://github.com/ukituki/awesome-proofs/issues/new?template=suggest-project.md">Suggest a project</a> or <a href="https://github.com/ukituki/awesome-proofs/blob/main/CONTRIBUTING.md">submit a correction</a>. Each project has a review date in the exported dataset.</p><h2>Privacy</h2><p>Bookmarks stay in this browser. Searches and filters are stored in the URL so you can share a view. Sharing a saved list includes the repository names in the link.</p>'}

function modal(body){
 dlg.innerHTML='<button class="close" aria-label="Close" data-close>'+icon('cross')+'</button>'+body
 if(!dlg.open)dlg.showModal();dlg.scrollTop=0
}
function closeDialog(){
 if(get('project')){if(history.state?.project)history.back();else change({project:''},'replace')}
 else dlg.close()
}
function details(r){
 const root='https://github.com/'+r.repo
 const link=(href,label)=>href?'<a rel="noopener" target="_blank" href="'+esc(href)+'">'+esc(label)+'</a>':'Unclassified'
 modal('<div class="row">'+label(r)+bookmark(r)+'</div><h2 id="modalHeading">'+esc(r.name)+'</h2><p>'+esc(r.summary)+'</p><h3>Scope & evidence</h3><p>'+esc(r.scope)+'</p><div class="detailTags">'+r.tags.map(t=>'<button class="tag" data-search="'+esc(t)+'">'+esc(t)+'</button>').join('')+'</div><dl><dt>Repository</dt><dd>'+link(root,r.repo)+'</dd><dt>Project type</dt><dd>'+esc(r.kind)+'</dd><dt>Toolchain</dt><dd>'+link(r.toolchain_url,r.toolchain?.replace("leanprover/lean4:","Lean "))+'</dd><dt>Reviewed</dt><dd>'+esc(r.reviewed)+'</dd><dt>Licence file</dt><dd>'+link(r.license_url,r.license)+'</dd></dl><div class="detailLinks"><a class="btn" target="_blank" rel="noopener" href="'+esc(r.source)+'">'+icon('repo')+' View source</a><button class="border" id="copyProject">'+icon('share')+' Copy link</button></div>')
}
function filters(){
 const labels=['Subject','Project type','Licence label']
 const options=activeKeys.map((key,i)=>{
 const values=[...new Set(all.filter(r=>key!=='domain'||!get('group')||r.group===get('group')).map(r=>r[key]||'Unclassified'))].sort()
 return '<label>'+labels[i]+'<select name="'+key+'"><option value="">All</option>'+values.map(v=>'<option '+(get(key)===v?'selected':'')+'>'+esc(v)+'</option>').join('')+'</select></label>'
 }).join('')
 modal('<h2 id="modalHeading">Filter projects</h2><form id="form">'+options+'<div class="detailLinks"><button class="solid">Apply filters</button><button type="button" class="border" id="clearFilters">Reset filters</button></div></form>')
 $('#form').onsubmit=e=>{e.preventDefault();change(Object.fromEntries(new FormData(e.target)))}
 $('#clearFilters').onclick=()=>els('#form select').forEach(x=>x.value='')
}
function exporter(){
 modal('<h2 id="modalHeading">Export data</h2><p>Download project descriptions, subjects, tags, scope notes and source links. The dataset includes toolchain and licence links where available.</p><label>Selection<select id="which">'+(list.length&&list.length!==all.length?'<option value="filtered">Current results ('+list.length+')</option>':'')+'<option value="all">All projects ('+all.length+')</option></select></label><div class="detailLinks"><button class="solid" data-format="csv">'+icon('download')+' CSV</button><button class="border" data-format="json">'+icon('download')+' JSON</button></div>')
}
function download(format){
 const rows=($('#which').value==='all'?all:list).map(({index,...r})=>r),keys=Object.keys(rows[0])
 const encode=x=>'"'+(Array.isArray(x)?x.join(' | '):String(x??'')).replaceAll('"','""')+'"'
 const payload=format==='json'?JSON.stringify(rows,null,2):'\uFEFF'+[keys.join(','),...rows.map(r=>keys.map(k=>encode(r[k])).join(','))].join('\r\n')
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([payload],{type:format==='csv'?'text/csv;charset=utf-8':'application/json'}));a.download='awesome-proofs-'+rows.length+'.'+format;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),10000);dlg.close()
}
let timer
function notice(msg){let t=$('#toast');t.hidden=false;t.textContent=msg;clearTimeout(timer);timer=setTimeout(()=>t.hidden=true,2300)}
async function copy(button,p){
 const text=new URL(url(p),location.origin).href
 try{await navigator.clipboard.writeText(text);if(!dlg.open)notice('Link copied');else{button.textContent='Link copied';setTimeout(()=>button.innerHTML=icon('share')+' Copy link',1800)}}catch{
 const box=document.createElement('input');box.value=text;box.readOnly=true;box.setAttribute('aria-label','Select and copy link');box.style.cssText='width:100%;margin:12px 0;padding:9px';button.insertAdjacentElement('afterend',box);box.select()
 }
}
document.addEventListener('click',e=>{
 let b=e.target.closest('button,a');if(!b)return
 const d=b.dataset
 if(d.open){if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();params.set('project',d.open);history.pushState({project:true},'',url(params));details(findRepo(d.open));document.title=findRepo(d.open).name+' · Awesome Proofs'}
 if(d.save){
 const id=d.save,adding=!saved.has(id)
 if(adding)saved.add(id);else saved.delete(id)
 try{localStorage.setItem('awesome-proofs-saved',JSON.stringify([...saved]))}catch{localOnly=true}
 $('#savedNum').textContent=saved.size||''
 els('[data-save]').filter(a=>a.dataset.save===id).forEach(a=>{a.classList.toggle('saved',adding);a.setAttribute('aria-pressed',adding);a.setAttribute('aria-label',(adding?'Unsave ':'Save ')+findRepo(id).name)})
 if(isSaved()){list=selectRows();cards();$('#number').textContent=list.length+(list.length===1?' project':' projects')}
 if(!dlg.open)notice((adding?'Project saved':'Bookmark removed')+(localOnly?' for this session':''))
 }
 if(d.group!==undefined)change({group:d.group,domain:''})
 if(d.home!==undefined)home()
 if(d.close!==undefined)closeDialog()
 if(d.clear)change({[d.clear]:''})
 if(d.format)download(d.format)
 if(d.search)home({q:d.search})
 if(b.id==='filters')filters()
 if(b.id==='export')exporter()
 if(b.id==='saved')home(isSaved()?{}:{saved:'1'})
 if(b.id==='load'){const n=limit;limit+=18;cards();$('#grid article:nth-child('+(n+1)+') a')?.focus({preventScroll:true})}
 if(b.id==='copyProject')copy(b,new URLSearchParams({project:get('project')}))
 if(b.id==='share'){let p=new URLSearchParams(params);if(isSaved()){p.delete('saved');p.set('selection',list.map(r=>r.repo).join(',')||'-')}copy(b,p)}
})
query.oninput=()=>change({q:query.value},'replace')
$('#sort').onchange=e=>change({sort:e.target.value})
dlg.oncancel=e=>{e.preventDefault();closeDialog()}
dlg.onclick=e=>{if(e.target===dlg){let r=dlg.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)closeDialog()}}
window.onpopstate=()=>{params=new URLSearchParams(location.search);render()}
document.addEventListener('keydown',e=>{if(e.key==='/'&&!dlg.open&&e.target!==query&&!e.metaKey&&!e.ctrlKey){e.preventDefault();query.focus()}})
async function readData(path) {
  const response = await fetch(path)
  if (!response.ok) throw new Error(path + ' failed with ' + response.status)
  return response.json()
}
Promise.all([readData('projects.json'), readData('collections.json')]).then(([data, collections])=>{
 sets = collections.map(({title, description, projects}) => [title, description, projects])

 all=data.map(r=>({...r,index:strip([r.name,r.domain,r.repo,r.group,r.kind,r.summary,r.scope,r.license,r.toolchain,...r.tags].join(' '))}));saved=new Set([...saved].filter(findRepo));render()
}).catch(err=>{$('#grid').innerHTML='<p>Unable to load the directory. <a class="link" href="./">Reload</a></p>';console.error(err)})

