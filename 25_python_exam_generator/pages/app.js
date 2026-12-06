"use strict";
const REPO = "https://github.com/dvicabi/python-lessons";
const $ = id => document.getElementById(id);
const el = (tag,text,cls) => {const node=document.createElement(tag);if(text!==undefined)node.textContent=text;if(cls)node.className=cls;return node};
const state={track:"school_read",catalog:null,exams:[],learned:new Set(),targets:new Set()};
const fixedTopics=["recursion","strings","matrices","dicts"];
const labels={school_read:"תיכון · קריאת קוד",school_write:"תיכון · כתיבת קוד",university_read:"אקדמיה · קריאת קוד",university_write:"אקדמיה · כתיבת קוד"};
const kind=()=>state.track.endsWith("_read")?"trace":"write";
const academic=()=>$("profile").value==="sample_exam";
const profiles=()=>state.catalog.curriculum.profiles;
const profile=()=>profiles().find(p=>p.id===(academic()?"university_core":$("profile").value));
const topicById=id=>state.catalog.curriculum.topics.find(t=>t.id===id);
function closure(ids) {
  const out=new Set(ids);
  for(const id of out) for(const p of topicById(id).prerequisites)out.add(p);
  return out;
}
function familyFits(f,lo=Number($("difficulty-min").value),hi=Number($("difficulty-max").value)) {
  return f.kinds.includes(kind())&&f.difficulty>=lo&&f.difficulty<=hi&&[...closure([f.topic,...f.concepts])].every(t=>state.learned.has(t));
}
function localCount(topic) {
  return state.catalog.families.filter(f=>f.topic===topic&&familyFits(f)).length;
}
function makeCheck(t,checked,disabled,onChange,count) {
  const label=el("label",undefined,"topic");const input=el("input");
  input.type="checkbox";input.checked=checked;input.disabled=disabled;input.value=t.id;
  input.addEventListener("change",()=>onChange(input.checked));
  label.append(input,el("span",t.label));
  if(count!==undefined) label.append(el("small",String(count)+" משפ׳"));
  return label;
}
function renderTopics() {
  if(!state.catalog)return;
  const fixed=academic();
  $("academic-box").hidden=!fixed;
  $("topics-panel").hidden=fixed;
  $("count").disabled=fixed;
  $("difficulty-min").disabled=fixed;$("difficulty-max").disabled=fixed;$("points").disabled=fixed;
  $("topics").replaceChildren();
  $("learned").replaceChildren();
  for(const t of state.catalog.curriculum.topics) {
    // Targets display all learned topics, not just those with local coverage;
    // choosing an uncovered local topic yields a clear validation warning.
    if(state.learned.has(t.id)){
      $("topics").append(makeCheck(t,state.targets.has(t.id),false,checked=>{
        if(checked)state.targets.add(t.id);else state.targets.delete(t.id);refresh();
      },localCount(t.id)));
    }
    $("learned").append(makeCheck(t,state.learned.has(t.id),fixed,checked=>{
      if(checked)state.learned=closure([...state.learned,t.id]);
      else {
        state.learned.delete(t.id);
        for(const id of [...state.learned])if(closure([id]).has(t.id))state.learned.delete(id);
      }
      state.targets=new Set([...state.targets].filter(id=>state.learned.has(id)));
      refresh();
    }));
  }
  const count=state.targets.size;
  const total=state.catalog.families.filter(f=>state.targets.has(f.topic)&&familyFits(f)).length;
  $("coverage").textContent=count+" נושאי יעד · "+total+" משפחות מקומיות מתאימות (לפני בדיקת תחביר והיסטוריה)";
}
function refresh() {
  if(!state.catalog)return;
  $("chosen-track").textContent=labels[state.track];
  $("provider-note").textContent=$("provider").value==="local"?
    "הקוד נבנה ומורץ ב-GitHub Actions. המשפחות סופיות; וריאציה אינה בהכרח רעיון חדש.":"נדרש OPENAI_API_KEY ב-GitHub Actions Secrets. השאלות חדשות לפי המפרט, אך קוד המודל לא מורץ אוטומטית ומסומן לבדיקה.";
  renderTopics();
  $("form-error").hidden=true;
}
function setProfile() {
  const p=profile(),fixed=academic();
  state.learned=new Set(p.default_topics);
  state.targets=new Set(fixed?fixedTopics:p.default_targets);
  $("count").value=fixed?4:p.default_question_count;
  $("minutes").value=fixed?120:p.default_duration_minutes;
  $("difficulty-min").value=fixed?3:1;
  $("difficulty-max").value=fixed?4:5;
  $("points").value=100;$("depth").value=p.max_loop_depth;
  $("no-break").checked=p.blocked_constructs.includes("break");
  $("title").value=labels[state.track]+(fixed?" · מבחן ארבע שאלות":"");
  $("profile-description").textContent=fixed?"מבנה תואם למבחני הדוגמה האקדמיים בתיקייה 24.":p.description;
  // A single mode must have feasible target families where possible.
  if(!fixed){
    state.targets=new Set([...state.targets].filter(t=>localCount(t)>0));
    if(!state.targets.size) {
      const first=[...state.learned].find(t=>localCount(t)>0);
      if(first)state.targets.add(first);
    }
    const count=state.catalog.families.filter(f=>state.targets.has(f.topic)&&familyFits(f)).length;
    if(count>0)$("count").value=Math.min(Number($("count").value),count);
    $("count").value=Math.max(state.targets.size,Number($("count").value));
  }
  refresh();
}
function chooseTrack(track) {
  if(!state.catalog)return;
  state.track=track;
  document.querySelectorAll("[data-track]").forEach(b=>{
    const selected=b.dataset.track===track;b.classList.toggle("selected",selected);b.setAttribute("aria-pressed",String(selected));
  });
  $("profile").replaceChildren();
  if(track==="university_write"){
    const o=el("option","מבחן אקדמי במבנה 4 שאלות (כמו תיקייה 24)");o.value="sample_exam";$("profile").append(o);
  }
  const list=profiles().filter(p=>track.startsWith("school")?p.id.startsWith("school_")||p.id==="engineering_projects":p.id.startsWith("university_")||p.id.startsWith("data_"));
  for(const p of list){const option=el("option",p.label);option.value=p.id;$("profile").append(option)}
  $("profile").value=state.catalog.tracks[track][2];
  setProfile();
}
function getRequest() {
  const p=profile(),fixed=academic();
  const config={
    title:$("title").value.trim()||labels[state.track],
    profile:$("profile").value,
    learned_topics:[...state.learned],
    topics:fixed?fixedTopics:[...state.targets],
    question_count:fixed?4:Number($("count").value),
    duration_minutes:Number($("minutes").value),
    difficulty_min:fixed?3:Number($("difficulty-min").value),
    difficulty_max:fixed?4:Number($("difficulty-max").value),
    total_points:fixed?100:Number($("points").value),
    variants:Number($("variants").value),
    max_loop_depth:Number($("depth").value),
    blocked_constructs:p.blocked_constructs.filter(b=>b!=="break"&&b!=="continue"),
    avoid_history:$("only-new").checked,
    seed:$("seed").value.trim(),
    provider:$("provider").value
  };
  if($("no-break").checked)config.blocked_constructs.push("break","continue");
  if(!config.topics.length)throw Error("יש לבחור לפחות נושא אחד.");
  if(config.question_count<config.topics.length)throw Error("מספר השאלות חייב להספיק לכל נושאי היעד.");
  if(config.difficulty_min>config.difficulty_max)throw Error("טווח הקושי אינו תקין.");
  if(config.total_points<config.question_count)throw Error("הניקוד חייב לאפשר נקודה לפחות לכל שאלה.");
  if(fixed&&config.duration_minutes<113)throw Error("למבנה האקדמי דרושות לפחות 113 דקות לפי האומדן.");
  if(config.provider==="local"&&!fixed){
    const candidates=state.catalog.families.filter(f=>config.topics.includes(f.topic)&&familyFits(f));
    const missing=config.topics.filter(t=>!candidates.some(f=>f.topic===t));
    if(missing.length)throw Error("אין משפחות מקומיות בטווח הקושי עבור: "+missing.map(t=>topicById(t).label).join(", ")+". הרחיבו קושי או בחרו במנוע מודל.");
    if(candidates.length<config.question_count)throw Error("יש "+candidates.length+" משפחות מקומיות מתאימות בלבד. הפחיתו שאלות או הרחיבו נושאים/קושי. ליצירת רעיונות חדשים מעבר למשפחות בחרו במנוע מודל.");
  }
  return {version:1,track:state.track,publication:$("publication").value,config};
}
function submit(event) {
  event.preventDefault();
  if(!state.catalog)return;
  try{
    const request=getRequest();
    const url=new URL(REPO+"/issues/new");
    url.searchParams.set("title","[EXAMGEN] "+request.config.title);
    url.searchParams.set("body",JSON.stringify(request,null,2));
    // The owner's explicit authenticated Submit action creates the issue.
    // No credentials or secrets enter the static web app.
    window.location.assign(url.toString());
  } catch(error){$("form-error").textContent=error.message;$("form-error").hidden=false;}
}
function link(label,url){const a=el("a",label);a.href=url;return a}
function renderLibrary(){
  const filter=$("filter").value,query=$("search").value.trim().toLowerCase();
  const list=state.exams.filter(m=>(filter==="all"||m.track===filter)&&m.title.toLowerCase().includes(query));
  $("exam-list").replaceChildren();
  if(!list.length){$("exam-list").append(el("div","אין מבחנים מתאימים לסינון. בקשות חדשות יופיעו לאחר פרסום האתר.","notice"));return}
  for(const m of list) {
    if(!/^(school_read|school_write|university_read|university_write)\/(?:issue|run|demo)-[a-zA-Z0-9-]+$/.test(m.path))continue;
    const card=el("article",undefined,"exam-card");
    card.append(el("h3",m.title));
    card.append(el("p",labels[m.track]+" · "+m.question_count+" שאלות · "+m.duration_minutes+" דקות · "+m.total_points+" נק׳"));
    card.append(el("p",(m.validation==="passed"?"הפתרונות נבדקו בהרצה":"אימות סטטי בלבד · דרושה בדיקת מורה")+" · "+m.created_at.slice(0,10)));
    const links=el("div",undefined,"exam-links");
    const path="/25_python_exam_generator/generated/"+m.path;
    for(const v of m.variants){
      if(!["A","B"].includes(v.label))continue;
      links.append(link("שאלון "+v.label+" · Markdown",REPO+"/blob/main"+path+"/exam_"+v.label+".md"),
                   link("הדפסה "+v.label,"exams/"+m.path+"/exam_"+v.label+".html"));
      if(m.publication==="practice"){
        links.append(link("פתרון "+v.label,REPO+"/blob/main"+path+"/solution_"+v.label+".md"),
                     link("רמזים "+v.label,REPO+"/blob/main"+path+"/guide_"+v.label+".md"));
      }
    }
    links.append(link("כל הקבצים",REPO+"/tree/main"+path));
    card.append(links);$("exam-list").append(card);
  }
}
async function init(){
  try{
    const response=await fetch("catalog.json",{cache:"no-store"});
    if(!response.ok)throw Error("מפת הלימוד אינה זמינה.");
    state.catalog=await response.json();
    $("catalog-status").textContent=state.catalog.curriculum.topics.length+" נושאים · "+state.catalog.families.length+" משפחות";
    chooseTrack("school_read");
    $("create").disabled=false;
  }catch(error){$("load-error").textContent=error.message+" אפשר להשתמש ב-Run workflow ב-GitHub."; $("load-error").hidden=false}
  try{
    const response=await fetch("exams.json",{cache:"no-store"});
    if(!response.ok)throw Error("רשימת מבחנים אינה זמינה");
    state.exams=await response.json();
  }catch(error){$("exam-list").append(el("p",error.message,"notice"))}
  renderLibrary();
}
document.querySelectorAll("[data-track]").forEach(b=>b.addEventListener("click",()=>chooseTrack(b.dataset.track)));
$("profile").addEventListener("change",setProfile);
$("provider").addEventListener("change",refresh);
$("difficulty-min").addEventListener("change",refresh);
$("difficulty-max").addEventListener("change",refresh);
$("reset-topics").addEventListener("click",()=>{state.targets=new Set(profile().default_targets.filter(t=>state.learned.has(t)));refresh()});
$("exam-form").addEventListener("submit",submit);
$("filter").addEventListener("change",renderLibrary);
$("search").addEventListener("input",renderLibrary);
init();
