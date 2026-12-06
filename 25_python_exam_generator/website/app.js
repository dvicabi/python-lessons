"use strict";

/* Instructor workspace. All generated content is inserted as text, never HTML. */
(() => {
  const $ = (id) => document.getElementById(id);
  const state = {
    catalog: null,
    topics: new Map(),
    profiles: new Map(),
    learned: new Set(),
    targets: new Set(),
    kinds: new Set(["write", "trace", "debug", "complete", "explain", "improve", "mcq", "project"]),
    profileBlocks: [],
    exam: null,
    audience: "student",
    variant: "A",
    busy: false,
    toastTimer: null,
    authoringRequest: null,
  };
  const AUTHORING_SESSION_KEY = "python-exam-authoring-request-v1";
  const kindLabels = {
    write: "כתיבת קוד", trace: "מעקב ופלט", debug: "איתור ותיקון שגיאות",
    complete: "השלמת קוד", explain: "הסבר וניתוח", improve: "שיפור פתרון",
    mcq: "רב־ברירה", project: "משימה יישומית",
  };
  const constructLabels = {
    break: "break", continue: "continue", tuples: "tuples", dicts: "dicts",
    sets: "sets", comprehensions: "comprehensions", lambda: "lambda",
    global: "global", nonlocal: "nonlocal", decorators: "decorators",
    functions: "functions", classes: "classes", oop: "oop", recursion: "recursion",
  };

  function node(tag, className = "", text = null) {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (text !== null && text !== undefined) element.textContent = String(text);
    return element;
  }

  function toast(message) {
    clearTimeout(state.toastTimer);
    $("toast").textContent = message;
    $("toast").hidden = false;
    state.toastTimer = setTimeout(() => { $("toast").hidden = true; }, 5000);
  }

  async function request(path, options = {}) {
    const response = await fetch(path, {
      credentials: "same-origin",
      headers: { "Accept": "application/json", ...(options.headers || {}) },
      ...options,
    });
    let data;
    try { data = await response.json(); }
    catch (_) { throw new Error("השרת החזיר תשובה שלא ניתן לקרוא. ודאו שהשרת פועל ונסו שוב."); }
    if (!response.ok) {
      const error = new Error(data.error || `הבקשה לא הושלמה (${response.status}).`);
      error.details = data.details;
      throw error;
    }
    return data;
  }

  function announceError(error) {
    const box = $("form-error");
    box.replaceChildren(node("strong", "", error.message || String(error)));
    if (Array.isArray(error.details) && error.details.length) {
      const list = node("ul");
      error.details.forEach((detail) => list.append(node("li", "", typeof detail === "string" ? detail : detail.message || JSON.stringify(detail))));
      box.append(list);
    }
    box.hidden = false;
    box.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }

  function topicName(id) { return state.topics.get(id)?.label || id; }
  function profileName(id) { return state.profiles.get(id)?.label || id || "מסלול אישי"; }
  function selectedProvider() { return document.querySelector('input[name="provider"]:checked')?.value || "local"; }

  function prerequisites(ids) {
    const result = new Set();
    const visit = (id) => {
      if (result.has(id) || !state.topics.has(id)) return;
      result.add(id);
      (state.topics.get(id).prerequisites || []).forEach(visit);
    };
    ids.forEach(visit);
    return result;
  }

  function currentBlocked() {
    const values = state.profileBlocks.filter((item) => item !== "break" && item !== "continue");
    if ($("no-break").checked) values.push("break");
    if ($("no-continue").checked) values.push("continue");
    return [...new Set(values)];
  }

  function ensureQuestionCount(announce = false) {
    const count = Number($("question-count").value);
    const required = state.targets.size;
    if (required > count && required <= 20) {
      $("question-count").value = required;
      if (announce) toast(`מספר השאלות עודכן ל־${required}, כדי לתת מקום לכל נושא שנבחר.`);
    }
  }

  function setLearned(id, checked) {
    const before = state.learned.size;
    if (checked) {
      prerequisites([id]).forEach((item) => state.learned.add(item));
      const added = state.learned.size - before;
      if (added > 1) toast(`נוספו ${topicName(id)} ועוד ${added - 1} דרישות קדם לרשימת החומר שנלמד.`);
    } else {
      state.learned.delete(id);
      let changed = true;
      while (changed) {
        changed = false;
        [...state.learned].forEach((item) => {
          if ((state.topics.get(item)?.prerequisites || []).some((dependency) => !state.learned.has(dependency))) {
            state.learned.delete(item);
            changed = true;
          }
        });
      }
      const removed = before - state.learned.size;
      if (removed > 1) toast(`הוסרו ${topicName(id)} ועוד ${removed - 1} נושאים שתלויים בו.`);
    }
    state.targets = new Set([...state.targets].filter((item) => state.learned.has(item)));
    renderTopics();
    updateCapacity();
  }

  function renderTopics() {
    const targetList = $("target-topics");
    const learnedList = $("learned-topics");
    const filter = $("topic-search").value.trim().toLocaleLowerCase();
    targetList.replaceChildren();
    learnedList.replaceChildren();
    state.catalog.curriculum.topics.forEach((topic) => {
      if (state.learned.has(topic.id)) {
        const label = node("label", "topic-chip");
        label.title = topic.description || topic.label;
        const input = node("input");
        input.type = "checkbox";
        input.value = topic.id;
        input.checked = state.targets.has(topic.id);
        input.addEventListener("change", () => {
          if (input.checked) state.targets.add(topic.id);
          else state.targets.delete(topic.id);
          $("topics-count").textContent = `${state.targets.size} נבחרו`;
          ensureQuestionCount(true);
          updateCapacity();
        });
        label.append(input, node("span", "chip-check", "✓"), node("span", "", topic.label));
        targetList.append(label);
      }
      if (filter && !`${topic.id} ${topic.label} ${topic.description || ""}`.toLocaleLowerCase().includes(filter)) return;
      const label = node("label", "learned-topic");
      const checkbox = node("input");
      checkbox.type = "checkbox";
      checkbox.value = topic.id;
      checkbox.checked = state.learned.has(topic.id);
      checkbox.addEventListener("change", () => setLearned(topic.id, checkbox.checked));
      const info = node("span");
      info.append(node("strong", "", topic.label));
      const requirements = (topic.prerequisites || []).map(topicName);
      info.append(node("small", "", requirements.length ? `דרישות קדם: ${requirements.join(" · ")}` : topic.description || "ללא דרישות קדם"));
      label.append(checkbox, info);
      learnedList.append(label);
    });
    if (!targetList.childElementCount) targetList.append(node("p", "field-help", "לא נבחר חומר שנלמד. פתחו את התאמת החומר וסמנו את הנושאים המתאימים."));
    if (!learnedList.childElementCount) learnedList.append(node("p", "field-help", "לא נמצאו נושאים שמתאימים לחיפוש."));
    $("topics-count").textContent = `${state.targets.size} נבחרו`;
    $("learned-count").textContent = String(state.learned.size);
  }

  function renderKinds() {
    const list = $("question-kinds");
    list.replaceChildren();
    const kinds = state.catalog.kinds || Object.entries(kindLabels).map(([id, label]) => ({ id, label }));
    kinds.forEach((kind) => {
      const id = typeof kind === "string" ? kind : kind.id;
      const title = typeof kind === "string" ? kindLabels[id] || id : kind.label;
      kindLabels[id] = title;
      const label = node("label", "kind-card");
      const input = node("input");
      input.type = "checkbox";
      input.value = id;
      input.checked = state.kinds.has(id);
      input.addEventListener("change", () => {
        if (input.checked) state.kinds.add(id);
        else state.kinds.delete(id);
        updateCapacity();
      });
      label.append(input, node("span", "", title));
      list.append(label);
    });
  }

  function setProfile(id, notify = true) {
    const profile = state.profiles.get(id);
    if (!profile) return;
    state.learned = new Set(profile.default_topics || []);
    state.targets = new Set(profile.default_targets || (profile.default_topics || []).slice(-2));
    state.profileBlocks = [...(profile.blocked_constructs || [])];
    $("profile-description").textContent = profile.description || "";
    $("no-break").checked = state.profileBlocks.includes("break");
    $("no-continue").checked = state.profileBlocks.includes("continue");
    $("max-loop-depth").value = String(profile.max_loop_depth ?? 3);
    const extraBlocks = state.profileBlocks.filter((item) => !["break", "continue"].includes(item));
    $("profile-restrictions").textContent = extraBlocks.length ? `מגבלות נוספות של המסלול: ${extraBlocks.map((item) => constructLabels[item] || item).join(", ")}.` : "הפתרונות מוגבלים לנושאים שסומנו כחומר שנלמד.";
    $("topic-search").value = "";
    $("question-count").value = String(Math.max(profile.default_question_count || 4, state.targets.size));
    const suggestedMinutes = profile.default_duration_minutes || 60;
    const currentMinutes = Number($("duration").value) || 0;
    $("duration").value = String(Math.max(currentMinutes, suggestedMinutes));
    renderTopics();
    updateCapacity();
    if (notify) toast(`המסלול עודכן עם החומר ומגבלות הקוד שלו. נבחרו ${$("question-count").value} שאלות במסגרת של ${$("duration").value} דקות; אפשר לשנות את שניהם.`);
  }

  function updateDifficulty(changed = null) {
    let min = Number($("difficulty-min").value);
    let max = Number($("difficulty-max").value);
    if (min > max) {
      if (changed === "min") { max = min; $("difficulty-max").value = String(max); }
      else { min = max; $("difficulty-min").value = String(min); }
    }
    $("difficulty-label").textContent = min === max ? String(min) : `${min}–${max}`;
    const levels = state.catalog?.curriculum.difficulties || [];
    const selected = levels.find((level) => Number(level.id) === max);
    $("difficulty-description").textContent = selected?.description || "הקושי נקבע לפי עומק החשיבה, מספר השלבים ומקרי הקצה, בתוך הנושאים שנבחרו.";
    updateCapacity();
  }

  function eligibleFamilies() {
    if (!state.catalog) return [];
    const min = Number($("difficulty-min").value);
    const max = Number($("difficulty-max").value);
    const blocked = new Set(currentBlocked());
    return (state.catalog.families || []).filter((family) => {
      if (!state.targets.has(family.topic)) return false;
      if (Number(family.difficulty) < min || Number(family.difficulty) > max) return false;
      if (!(family.kinds || []).some((kind) => state.kinds.has(kind))) return false;
      const concepts = prerequisites([family.topic, ...(family.concepts || [])]);
      if ([...concepts].some((id) => !state.learned.has(id))) return false;
      if ((family.concepts || []).some((concept) => blocked.has(concept))) return false;
      if (family.max_loop_depth !== undefined && Number(family.max_loop_depth) > Number($("max-loop-depth").value)) return false;
      if (family.loop_depth !== undefined && Number(family.loop_depth) > Number($("max-loop-depth").value)) return false;
      return true;
    });
  }

  function updateCapacity() {
    if (!state.catalog) return;
    const note = $("capacity-note");
    note.classList.remove("warning");
    if (selectedProvider() !== "local") {
      note.textContent = "המודל יקבל את נושאי הלימוד, המגבלות ומפרט המבחן. מקוריות ואיכות פדגוגית דורשות גם בדיקת מורה.";
      $("context").disabled = false;
      return;
    }
    $("context").disabled = false;
    const available = eligibleFamilies();
    const needed = Number($("question-count").value) || 0;
    const missing = [...state.targets].filter((topic) => !available.some((family) => family.topic === topic));
    if (!state.targets.size) {
      note.textContent = "יש לבחור לפחות נושא אחד למבחן.";
      note.classList.add("warning");
    } else if (!state.kinds.size) {
      note.textContent = "יש לבחור לפחות סוג שאלה אחד.";
      note.classList.add("warning");
    } else if (missing.length) {
      note.textContent = `לא נמצאה התאמה מקומית עבור: ${missing.map(topicName).join(", ")}. הרחיבו קושי או סוגי שאלות, עדכנו את הנושאים או עברו ליצירה באמצעות מודל.`;
      note.classList.add("warning");
    } else {
      note.textContent = `${available.length} משפחות תרגילים תואמות למפרט לפני בדיקת היסטוריה ומגבלות הקוד. לכל שאלה ייבחר רעיון שונה באותו מבחן.`;
      if (needed > available.length) {
        note.textContent += ` נבחרו ${needed} שאלות; כדאי להפחית את הכמות או להרחיב את המפרט.`;
        note.classList.add("warning");
      }
    }
  }

  function collectConfig() {
    return {
      title: $("exam-title").value.trim(),
      profile: $("profile").value,
      topics: [...state.targets],
      learned_topics: [...state.learned],
      kinds: [...state.kinds],
      difficulty_min: Number($("difficulty-min").value),
      difficulty_max: Number($("difficulty-max").value),
      question_count: Number($("question-count").value),
      duration_minutes: Number($("duration").value),
      total_points: Number($("total-points").value),
      seed: $("seed").value.trim(),
      provider: selectedProvider(),
      variants: Number($("variants").value),
      blocked_constructs: currentBlocked(),
      max_loop_depth: Number($("max-loop-depth").value),
      avoid_history: $("avoid-history").checked,
      context: $("context").value.trim(),
    };
  }

  function validateConfig(config) {
    if (!config.title) throw new Error("יש לתת שם למבחן.");
    if (!config.topics.length) throw new Error("בחרו לפחות נושא אחד למבחן.");
    if (!config.kinds.length) throw new Error("בחרו לפחות סוג שאלה אחד.");
    if (config.question_count < config.topics.length) throw new Error("מספר השאלות צריך להספיק לכל הנושאים שנבחרו. הגדילו אותו או צמצמו את נושאי המבחן.");
    if (config.total_points < config.question_count) throw new Error("סך הנקודות צריך לאפשר לפחות נקודה אחת לכל שאלה.");
    if (config.provider === "openai" && !state.catalog.providers?.openai?.available) throw new Error("יצירה באמצעות מודל עדיין אינה מוגדרת בשרת. אפשר להשתמש כעת בתרגול המקומי.");
  }

  function setBusy(busy) {
    state.busy = busy;
    $("config-fields").disabled = busy;
    $("loading-state").hidden = !busy;
    $("generate-button").querySelector("span").textContent = busy ? "המבחן נוצר…" : "יצירת מבחן";
    $("history-toggle").disabled = busy;
    $("refresh-history").disabled = busy;
    $("workspace").setAttribute("aria-busy", String(busy));
    if (busy) {
      $("loading-title").textContent = "בונים את המבחן שלך";
      $("empty-state").hidden = true;
      $("exam-result").hidden = true;
      $("draft-status").textContent = "בתהליך יצירה";
      $("loading-message").textContent = selectedProvider() === "openai"
        ? "יוצרים שאלות לפי מפרט ההוראה ובודקים את המבנה ואת מגבלות הקוד. יצירה באמצעות מודל עשויה להימשך כמה דקות."
        : "מרכיבים מבחן ממשפחות התרגילים המתאימות, ומבצעים את הבדיקות הזמינות.";
      $("workspace").scrollIntoView({ behavior: "smooth", block: "start" });
    } else {
      $("openai-provider").disabled = !state.catalog.providers?.openai?.available;
      $("empty-state").hidden = Boolean(state.exam);
      $("exam-result").hidden = !state.exam;
      $("draft-status").textContent = state.exam ? "מוכן לבדיקה שלך" : "עוד לא נוצר מבחן";
      $("draft-status").classList.toggle("active", Boolean(state.exam));
      updateAuthoringControls();
    }
  }

  function updateAuthoringControls() {
    const request = state.authoringRequest;
    $("authored-file").disabled = !request || state.busy;
    $("import-questions").disabled = !request || !$("authored-file").files.length || state.busy;
    if (!request) {
      $("authoring-status").textContent = "קודם מכינים בקשה לפי ההגדרות הנוכחיות.";
      return;
    }
    const config = request.config;
    const variantText = config.variants === 1 ? "גרסה אחת" : `${config.variants} גרסאות`;
    $("authoring-status").textContent = `מפרט מוכן: ${config.title}, ${config.question_count} שאלות, ${variantText}. הייבוא ישתמש במפרט הזה גם אם משנים כעת את הטופס. בקשה חדשה תחליף אותו.`;
  }

  function downloadText(text, filename) {
    const url = URL.createObjectURL(new Blob([text], { type: "text/plain;charset=utf-8" }));
    const link = node("a");
    link.href = url;
    link.download = filename;
    document.body.append(link); link.click(); link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  async function prepareAuthoringRequest() {
    if (state.busy || !state.catalog) return;
    $("form-error").hidden = true;
    let config;
    try {
      config = collectConfig();
      validateConfig({ ...config, provider: "local" });
    } catch (error) { announceError(error); return; }
    setBusy(true);
    $("loading-title").textContent = "מכינים בקשה לכתיבה בצ׳אט";
    $("loading-message").textContent = "אורזים את מפרט המבחן, גבולות החומר ומבנה התשובה לקובץ שאפשר להעביר לצ׳אט.";
    try {
      const response = await request("/api/authoring-request", {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json", "X-CSRF-Token": state.catalog.csrf_token || "" },
        body: JSON.stringify(config),
      });
      if (!response.request?.config || typeof response.text !== "string") throw new Error("לא התקבל מפרט כתיבה תקין מהשרת.");
      state.authoringRequest = response.request;
      // Preserve the authoring boundary across refreshes in this instructor tab.
      // The server validates the stored configuration again on import.
      try { sessionStorage.setItem(AUTHORING_SESSION_KEY, JSON.stringify(response.request)); } catch (_) { /* Optional browser persistence. */ }
      $("authored-file").value = "";
      downloadText(response.text, "authoring_request.txt");
      toast("הבקשה הורדה. הדביקו אותה בצ׳אט, שמרו את התשובה כ־JSON וייבאו אותה כאן.");
    } catch (error) { announceError(error); }
    finally { setBusy(false); }
  }

  async function importAuthoredQuestions() {
    if (state.busy || !state.catalog) return;
    $("form-error").hidden = true;
    let payload;
    try {
      if (!state.authoringRequest?.config) throw new Error("יש להכין תחילה בקשה לכתיבת שאלות. כך הייבוא ייבדק מול המפרט שבחרתם.");
      const file = $("authored-file").files[0];
      if (!file) throw new Error("בחרו את קובץ ה־JSON שהתקבל לאחר כתיבת השאלות.");
      if (file.size > 1_800_000) throw new Error("קובץ השאלות גדול מדי. יש לייבא קובץ JSON בגודל של עד 1.8MB.");
      let data;
      try { data = JSON.parse(await file.text()); }
      catch (_) { throw new Error("הקובץ אינו JSON תקין. שמרו רק את תוכן ה־JSON שהתקבל, ללא סימוני קוד או הסברים סביבו."); }
      if (!data || typeof data !== "object" || !Array.isArray(data.variants)) throw new Error("מבנה הקובץ חסר. נדרש אובייקט JSON עם variants, ובכל גרסה label ו־questions, לפי הבקשה שהורדה.");
      payload = { config: state.authoringRequest.config, variants: data.variants };
    } catch (error) { announceError(error); return; }
    setBusy(true);
    $("loading-title").textContent = "בודקים את השאלות שנכתבו";
    $("loading-message").textContent = "בודקים את המבנה, הכיסוי ומגבלות הקוד מול מפרט הכתיבה. קוד מיובא אינו מורץ אוטומטית.";
    try {
      const response = await request("/api/import", {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json", "X-CSRF-Token": state.catalog.csrf_token || "" },
        body: JSON.stringify(payload),
      });
      state.exam = response.exam || response;
      state.audience = "student";
      state.variant = state.exam.variants?.[0]?.label || "A";
      renderExam();
      await loadHistory();
      toast("המבחן יובא ונשמר. בדקו את התוכן והפתרונות בתצוגת מורה לפני שימוש בכיתה.");
    } catch (error) { announceError(error); }
    finally { setBusy(false); }
  }

  async function generate(event) {
    event.preventDefault();
    if (state.busy || !state.catalog) return;
    $("form-error").hidden = true;
    let config;
    try { config = collectConfig(); validateConfig(config); }
    catch (error) { announceError(error); return; }
    setBusy(true);
    try {
      const response = await request("/api/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json", "X-CSRF-Token": state.catalog.csrf_token || "" },
        body: JSON.stringify(config),
      });
      state.exam = response.exam || response;
      state.audience = "student";
      state.variant = state.exam.variants?.[0]?.label || "A";
      if (state.exam.config?.seed) $("seed").value = state.exam.config.seed;
      renderExam();
      await loadHistory();
      toast("המבחן נוצר ונשמר. אפשר לעבור לתצוגת מורה כדי לבדוק את הפתרונות והמחוון.");
    } catch (error) { announceError(error); }
    finally { setBusy(false); }
  }

  function addParagraph(parent, title, text) {
    if (!text) return;
    if (title) parent.append(node("h4", "", title));
    parent.append(node("p", "", text));
  }

  function addList(parent, title, items, ordered = false) {
    if (!Array.isArray(items) || !items.length) return;
    if (title) parent.append(node("h4", "", title));
    const list = node(ordered ? "ol" : "ul");
    items.forEach((item) => list.append(node("li", "", typeof item === "string" ? item : item.text || item.description || JSON.stringify(item))));
    parent.append(list);
  }

  function codeBlock(code, className = "question-code") {
    const pre = node("pre", className);
    pre.tabIndex = 0;
    pre.setAttribute("dir", "ltr");
    pre.append(node("code", "", code));
    return pre;
  }

  function disclosure(label, content, className = "teacher-subdetails") {
    const details = node("details", className);
    details.append(node("summary", "", label), content);
    return details;
  }

  function validationMessage(validation) {
    const status = validation?.status || "unverified";
    const labels = {
      passed: "הבדיקות האוטומטיות שהוגדרו לשאלה עברו.",
      verified: "הבדיקות האוטומטיות שהוגדרו לשאלה עברו.",
      tested: "הבדיקות האוטומטיות שהוגדרו לשאלה עברו.",
      dependency_missing: "בדיקת הרצה לא הושלמה: חסרה ספרייה בסביבת השרת.",
      static_only: "בוצעו בדיקות מבנה בלבד. הקוד לא הורץ אוטומטית.",
      needs_review: "נדרשת בדיקת מורה. אין אישור אוטומטי לנכונות הפתרון.",
      review_required: "נדרשת בדיקת מורה. אין אישור אוטומטי לנכונות הפתרון.",
      manual_review: "תשובה עיונית דורשת בדיקת מורה באמצעות המחוון.",
      failed: "לפחות בדיקה אחת לא עברה. יש לבדוק ולתקן לפני שימוש.",
      skipped: "לא בוצעה בדיקת הרצה אוטומטית לשאלה הזאת.",
      unverified: "לא סופק אימות הרצה לשאלה. יש לבדוק את הפתרון לפני שימוש.",
    };
    return labels[status] || "יש לבדוק את דוח האימות ואת הפתרון לפני שימוש.";
  }

  function renderTeacher(question) {
    const content = node("div", "teacher-content");
    const validation = question.validation || {};
    const validated = ["passed", "verified", "tested"].includes(validation.status);
    const badge = node("div", `validation-note${validated ? "" : " review"}`);
    badge.append(node("strong", "", validationMessage(validation)));
    addList(badge, null, validation.warnings || []);
    content.append(badge);
    if (question.answer) {
      content.append(node("h4", "", question.kind === "trace" ? "הפלט הצפוי" : "תשובה"));
      if (question.kind === "trace") content.append(codeBlock(question.answer));
      else content.append(node("p", "", question.answer));
    }
    if (question.kind === "mcq" && Number.isInteger(question.correct_choice) && question.correct_choice >= 0) {
      addParagraph(content, "התשובה הנכונה", `${question.correct_choice + 1}. ${(question.choices || [])[question.correct_choice] || ""}`);
    }
    if (question.solution_code) {
      content.append(node("h4", "", "פתרון מוצע"), codeBlock(question.solution_code));
    }
    addParagraph(content, "דרך החשיבה", question.explanation);
    if (question.hints?.length) {
      const hints = node("div");
      addList(hints, null, question.hints, true);
      content.append(disclosure("רמזים מדורגים", hints));
    }
    addList(content, "טעויות נפוצות", question.mistakes);
    addList(content, "דרכים חלופיות", question.alternatives);
    if (question.rubric?.length) {
      content.append(node("h4", "", "מחוון בדיקה"));
      const table = node("table", "rubric-table");
      const head = node("thead");
      const row = node("tr");
      const criterion = node("th", "", "קריטריון"); criterion.scope = "col";
      const points = node("th", "", "נקודות"); points.scope = "col";
      row.append(criterion, points); head.append(row); table.append(head);
      const body = node("tbody");
      question.rubric.forEach((item) => {
        const tr = node("tr");
        const value = item.points ?? ((Number(question.points) || 0) * Number(item.weight || 0) / 100);
        tr.append(node("td", "", item.criterion), node("td", "", Number(value.toFixed ? value.toFixed(2) : value)));
        body.append(tr);
      });
      table.append(body); content.append(table);
    }
    if (question.tests?.length) {
      const tests = node("div");
      addParagraph(tests, null, "הבדיקות הבאות מלוות את הפתרון. סטטוס ההרצה מופיע בראש הפתרון; עצם הצגת הבדיקות אינו מעיד שהן הורצו.");
      question.tests.forEach((test) => { tests.append(node("h4", "", test.name || "בדיקה"), codeBlock(test.code || "")); });
      content.append(disclosure("בדיקות ודוגמאות אימות", tests));
    }
    if (Array.isArray(validation.checks) && validation.checks.length) {
      const checks = node("div");
      addList(checks, null, validation.checks.map((check) => typeof check === "string" ? check : check.message || check.name || JSON.stringify(check)));
      content.append(disclosure("פרטי בדיקות המבנה", checks));
    }
    return disclosure("פתרון, רמזים ומחוון למורה", content, "teacher-details");
  }

  function renderQuestion(question, index) {
    const card = node("section", "question-card");
    const heading = node("div", "question-heading");
    const titleGroup = node("div", "question-title-group");
    titleGroup.append(node("h3", "", question.title || `שאלה ${index + 1}`));
    const tags = node("div", "question-tags");
    tags.append(node("span", "", kindLabels[question.kind] || question.kind || ""));
    if (state.audience === "teacher") {
      tags.append(node("span", "", topicName(question.topic)), node("span", "", `קושי ${question.difficulty}`));
      if (question.estimated_minutes) tags.append(node("span", "", `כ־${question.estimated_minutes} דקות`));
    }
    titleGroup.append(tags);
    heading.append(node("span", "question-number", String(index + 1).padStart(2, "0")), titleGroup, node("span", "question-points", `${question.points ?? ""} נק׳`));
    card.append(heading, node("p", "question-prompt", question.prompt || ""));
    if (question.starter_code) card.append(codeBlock(question.starter_code));
    if (question.sample_input) {
      card.append(node("p", "field-help", "קלט לדוגמה:"), codeBlock(typeof question.sample_input === "string" ? question.sample_input : JSON.stringify(question.sample_input, null, 2)));
    }
    if (question.choices?.length) {
      const choices = node("ol", "choices-list");
      question.choices.forEach((choice) => choices.append(node("li", "", choice)));
      card.append(choices);
    }
    if (state.audience === "teacher") card.append(renderTeacher(question));
    else if (question.kind !== "mcq") card.append(node("div", "answer-lines"));
    return card;
  }

  function activeVariant() {
    return state.exam?.variants?.find((variant) => variant.label === state.variant) || state.exam?.variants?.[0];
  }

  function renderWarnings() {
    const list = $("exam-warnings");
    list.replaceChildren();
    const warnings = [...(state.exam.warnings || [])];
    if (state.exam.config?.provider === "openai") warnings.unshift("המבחן נוצר באמצעות מודל. יש לבדוק ניסוח, פתרונות, מקוריות והתאמה לכיתה לפני שימוש.");
    if (state.exam.config?.provider === "import") warnings.unshift("המבחן יובא מקובץ. קוד השאלות והפתרונות לא הורץ אוטומטית; יש לבדוק אותם לפני שימוש בכיתה.");
    if (!warnings.length) return;
    const notice = node("div", "notice");
    const items = node("ul");
    [...new Set(warnings)].forEach((warning) => items.append(node("li", "", typeof warning === "string" ? warning : warning.message || JSON.stringify(warning))));
    notice.append(items); list.append(notice);
  }

  function renderExam() {
    if (!state.exam) return;
    const exam = state.exam;
    const variant = activeVariant();
    if (!variant || !Array.isArray(variant.questions)) throw new Error("המבחן שהתקבל אינו כולל רשימת שאלות תקינה.");
    state.variant = variant.label;
    $("student-view").classList.toggle("active", state.audience === "student");
    $("teacher-view").classList.toggle("active", state.audience === "teacher");
    $("student-view").setAttribute("aria-pressed", String(state.audience === "student"));
    $("teacher-view").setAttribute("aria-pressed", String(state.audience === "teacher"));
    $("export-label").textContent = `ייצוא גרסת ${state.audience === "student" ? "תלמיד" : "מורה"}`;
    const tabs = $("variant-tabs"); tabs.replaceChildren();
    (exam.variants || []).forEach((item) => {
      const button = node("button", item.label === state.variant ? "active" : "", `גרסה ${item.label}`);
      button.type = "button";
      button.setAttribute("aria-pressed", String(item.label === state.variant));
      button.addEventListener("click", () => { state.variant = item.label; renderExam(); });
      tabs.append(button);
    });
    $("paper-title").textContent = exam.title || exam.config?.title || "מבחן בפייתון";
    $("paper-profile").textContent = profileName(exam.config?.profile || exam.profile);
    $("paper-variant").textContent = `גרסה ${variant.label} · ${state.audience === "student" ? "נוסח לתלמיד" : "עותק למורה"}`;
    const instructions = ["יש לקרוא כל שאלה בעיון ולהסביר בחירות כאשר השאלה דורשת זאת."];
    if (exam.config?.blocked_constructs?.length) instructions.push(`אין להשתמש בכלים הבאים: ${exam.config.blocked_constructs.join(", ")}.`);
    if (Number.isInteger(exam.config?.max_loop_depth)) {
      instructions.push(exam.config.max_loop_depth === 0 ? "אין להשתמש בלולאות במבחן הזה." : `עומק קינון מרבי של לולאות: ${exam.config.max_loop_depth}.`);
    }
    if (variant.questions.some((question) => question.kind === "trace")) instructions.push("בשאלות מעקב יש להכין טבלת מעקב עצמאית ולכתוב פלט מדויק.");
    $("student-instructions").textContent = instructions.join("\n");
    const metadata = $("exam-metadata"); metadata.replaceChildren();
    const points = variant.questions.reduce((sum, question) => sum + Number(question.points || 0), 0);
    const entries = [["שאלות", variant.questions.length], ["דקות", exam.config?.duration_minutes || "—"], ["נקודות", points]];
    entries.forEach(([label, value]) => { const item = node("span"); item.append(node("strong", "", value), node("span", "", label)); metadata.append(item); });
    $("paper-id").textContent = exam.id || "";
    $("question-list").replaceChildren(...variant.questions.map(renderQuestion));
    renderWarnings();
    const quality = $("quality-summary"); quality.replaceChildren();
    if (state.audience === "teacher") {
      const passed = variant.questions.filter((question) => ["passed", "verified", "tested"].includes(question.validation?.status)).length;
      quality.append(node("strong", "", `בדיקת איכות · ${passed} מתוך ${variant.questions.length} שאלות עם סטטוס בדיקות שעברו.`));
      quality.append(node("p", "", "בדיקות אוטומטיות מספקות ראיות לנכונות, אך אינן מחליפות קריאה מקצועית של הניסוח, הקושי, המחוון והפתרון. זמני הפתרון הם הערכות."));
      if ((exam.variants || []).length > 1) quality.append(node("p", "", "גרסאות A ו־B נבנו לפי אותו מפרט. השוואה פדגוגית של הקושי נדרשת לפני שימוש כמועדים מקבילים."));
    } else {
      quality.append(node("p", "", "תצוגת התלמיד מציגה את השאלות בלבד. הייצוא לפי תצוגה זו נוצר בנפרד בצד השרת, ללא הפתרונות ונתוני המורה."));
    }
    $("empty-state").hidden = true;
    $("exam-result").hidden = false;
    $("draft-status").textContent = "מוכן לבדיקה שלך";
    $("draft-status").classList.add("active");
  }

  function exportExam(format) {
    if (!state.exam || state.busy) return;
    const params = new URLSearchParams({ format, audience: state.audience, variant: state.variant });
    const url = `/api/exams/${encodeURIComponent(state.exam.id)}/export?${params.toString()}`;
    const link = node("a");
    link.href = url;
    if (format === "html") {
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      toast("נפתחת גרסה להדפסה. בחלון החדש אפשר להדפיס או לשמור כ־PDF.");
    } else {
      link.download = `${state.exam.id}-${state.variant}-${state.audience}.${format}`;
    }
    document.body.append(link); link.click(); link.remove();
  }

  function applyConfig(config) {
    if (!config) return;
    if (state.profiles.has(config.profile)) {
      $("profile").value = config.profile;
      setProfile(config.profile, false);
    }
    if (Array.isArray(config.learned_topics)) state.learned = new Set(config.learned_topics);
    if (Array.isArray(config.topics)) state.targets = new Set(config.topics);
    if (Array.isArray(config.kinds)) state.kinds = new Set(config.kinds);
    const fields = { title: "exam-title", difficulty_min: "difficulty-min", difficulty_max: "difficulty-max", question_count: "question-count", duration_minutes: "duration", total_points: "total-points", seed: "seed", variants: "variants", max_loop_depth: "max-loop-depth", context: "context" };
    Object.entries(fields).forEach(([key, id]) => { if (config[key] !== undefined && config[key] !== null) $(id).value = String(config[key]); });
    if (Array.isArray(config.blocked_constructs)) {
      state.profileBlocks = [...config.blocked_constructs];
      $("no-break").checked = config.blocked_constructs.includes("break");
      $("no-continue").checked = config.blocked_constructs.includes("continue");
    }
    if (typeof config.avoid_history === "boolean") $("avoid-history").checked = config.avoid_history;
    const provider = config.provider === "openai" && state.catalog.providers?.openai?.available ? "openai" : "local";
    document.querySelector(`input[name="provider"][value="${provider}"]`).checked = true;
    renderTopics(); renderKinds(); updateDifficulty();
  }

  async function openHistory(id) {
    if (state.busy) return;
    $("form-error").hidden = true;
    try {
      const response = await request(`/api/exams/${encodeURIComponent(id)}`);
      state.exam = response.exam || response;
      state.variant = state.exam.variants?.[0]?.label || "A";
      state.audience = "student";
      applyConfig(state.exam.config);
      renderExam();
      $("workspace").scrollIntoView({ behavior: "smooth", block: "start" });
      toast("המבחן נפתח. ההגדרות שלו נטענו כדי לאפשר יצירת מבחן נוסף באותו מפרט.");
    } catch (error) { announceError(error); }
  }

  function formattedDate(value) {
    const date = new Date(value);
    if (!value || Number.isNaN(date.valueOf())) return "";
    return new Intl.DateTimeFormat("he-IL", { timeZone: "Asia/Jerusalem", day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit" }).format(date);
  }

  async function loadHistory() {
    try {
      const data = await request("/api/history");
      const exams = Array.isArray(data.exams) ? data.exams : [];
      $("history-count").textContent = String(exams.length);
      const list = $("history-list"); list.replaceChildren();
      if (!exams.length) list.append(node("p", "history-empty", "עדיין אין מבחנים שמורים. מבחן שתיצרו יישמר כאן עם המפרט, הגרסאות וחומרי המורה."));
      exams.forEach((exam) => {
        const card = node("button", "history-card"); card.type = "button";
        card.append(node("strong", "", exam.title || "מבחן בפייתון"));
        const info = [profileName(exam.profile), exam.question_count ? `${exam.question_count} שאלות` : null, formattedDate(exam.created_at)].filter(Boolean).join(" · ");
        card.append(node("small", "", info));
        card.addEventListener("click", () => openHistory(exam.id));
        list.append(card);
      });
    } catch (_) {
      $("history-list").replaceChildren(node("p", "history-empty", "לא ניתן לטעון כעת את רשימת המבחנים. אפשר לנסות שוב באמצעות רענון הרשימה."));
    }
  }

  function bindEvents() {
    $("generator-form").addEventListener("submit", generate);
    $("profile").addEventListener("change", () => setProfile($("profile").value));
    $("topic-search").addEventListener("input", renderTopics);
    $("difficulty-min").addEventListener("change", () => updateDifficulty("min"));
    $("difficulty-max").addEventListener("change", () => updateDifficulty("max"));
    ["question-count", "variants", "no-break", "no-continue", "max-loop-depth", "avoid-history"].forEach((id) => $(id).addEventListener("change", updateCapacity));
    document.querySelectorAll('input[name="provider"]').forEach((input) => input.addEventListener("change", updateCapacity));
    $("student-view").addEventListener("click", () => { state.audience = "student"; renderExam(); });
    $("teacher-view").addEventListener("click", () => { state.audience = "teacher"; renderExam(); });
    document.querySelectorAll("[data-export]").forEach((button) => button.addEventListener("click", () => exportExam(button.dataset.export)));
    $("history-toggle").addEventListener("click", () => {
      const open = $("history-panel").hidden;
      $("history-panel").hidden = !open;
      $("history-toggle").setAttribute("aria-expanded", String(open));
      if (open) { loadHistory(); $("history-panel").scrollIntoView({ behavior: "smooth", block: "start" }); }
    });
    $("refresh-history").addEventListener("click", loadHistory);
    $("download-authoring-request").addEventListener("click", prepareAuthoringRequest);
    $("authored-file").addEventListener("change", updateAuthoringControls);
    $("import-questions").addEventListener("click", importAuthoredQuestions);
  }

  async function start() {
    bindEvents();
    try {
      state.catalog = await request("/api/catalog");
      const curriculum = state.catalog.curriculum;
      if (!curriculum?.topics?.length || !curriculum?.profiles?.length) throw new Error("מפת הנושאים או מסלולי הלימוד לא נטענו. יש לבדוק את הגדרות השרת.");
      state.topics = new Map(curriculum.topics.map((topic) => [topic.id, topic]));
      state.profiles = new Map(curriculum.profiles.map((profile) => [profile.id, profile]));
      curriculum.profiles.forEach((profile) => { const option = node("option", "", profile.label); option.value = profile.id; $("profile").append(option); });
      const levels = curriculum.difficulties?.length ? curriculum.difficulties : [1, 2, 3, 4, 5].map((id) => ({ id, label: `קושי ${id}` }));
      ["difficulty-min", "difficulty-max"].forEach((id) => levels.forEach((level) => { const option = node("option", "", `${level.id} · ${level.label}`); option.value = String(level.id); $(id).append(option); }));
      $("difficulty-min").value = "1";
      $("difficulty-max").value = "5";
      const profile = state.profiles.has("school_loops") ? "school_loops" : curriculum.profiles[0].id;
      $("profile").value = profile;
      renderKinds(); setProfile(profile, false); updateDifficulty();
      const ai = state.catalog.providers?.openai;
      $("openai-provider").disabled = !ai?.available;
      $("openai-badge").textContent = ai?.available ? "מחובר" : "לא הוגדר";
      if (ai?.available) {
        $("model-setup").replaceChildren(node("strong", "", "החיבור למודל מוגדר"), node("p", "", ai.model ? `מודל השרת: ${ai.model}. בחירה במצב זה שולחת את מפרט המבחן לשירות החיצוני.` : "בחירה במצב זה שולחת את מפרט המבחן לשירות החיצוני."));
      }
      $("config-fields").disabled = false;
      try {
        const saved = JSON.parse(sessionStorage.getItem(AUTHORING_SESSION_KEY) || "null");
        if (saved && saved.config && Array.isArray(saved.blueprint)) state.authoringRequest = saved;
      } catch (_) { /* Browsers may disable storage; authoring still works in this page. */ }
      updateAuthoringControls();
      $("connection-status").classList.add("ready");
      $("connection-status").replaceChildren(node("i"), document.createTextNode("מוכן לעבודה"));
      await loadHistory();
    } catch (error) {
      $("connection-status").classList.add("error");
      $("connection-status").replaceChildren(node("i"), document.createTextNode("החיבור לא הושלם"));
      $("fatal-error").textContent = `${error.message} הפעילו את שרת המחולל ופתחו מחדש את הכתובת המקומית שלו. פתיחת קובץ ה־HTML ישירות אינה מפעילה את המערכת.`;
      $("fatal-error").hidden = false;
    }
  }

  start();
})();
