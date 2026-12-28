'use strict';
const INTRO_REV = 'f2418b7ed2199d248e296cf40959dd992dc4b104';
(() => {
  const panel = $('intro-panel');
  const choices = 'אבגדה';
  const parts = ['קריאת קוד','רב־ברירה','כתיבת קוד','סיכום והגשה'];
  const max = [30,20,50];
  const root = 'https://github.com/'+REPO+'/blob/main/26_intro_python_exams/';
  const fmt = s => esc(s).replace(/\x60([^\x60]+)\x60/g,'<code dir="ltr">$1</code>');
  const pre = s => `<pre dir="ltr">${esc(s)}</pre>`;
  const button = (id,label,cls='') => `<button type="button" id="${id}" class="${cls}">${label}</button>`;
  const ext = (file,label) => `<a href="${root+file}" target="_blank" rel="noopener">${label}</a>`;
  const round = n=>Math.round(n*100)/100;
  const mark = (points,total) => `<b class="mark" dir="ltr">${round(points)} / ${total}</b>`;
  const titles = ['בדיקת תקינות','עדכון המילון','עיבוד סדרת פעולות','','התוכנית הראשית'];
  const points = [10,15,10,10,5];
  const key = e => 'pec-intro-v1-'+e.id;
  let form=null, step=0, version=0, busy=false, draft, python=null, submitted=false;
  const skeleton = e => e.fn.map(s => 'def '+s+':\n    pass').join('\n\n')+'\n\n'+e.main_data+'\n\n# Write the main program here\n';
  function remember(){
    const saved = safeStore(key(form),draft);
    text('intro-save',saved?'הטיוטה נשמרת במכשיר הזה לכל נוסח בנפרד.':'לא ניתן לשמור טיוטה במכשיר הזה.');
  }
  function table(head,rows){
    const tr=(cells,tag)=>'<tr>'+cells.map(v=>`<${tag}>${esc(v)}</${tag}>`).join('')+'</tr>';
    return `<div class="table-wrap"><table dir="ltr"><thead>${tr(head,'th')}</thead><tbody>${rows.map(r=>tr(r,'td')).join('')}</tbody></table></div>`;
  }
  function aid(i){
    const [title,h1,h2,h3,m1,m2,alt]=form.guide[i];
    return `<details class="aid" id="aid-${i}"><summary>רמזים מדורגים ודרכי פתרון</summary>
      <p><strong>${esc(title)}</strong></p>
      ${[h1,h2,h3].map((h,k)=>`<details><summary>רמז ${k+1} · ${['הבנת השאלה','דרך פעולה','צעד לפתרון'][k]}</summary><p>${fmt(h)}</p></details>`).join('')}
      <details><summary>טעויות נפוצות</summary><ul><li>${fmt(m1)}</li><li>${fmt(m2)}</li></ul></details>
      <details><summary>דרך פתרון חלופית</summary><p>${fmt(alt)}</p></details></details>`;
  }
  function track(t,i){
    return `<details class="trace"><summary>טבלת מעקב לתרגול</summary>
    <p class="muted">מלאו את הערכים אחרי כל סבב ולפני שינוי האינדקס בלולאת <bdi>while</bdi>. כתבו מחרוזות במירכאות. הטבלה אינה חלק מהציון.</p>
    <div class="table-wrap"><table dir="ltr"><thead><tr><th>#</th>${t.head.map(v=>`<th>${esc(v)}</th>`).join('')}</tr></thead>
    <tbody>${t.rows.map((r,n)=>`<tr><td>${n+1}</td>${r.map((_,k)=>`<td><input id="cell-i-${i}-${n}-${k}" data-draft maxlength="240" aria-label="${esc(t.head[k])} סבב ${n+1}" spellcheck="false"></td>`).join('')}</tr>`).join('')}</tbody></table></div>
    <div class="buttons">${button('trace-i-'+i,'בדיקת הטבלה','micro')}<span role="status" id="trace-info-${i}"></span></div></details>`;
  }
  function radios(id,prompt,options,code=false){
    return `<fieldset><legend>${fmt(prompt)}</legend><div class="options ${code && id==='mc-3'?'wide':''}">${options.map((opt,n)=>`<label class="choice"><input type="radio" name="${id}" value="${n}" id="${id}-${n}" data-draft><b>${choices[n]}</b>${code?`<span class="mono" dir="ltr">${esc(opt)}</span>`:`<span>${fmt(opt)}</span>`}</label>`).join('')}</div></fieldset>`;
  }
  function task(i){
    const t=i<3?form.traces[i]:form.mc[i-3];
    const content=i<3?`${pre(t.src)}
      ${track(t,i)}
      <div class="field"><label for="out-${i}">א. מה הפלט המדויק? · 7 נקודות</label>
      <textarea dir="ltr" data-draft id="out-${i}" spellcheck="false" rows="2" maxlength="3000" placeholder="Write the output here"></textarea></div>
      <div class="field"><label for="why-${i}">ב. מה מטרת הקוד? נסחו במילים שלכם לפני הבחירה (רשות)</label>
      <textarea data-draft dir="rtl" rows="2" id="why-${i}" maxlength="1200" placeholder="ההסבר שלכם יישמר להשוואה עם הפתרון"></textarea></div>
      <p class="muted">הניקוד על ההסבר נקבע לפי שתי שאלות ההבנה הבאות, 4 נקודות לכל תשובה.</p>
      ${t.questions.map((q,k)=>radios('why-'+i+'-'+k,q.prompt,q.options)).join('')}`
      :`<p>${fmt(t.title)}</p>${t.src?pre(t.src):''}${radios('mc-'+i,'בחרו תשובה אחת',t.options,true)}`;
    return `<article id="task-${i}" class="block"><div class="row">
      <h3>שאלה ${i+1}${i<3?' · '+esc(t.title):''} <span class="badge">${i<3?15:10} נקודות</span></h3>
      <label class="counted"><input type="checkbox" id="count-${i}">לכלול בציון</label></div>
      ${content}${aid(i)}
      <div class="buttons">${button('test-'+i,'בדיקת שאלה '+(i+1))}</div>
      <div id="feedback-${i}" class="answer" aria-live="polite" hidden></div></article>`;
  }
  function regular(n){
    const start=3*n;
    return `<div class="instructions"><strong>חלק ${choices[n]} · ${max[n]} נקודות</strong>
      <p>בחרו שתי שאלות לציון. שתי השאלות הראשונות שתענו עליהן יסומנו אוטומטית. אפשר לשנות את הבחירה וגם לתרגל את השלישית.</p>
      <div class="row"><div class="pick-list">${[0,1,2].map(k=>`<button type="button" data-jump="${start+k}">שאלה ${start+k+1}</button>`).join('')}</div><small id="picked-${n}" role="status"></small></div></div>
      ${[0,1,2].map(k=>task(start+k)).join('')}`;
  }
  function extra(){
    const p=form.practice;
    return `<details><summary>תרגול נוסף · ${esc(p.title)}</summary><p>${fmt(p.prompt)}</p>
      ${pre(p.code)}<details><summary>השוואה לטבלת המעקב ולפלט</summary>${table(['#','Valid','Applied','State'],p.rows)}
      <p>${fmt(p.why)}</p>${pre(p.answer)}<p>בדיקות לשימוש בקוד שלכם</p>${pre(p.checks)}</details></details>`;
  }
  function programming(){
    const e=form;
    const bodies=[
      `<p>${fmt(e.validation)}</p><p>${fmt(e.validation2)}</p>${pre(e.acode)}`,
      `<p>${fmt(e.update)}</p>${e.opnames.map((op,i)=>`<p><code dir="ltr">${esc(op)}</code> · ${fmt(e.rules[i])}</p>`).join('')}<p>שלוש פעולות ברצף על אותו מילון</p>${pre(e.bcode)}`,
      `<p>${fmt(e.proc)}</p>${pre(e.ccode)}<p>${fmt(e.cnote)}</p>`,
      `<p>${fmt(e.query)}</p><p>${fmt(e.query2)}</p>${pre(e.dcode)}`,
      `<p>${fmt(e.main)}</p>${pre(e.main_data)}`];
    return `<div class="instructions"><h3>שאלה 7 · ${esc(e.title)} · 50 נקודות</h3>
    <p>${fmt(e.general)}</p></div><p>${fmt(e.intro)}</p>${pre(e.schema)}<p>${fmt(e.fmt)}</p>
    ${pre(e.examples.map(x=>JSON.stringify(x)).join('\n'))}
    <div class="buttons">${button('to-editor','מעבר לעורך הקוד','micro')}</div>
    ${bodies.map((b,k)=>`<details class="req" id="req-${k}" ${k===0?'open':''}><summary>סעיף ${choices[k]} · ${titles[k]||esc(e.dtitle)} · ${points[k]} נקודות</summary>${k<4?pre('def '+e.fn[k]+':'):''}${b}${aid(k+6)}</details>`).join('')}
    <div class="block" id="editor-wrap"><h3>הגשת קוד לכל חמשת הסעיפים</h3>
    <p>כתבו את ארבע הפונקציות והשלימו מתחתיהן את התוכנית הראשית. אפשר גם לטעון קובץ פייתון.</p>
    <div class="field"><label for="intro-upload">קובץ Python עד 100KB</label><input type="file" id="intro-upload" accept=".py,text/x-python,text/plain"></div>
    <div class="field"><label for="intro-code">עורך Python</label><textarea id="intro-code" data-draft maxlength="100000" dir="ltr" class="code" autocomplete="off" autocapitalize="off" spellcheck="false" wrap="off"></textarea></div>
    <div class="buttons">${button('intro-run','בדיקת שאלה 7','primary')}${button('intro-stop','עצירת הרצה')}${button('intro-reset','שחזור שלד')}${button('intro-download','הורדת הקוד')}</div>
    <p class="muted" role="status" id="intro-run-status">ההרצה בדפדפן דורשת חיבור לאינטרנט. כל סעיף מקבל ניקוד נפרד.</p>
    <div id="intro-results" aria-live="polite" hidden></div>
    ${extra()}</div>`;
  }


  const pick = id=>panel.querySelector('input[name="'+id+'"]:checked')?.value;
  const selected = n=>[0,1,2].map(k=>3*n+k).filter(i=>$('count-'+i).checked);
  const attempted = i=>i<3 ? !!($('out-'+i).value.trim()||pick('why-'+i+'-0')||pick('why-'+i+'-1')||$('why-'+i).value.trim()) : pick('mc-'+i)!==undefined;
  function refresh(){
    for(let n=0;n<2;n++){
      const list=selected(n);
      text('picked-'+n, list.length?'לציון · '+list.map(i=>i+1).join(' ו־'):'טרם נבחרו שאלות');
      for(let i=n*3;i<n*3+3;i++){
        const b=panel.querySelector('[data-jump="'+i+'"]');
        b.setAttribute('aria-pressed',String(list.includes(i)));
        b.textContent='שאלה '+(i+1)+(list.includes(i)?' ✓':'');
      }
    }
  }
  function changed(el){
    const id=el.id;
    if(id.startsWith('cell-i-')){
      el.removeAttribute('aria-invalid');
      text('trace-info-'+id.split('-')[2],'');
    }else if(id==='intro-code'){
      version++; python=null;
      show('intro-results',false);text('intro-run-status','הקוד עודכן. הריצו אותו שוב לקבלת משוב.');
    }else{
      const article=el.closest('article');
      if(!article)return;
      const i=Number(article.id.slice(5)), part=Math.floor(i/3);
      const box=$('count-'+i);
      if(el===box){
        if(selected(part).length>2){
          box.checked=false;
          text('picked-'+part,'בטלו בחירה אחת לפני סימון שאלה אחרת.');
          box.closest('article').querySelector('.counted').title='אפשר לסמן שתי שאלות בלבד';
          const label=box.closest('label');
          const tip=document.createElement('small');
          tip.className='error';tip.textContent='בטלו בחירה קודמת תחילה';
          label.append(tip);setTimeout(()=>tip.remove(),3500);
          return;
        }
      }else{
        show('feedback-'+i,false);
        if(attempted(i)&&selected(part).length<2&&draft[box.id]===undefined)box.checked=true;
      }
      if(el===box||box.checked)draft[box.id]=box.checked;
      refresh();
    }
    if(!id.startsWith('cell-i-'))submitted=false;
    draft[el.name||id]=el.type==='checkbox'?el.checked:el.value;
    remember();
  }
  function evaluate(i){
    const t=i<3?form.traces[i]:form.mc[i-3];
    let score=0,feedback='',solution='';
    if(i<3){
      const result=outputScore($('out-'+i).value,t.expected);
      const matches=t.questions.map((q,k)=>Number(pick('why-'+i+'-'+k))===q.correct);
      const codePoints=round(7*result.score/100), whyPoints=matches.filter(Boolean).length*4;
      score=round(codePoints+whyPoints);
      feedback=`פלט ${mark(codePoints,7)} · הבנה ${mark(whyPoints,8)}<p>שורות נכונות לפי הסדר · ${result.matched} מתוך ${result.total}. ${matches.map((ok,n)=>'הבנה '+(n+1)+(ok?' ✓':' ✗')).join(' · ')}</p>`;
      solution=`${pre(t.expected)}<p>${fmt(t.why)}</p><p>${fmt(t.focus)}</p>
        <ol>${t.questions.map(q=>`<li>${fmt(q.options[q.correct])}</li>`).join('')}</ol>
        <h4>טבלת המעקב</h4>${table(t.head,t.rows)}`;
    }else{
      const ok=Number(pick('mc-'+i))===t.correct;
      score=ok?10:0;feedback=ok?'תשובה נכונה':'כדאי לבדוק שוב את הבחירה.';
      solution=`<p>התשובה הנכונה היא ${choices[t.correct]}</p>${pre(t.options[t.correct])}<p>${fmt(t.why)}</p>`;
    }
    const total=i<3?15:10;
    return {score,html:`<div class="row"><strong class="${score===total?'ok':''}">שאלה ${i+1}</strong>${mark(score,total)}</div><p>${feedback}</p>
      <details><summary>פתרון מלא והסבר</summary>${solution}</details>`};
  }
  function check(i,submitted=false){
    const el=$('feedback-'+i);
    show(el.id);
    if(!submitted&&!attempted(i)){el.textContent='ענו על השאלה לפני הבדיקה.';return}
    const r=evaluate(i);
    el.innerHTML=r.html;
    return r.score;
  }
  function checkTrace(i){
    let total=0,correct=0;
    form.traces[i].rows.forEach((r,n)=>r.forEach((v,k)=>{
      const el=$('cell-i-'+i+'-'+n+'-'+k);
      const input=el.value.trim().replaceAll('"',"'");
      const ok=input===v || (v.startsWith("'")&&v.length>2&&el.value===v.slice(1,-1));
      total++;correct+=Number(ok);el.setAttribute('aria-invalid',String(!ok));
    }));
    text('trace-info-'+i,correct+' מתוך '+total+' תאים נכונים');
  }
  function codeSolution(){
    const e=form;
    return `<details><summary>פתרון מלא · שאלה 7</summary><p>${fmt(e.hint)}</p>
      ${e.solutions.map((s,j)=>`<h4>סעיף ${choices[j]} · ${titles[j]||esc(e.dtitle)}</h4>${pre((j===4?e.main_data+'\n':'')+s)}`).join('')}
      <h4>פלט אפשרי</h4>${pre(e.out)}<p>גם סדר אחר של השמות ברשימה תקין.</p>
      <div class="local-links">${ext('solution-'+e.id+'.md','הסברים ובדיקות נוספות') }${ext('solution-'+e.id+'.pdf','פתרון ומחוון להדפסה')}</div></details>`;
  }
  function renderPython(r){
    const d=$('intro-results');
    d.innerHTML=`<div class="answer"><h3>שאלה 7 · ${mark(r.score,50)}</h3>
      <p>הבדיקות נעשות לכל סעיף בנפרד. בסעיפים שתלויים בפונקציות קודמות משתמשים במימוש התקין שלהן. הציון בכל סעיף יחסי למספר הבדיקות שעברו.</p>
      ${r.warnings.map(w=>`<p class="warning">${esc(w)}</p>`).join('')}
      ${r.results.map((q,j)=>`<details><summary>סעיף ${choices[j]} · ${esc(titles[j]||form.dtitle)} · ${mark(q.score,q.max)} · ${q.passed} מתוך ${q.total} בדיקות</summary>
        ${q.notes.map(x=>`<p class="error">${esc(x)}</p>`).join('')}
        ${j===4?'<h4>הפלט עם פונקציות הייחוס</h4>'+pre(q.output||'לא התקבל פלט'):''}
        ${q.tests.map(t=>`<div class="item"><strong class="${t.passed?'ok':'error'}">${t.passed?'עבר':'נכשל'}</strong>
          ${j===4?'<p>'+esc(t.test)+'</p>':pre(t.test)}${t.message?'<p>'+esc(t.message)+'</p>':''}</div>`).join('')}</details>`).join('')}
        ${codeSolution()}</div>`;
    show(d.id);
  }
  async function checkCode(){
    if(worker||busy){text('intro-run-status','כבר מתבצעת הרצה. המתינו לסיומה.');return false}
    const student=$('intro-code').value;
    const ticket=version,e=form;
    if(!student.trim()||student.length>100000||student===skeleton(e)){
      text('intro-run-status','השלימו לפחות חלק מהקוד לפני ההרצה.');return false;
    }
    const {id,fn,opnames,solutions,pos,edata,cdata,ddata,trial,limit}=e;
    busy=true;show('intro-stop');$('intro-run').disabled=true;
    try{
      const r=await runPython({kind:'intro',student,spec:{id,fn,opnames,solutions,pos,edata,cdata,ddata,trial,limit}});
      if(ticket!==version||form!==e)return false;
      if(r.error)throw Error(r.error);
      if(!Array.isArray(r.results)||r.results.length!==5||!Number.isFinite(r.score)||r.score<0||r.score>50)throw Error('תוצאת בדיקה לא תקינה');
      renderPython(r);python=r;
      text('intro-run-status','הבדיקה הסתיימה. פתחו סעיף כדי לראות את הבדיקות שלו.');
      if(mode==='intro'&&step===2)$('intro-results').scrollIntoView({block:'start'});
      if(step===3)summary();
      return true;
    }catch(err){
      if(ticket===version&&e===form)text('intro-run-status','לא חושב ציון לקוד. '+err.message);
      return false;
    }finally{busy=false;show('intro-stop',false);$('intro-run').disabled=false}
  }
  function summary(){
    const lists=[selected(0),selected(1)];
    const rows=lists.map((list,n)=>`<div class="score-row"><div><strong>חלק ${choices[n]} · ${parts[n]}</strong>
      <p>${list.length?'שאלות שנבחרו לציון · '+list.map(i=>i+1).join(', '):'בחרו שתי שאלות לציון'}</p>
      <small>${list.filter(attempted).length} מתוך 2 עם תשובה</small></div><button data-step="${n}">עריכה</button></div>`).join('');
    $('stage-3').innerHTML=`<h3>סיכום לפני הגשה · נוסח ${form.letter}</h3>${rows}
      <div class="score-row"><strong>שאלה 7 · כתיבת קוד</strong><span>${python?mark(python.score,50):'נדרשת בדיקה'}</span><button data-step="2">לעורך הקוד</button></div>
      <p>הגשה שומרת את הציון בדוח המורה במכשיר הזה. סעיפים ריקים בשאלה שנבחרה יקבלו אפס נקודות.</p>
      <div class="buttons">${button('intro-submit','הגשה וקבלת ציון','primary')}</div>
      <div id="intro-final" aria-live="polite"></div>`;
    $('intro-submit').onclick=()=>submit();
    if(submitted)submit(true);
  }
  function submit(review=false){
    const el=$('intro-final');
    const groups=[selected(0),selected(1)];
    for(const [n,list] of groups.entries()){
      if(list.length!==2||!list.every(attempted)){
        el.innerHTML=`<p class="warning">בחרו שתי שאלות עם תשובה בחלק ${choices[n]} לפני ההגשה.</p>`;return;
      }
    }
    if(!python||busy){el.innerHTML='<p class="warning">עברו לעורך הקוד ובדקו את שאלה 7 לפני ההגשה.</p>';return}
    const scores=groups.map(list=>round(list.reduce((a,i)=>a+check(i,true),0)));
    scores.push(python.score);
    const total=round(scores.reduce((x,y)=>x+y));
    const detail=scores.map((s,i)=>choices[i]+' '+s+'/'+max[i]).join(' · ')+' · שאלות '+groups.flat().map(i=>i+1).join(', ');
    if(review!==true&&!submitted)record('intro','מבוא '+form.letter+' · '+form.title,total,detail);
    submitted=true;
    $('intro-submit').disabled=true;
    el.innerHTML=`<div class="answer"><h3>נוסח ${form.letter} · ציון לתרגול</h3>${scoreHeader(total)}
      ${scores.map((s,n)=>`<div class="score-row"><strong>${parts[n]}</strong>${mark(s,max[n])}<button data-step="${n}">למשוב</button></div>`).join('')}
      <h3>פתרונות לשאלות שבחרתם</h3>${groups.flat().map(i=>evaluate(i).html).join('')}${codeSolution()}
      <div class="local-links">${ext('solution-'+form.id+'.md','כל הפתרונות, כולל השאלות האחרות')}${ext('solution-'+form.id+'.pdf','מחוון להדפסה')}</div></div>`;
    if(review!==true)el.scrollIntoView({block:'start'});
  }


  function go(n,scroll=true){
    step=n;
    if(n===3)summary();
    for(let i=0;i<4;i++){
      show('stage-'+i,i===n);
      const b=$('intro-step-'+i);
      if(i===n)b.setAttribute('aria-current','step');else b.removeAttribute('aria-current');
    }
    show('intro-back',n>0);show('intro-next',n<3);
    if(n<3)text('intro-next','המשך · '+parts[n+1]);
    if(scroll)panel.scrollIntoView({block:'start'});
  }
  function openForm(e){
    if(!e)return;
    if(busy&&e!==form)requestReject?.();
    switchMode('intro');
    $('intro-form').value=e.id;
    history.replaceState(null,'','#intro-'+e.id);
    if(form===e)return;
    version++;form=e;python=null;submitted=false;
    draft=safeRead(key(e),{});
    if(!draft||typeof draft!=='object'||Array.isArray(draft))draft={};
    panel.innerHTML=`<div class="form-name">מבוא לתכנות בפייתון <b>· 100 נקודות</b></div>
      <h2>נוסח ${e.letter} · ${esc(e.title)}</h2>
      <div class="local-links">${ext('exam-'+e.id+'.pdf','מבחן להדפסה')}${ext('guide-'+e.id+'.md','מדריך התרגול')}${ext('guide-'+e.id+'.pdf','רמזים להדפסה')}</div>
      <nav class="stepbar" aria-label="חלקי המבחן">${parts.map((s,i)=>`<button id="intro-step-${i}" data-step="${i}">${s}<span>${['2 מתוך 3 · 30 נקודות','2 מתוך 3 · 20 נקודות','חובה · 50 נקודות','בדיקה וציון'][i]}</span></button>`).join('')}</nav>
      <div id="stage-0">${regular(0)}</div><div id="stage-1" hidden>${regular(1)}</div>
      <div id="stage-2" hidden>${programming()}</div><div id="stage-3" hidden></div>
      <div class="buttons sticky-actions">${button('intro-back','חזרה')}${button('intro-next','המשך','primary')}</div>`;
    for(const el of panel.querySelectorAll('[data-draft]')){
      if(el.type==='radio')el.checked=el.value===draft[el.name];
      else el.value=draft[el.id]??(el.id==='intro-code'?skeleton(e):'');
    }
    for(let i=0;i<6;i++){
      $('count-'+i).checked=draft['count-'+i]===true;
      $('test-'+i).onclick=()=>check(i);
      if(i<3)$('trace-i-'+i).onclick=()=>checkTrace(i);
    }
    show('intro-stop',false);
    $('intro-stop').onclick=()=>{if(busy)requestReject?.()};
    $('intro-run').onclick=checkCode;
    $('intro-back').onclick=()=>go(step-1);
    $('intro-next').onclick=()=>go(step+1);
    $('to-editor').onclick=()=>$('editor-wrap').scrollIntoView();
    $('intro-download').onclick=()=>download($('intro-code').value,'intro-'+e.id+'.py','text/x-python');
    $('intro-reset').onclick=()=>{
      if(confirm('להחליף את הקוד בנוסח הזה בשלד ההתחלתי?')){
        $('intro-code').value=skeleton(e);changed($('intro-code'));
      }
    };
    $('intro-code').onkeydown=$('exam-answer').onkeydown;
    $('intro-upload').onchange=async ev=>{
      const f=ev.target.files[0],v=version;ev.target.value='';
      if(!f)return;
      if(f.size>100000||!f.name.toLowerCase().endsWith('.py')){text('intro-run-status','בחרו קובץ Python עד 100KB.');return}
      try{
        const src=await f.text();
        if(e!==form||v!==version)return;
        if($('intro-code').value!==skeleton(e)&&!confirm('להחליף את הקוד הנוכחי בתוכן הקובץ?'))return;
        $('intro-code').value=src;changed($('intro-code'));
      }catch(err){text('intro-run-status',err.message)}
    };
    go(0,false);refresh();remember();
  }
  panel.addEventListener('input',ev=>{
    if(ev.target.matches('[data-draft],input[type="checkbox"]'))changed(ev.target);
  });
  panel.addEventListener('click',ev=>{
    const b=ev.target.closest('button');
    if(!b)return;
    if(b.dataset.step!==undefined)go(Number(b.dataset.step));
    if(b.dataset.jump!==undefined)$('task-'+b.dataset.jump).scrollIntoView({block:'start'});
  });
  setOptions($('intro-form'),INTRO_EXAMS.map(e=>[e.id,'נוסח '+e.letter+' · '+e.title]));
  const fromPicker=()=>openForm(INTRO_EXAMS.find(e=>e.id===$('intro-form').value));
  $('tab-intro').onclick=fromPicker;
  $('intro-form').onchange=fromPicker;
  $('intro-next-form').onclick=()=>{stepSelect($('intro-form'));fromPicker()};
  $('intro-share').onclick=async()=>{
    try{await navigator.clipboard.writeText(location.href);text('intro-save','הקישור לנוסח '+form.letter+' הועתק.')}
    catch{prompt('קישור לנוסח הנוכחי',location.href)}
  };
  function navigate(){
    const target=INTRO_EXAMS.find(e=>location.hash==='#intro-'+e.id);
    if(target)openForm(target);
  }
  addEventListener('hashchange',navigate);navigate();
})();

