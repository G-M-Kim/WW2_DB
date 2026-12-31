/* WW2_Archive Interactive Timeline v2.1 Application
 * - Single-period dynamic fetch() (Prologue | 1936-01..1945-12 | Epilogue)
 * - 3-Column archival layout inherited from _legacy_ref/timeline_prototype_1936-06_v2.html
 * - Wikimedia Commons photo candidate switching, manual override modal, local persistence & YAML export
 * - Integrated Wiki Reader Drawer with Track A full text, sources, live ISS-xxx statuses & Track B Wiki links
 */

"use strict";

const MANIFEST_URL = "./data/manifest.json";
const LOCAL_PHOTO_STORAGE_KEY = "ww2_archive_timeline_photo_overrides_v1";
const GITHUB_BLOB_BASE = "https://github.com/G-M-Kim/WW2_DB/blob/main/";

const STATE = {
  manifest: null,
  periodOrder: [],
  periodMetaByKey: new Map(),
  periodCache: new Map(),
  currentPeriodKey: null,
  currentData: null,
  selectedYear: "1936",
  currentFilter: "ALL",
  photoCandidates: {},
  photoCandidateIndex: {},
  localPhotoOverrides: {},
  activeModalStepId: null,
  observer: null,
};

// ==================== Helpers ====================

function escapeHtml(str) {
  return String(str == null ? "" : str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function stripHtmlTags(htmlStr) {
  if (!htmlStr) return "";
  const div = document.createElement("div");
  div.innerHTML = htmlStr;
  return (div.textContent || div.innerText || "").replace(/\s+/g, " ").trim();
}

function formatSafeRichText(text) {
  const safe = escapeHtml(text || "");
  return safe.replace(/\*\*([^*\n]+?)\*\*/g, "<strong>$1</strong>");
}

function makePlaceholderSvg(dateBadge, title) {
  const safeDate = String(dateBadge || "").replace(/[<>&"]/g, "");
  const safeTitle = String(title || "").slice(0, 32).replace(/[<>&"]/g, "");
  const svg =
    `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500">` +
    `<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">` +
    `<stop offset="0%" stop-color="#1b1f27"/><stop offset="100%" stop-color="#0d0f13"/></linearGradient></defs>` +
    `<rect width="800" height="500" fill="url(#g)"/>` +
    `<rect x="28" y="28" width="744" height="444" fill="none" stroke="rgba(217,164,65,0.28)" stroke-width="2"/>` +
    `<text x="50%" y="44%" fill="rgba(255,255,255,0.16)" font-family="sans-serif" font-size="42" text-anchor="middle">${safeDate}</text>` +
    `<text x="50%" y="56%" fill="rgba(217,164,65,0.72)" font-family="sans-serif" font-size="18" text-anchor="middle">${safeTitle}</text>` +
    `</svg>`;
  return "data:image/svg+xml;charset=UTF-8," + encodeURIComponent(svg);
}

function loadLocalOverrides() {
  try {
    const raw = localStorage.getItem(LOCAL_PHOTO_STORAGE_KEY);
    if (raw) {
      const parsed = JSON.parse(raw);
      if (parsed && typeof parsed === "object") {
        STATE.localPhotoOverrides = parsed;
      }
    }
  } catch (_) {}
}

function saveLocalOverride(step) {
  if (!step || !step.step_id) return;
  STATE.localPhotoOverrides[step.step_id] = {
    date_badge: step.date_badge,
    spine_title: step.spine_title,
    status: step.media.status,
    image_url: step.media.image_url,
    source_page_url: step.media.source_page_url,
    archive_id: step.media.archive_id,
    credit: step.media.credit,
    license: step.media.license,
    caption: step.media.caption,
  };
  try {
    localStorage.setItem(LOCAL_PHOTO_STORAGE_KEY, JSON.stringify(STATE.localPhotoOverrides));
  } catch (_) {}
}

function applySavedPhotoOverrides(periodData) {
  for (const step of periodData.steps || []) {
    const ov = STATE.localPhotoOverrides[step.step_id];
    if (ov) {
      step.media = { ...step.media, ...ov };
    }
    const cands = step.media.candidates || [];
    if (cands.length > 0 && !STATE.photoCandidates[step.step_id]) {
      STATE.photoCandidates[step.step_id] = cands;
      const curIdx = cands.findIndex((c) => c.image_url === step.media.image_url);
      STATE.photoCandidateIndex[step.step_id] = curIdx >= 0 ? curIdx : 0;
    }
  }
}

// ==================== URL Deep-Link Routing ====================

function readRouteFromUrl() {
  const params = new URLSearchParams(window.location.search);
  const period = (params.get("period") || "").trim();
  const eventId = (params.get("event") || "").trim();
  return { period, eventId };
}

function updateUrl(periodKey, eventId = "", push = true) {
  const url = new URL(window.location.href);
  url.searchParams.set("period", periodKey);
  if (eventId) {
    url.searchParams.set("event", eventId);
  } else {
    url.searchParams.delete("event");
  }
  if (push) {
    window.history.pushState({ periodKey, eventId }, "", url.toString());
  } else {
    window.history.replaceState({ periodKey, eventId }, "", url.toString());
  }
}

// ==================== Top Selector Rendering ====================

function renderYearAndMonthSelectors() {
  const yearTabsEl = document.getElementById("yearTabs");
  const yearSelectEl = document.getElementById("yearSelect");
  const monthPillsEl = document.getElementById("monthPills");
  const years = (STATE.manifest && STATE.manifest.years) || [];

  yearTabsEl.innerHTML = years
    .map(
      (y) =>
        `<button type="button" class="year-tab${y === STATE.selectedYear && STATE.currentPeriodKey !== "PROLOGUE" && STATE.currentPeriodKey !== "EPILOGUE" ? " active" : ""}" data-year="${y}">${y}</button>`
    )
    .join("");

  yearSelectEl.value = STATE.selectedYear;

  const months = [];
  for (let m = 1; m <= 12; m++) {
    const mm = String(m).padStart(2, "0");
    const pk = `${STATE.selectedYear}-${mm}`;
    const isActive = STATE.currentPeriodKey === pk;
    const exists = STATE.periodMetaByKey.has(pk);
    months.push(
      `<button type="button" class="month-btn${isActive ? " active" : ""}" data-period="${pk}" ${exists ? "" : "disabled"}>${mm}</button>`
    );
  }
  monthPillsEl.innerHTML = months.join("");

  // Prologue / Epilogue active states
  document.getElementById("btnPrologue").classList.toggle("active", STATE.currentPeriodKey === "PROLOGUE");
  document.getElementById("btnEpilogue").classList.toggle("active", STATE.currentPeriodKey === "EPILOGUE");

  // Prev / Next disabled states
  const idx = STATE.periodOrder.indexOf(STATE.currentPeriodKey);
  const prevKey = idx > 0 ? STATE.periodOrder[idx - 1] : null;
  const nextKey = idx >= 0 && idx + 1 < STATE.periodOrder.length ? STATE.periodOrder[idx + 1] : null;

  document.getElementById("btnPrevPeriod").disabled = !prevKey;
  document.getElementById("btnNextPeriod").disabled = !nextKey;
  document.getElementById("btnBottomPrev").disabled = !prevKey;
  document.getElementById("btnBottomNext").disabled = !nextKey;

  const prevMeta = prevKey ? STATE.periodMetaByKey.get(prevKey) : null;
  const nextMeta = nextKey ? STATE.periodMetaByKey.get(nextKey) : null;
  const curMeta = STATE.periodMetaByKey.get(STATE.currentPeriodKey);

  document.getElementById("btnBottomPrev").textContent = prevMeta ? `◀ ${prevMeta.label}` : "◀ 처음 구간";
  document.getElementById("btnBottomNext").textContent = nextMeta ? `${nextMeta.label} ▶` : "마지막 구간 ▶";
  document.getElementById("bottomPagerLabel").textContent = curMeta
    ? `${curMeta.label} (${idx + 1} / ${STATE.periodOrder.length})`
    : "";

  // Wire year tab clicks
  yearTabsEl.querySelectorAll(".year-tab").forEach((btn) => {
    btn.addEventListener("click", () => {
      const yr = btn.dataset.year;
      STATE.selectedYear = yr;
      const curMonth = STATE.currentPeriodKey && /^\d{4}-\d{2}$/.test(STATE.currentPeriodKey)
        ? STATE.currentPeriodKey.slice(5, 7)
        : "01";
      loadPeriod(`${yr}-${curMonth}`, "", true);
    });
  });

  // Wire month button clicks
  monthPillsEl.querySelectorAll(".month-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      loadPeriod(btn.dataset.period, "", true);
    });
  });
}

function updateTheaterFilterOptions(periodData) {
  const sel = document.getElementById("theaterFilter");
  const theaters = periodData.theaters || [];
  const opts = [`<option value="ALL">전구: 전체 (${periodData.stats.total_events}건)</option>`];
  for (const th of theaters) {
    opts.push(`<option value="${escapeHtml(th)}">${escapeHtml(th)}</option>`);
  }
  sel.innerHTML = opts.join("");
  if (STATE.currentFilter !== "ALL" && !theaters.includes(STATE.currentFilter)) {
    STATE.currentFilter = "ALL";
  }
  sel.value = STATE.currentFilter;
}

// ==================== Single-Period Dynamic Fetch ====================

async function loadPeriod(periodKey, focusEventId = "", pushHistory = true) {
  const meta = STATE.periodMetaByKey.get(periodKey) || STATE.periodMetaByKey.get("1936-06") || STATE.manifest.periods[0];
  if (!meta) return;

  const targetKey = meta.period_key;
  STATE.currentPeriodKey = targetKey;
  if (meta.kind === "month" && meta.year) {
    STATE.selectedYear = meta.year;
  }
  STATE.currentFilter = "ALL";

  renderYearAndMonthSelectors();
  updateUrl(targetKey, focusEventId, pushHistory);

  const root = document.getElementById("timelineRoot");
  if (!STATE.periodCache.has(targetKey)) {
    root.innerHTML = `<div class="loading-box"><b>${escapeHtml(meta.label)}</b> 타임라인 데이터를 불러오는 중…</div>`;
    try {
      const resp = await fetch(meta.file);
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      const data = await resp.json();
      applySavedPhotoOverrides(data);
      STATE.periodCache.set(targetKey, data);
    } catch (err) {
      root.innerHTML = `<div class="loading-box">데이터를 불러오지 못했습니다: ${escapeHtml(err.message)}</div>`;
      return;
    }
  } else {
    applySavedPhotoOverrides(STATE.periodCache.get(targetKey));
  }

  STATE.currentData = STATE.periodCache.get(targetKey);
  document.title = `${STATE.currentData.label} — WW2_Archive 인터랙티브 타임라인`;
  updateTheaterFilterOptions(STATE.currentData);
  renderHeroAndStepNav();
  renderTimeline(focusEventId);

  if (focusEventId) {
    focusAndOpenEvent(focusEventId);
  } else {
    window.scrollTo({ top: 0, behavior: "instant" });
  }
}

function navigateRelative(delta) {
  const idx = STATE.periodOrder.indexOf(STATE.currentPeriodKey);
  if (idx < 0) return;
  const nextIdx = idx + delta;
  if (nextIdx >= 0 && nextIdx < STATE.periodOrder.length) {
    loadPeriod(STATE.periodOrder[nextIdx], "", true);
  }
}

// ==================== Rendering Hero, Step Nav & 3-Column Timeline ====================

function renderHeroAndStepNav() {
  const data = STATE.currentData;
  if (!data) return;
  const st = data.stats || {};
  const mSum = (STATE.manifest && STATE.manifest.summary) || {};

  document.getElementById("heroKicker").textContent =
    data.kind === "prologue"
      ? "WW2_DB · PROLOGUE (1919–1935)"
      : data.kind === "epilogue"
        ? "WW2_DB · EPILOGUE (1945–)"
        : `WW2_DB · TRACK A CHRONOLOGY · ${data.period_key}`;

  document.getElementById("heroTitle").textContent = data.title || data.label;
  document.getElementById("heroDesc").innerHTML = data.summary
    ? escapeHtml(data.summary)
    : `좌측 주간 헤드라인 · 중앙 대표 아카이브 사진 및 <b>3성급 핵심 사건(기본 펼침)</b> · 우측 <b>1~2성급 사건 시간순 목록(클릭 시 펼침)</b> 구조입니다.`;

  document.getElementById("heroStats").innerHTML = `
    <span>원본 사건 <b>${st.total_events || 0}건</b> (100% 매핑)</span>
    <span>·</span>
    <span>★★★ 핵심 <b>${st.tier3 || 0}건</b></span>
    <span>·</span>
    <span>★★ 중요 <b>${st.tier2 || 0}건</b></span>
    <span>·</span>
    <span>★ 참고 <b>${st.tier1 || 0}건</b></span>
    <span>·</span>
    <span>조사 B 역링크 <b>${st.track_b_linked_events || 0}건</b></span>
    <span>·</span>
    <span>전체 아카이브 <b>${mSum.total_periods || 122}구간 · ${(mSum.total_events || 4683).toLocaleString()}사건</b></span>
  `;

  const srcPath = data.source_doc_path || `content/track_a_timeline/${data.year}/${data.doc_id}.md`;
  document.getElementById("footerSourceInfo").innerHTML =
    `WW2_Archive Project (<code>G-M-Kim/WW2_DB</code>) · 현재 정본: <code>${escapeHtml(srcPath)}</code>` +
    (data.source_digest_sha256 ? ` · SHA-256 <code>${escapeHtml(data.source_digest_sha256)}</code>` : "");

  const nav = document.getElementById("stepNav");
  nav.innerHTML = (data.steps || [])
    .map(
      (s, i) =>
        `<button type="button" class="pill${i === 0 ? " active" : ""}" data-jump="${escapeHtml(s.step_id)}">${escapeHtml(s.date_badge)}</button>`
    )
    .join("");

  nav.querySelectorAll(".pill").forEach((btn) => {
    btn.addEventListener("click", () => {
      const el = document.getElementById("step-" + btn.dataset.jump);
      if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });
}

function matchesTheater(ev, step) {
  if (STATE.currentFilter === "ALL") return true;
  const evTheaters = ev.theaters || [];
  if (evTheaters.includes(STATE.currentFilter)) return true;
  if ((ev.theater || "").includes(STATE.currentFilter)) return true;
  if ((step.canonical_theaters || []).includes(STATE.currentFilter) && evTheaters.length === 0) return true;
  return false;
}

function renderTimeline(highlightEventId = "") {
  const data = STATE.currentData;
  const root = document.getElementById("timelineRoot");
  if (!data || !data.steps) return;
  root.innerHTML = "";

  data.steps.forEach((step, idx) => {
    const filteredT3 = (step.featured_tier3 || []).filter((e) => matchesTheater(e, step));
    const filteredT12 = (step.accordion_tier12 || []).filter((e) => matchesTheater(e, step));

    const cands = STATE.photoCandidates[step.step_id] || step.media.candidates || [];
    const candIdx = STATE.photoCandidateIndex[step.step_id] ?? 0;
    const candPos = cands.length ? candIdx + 1 : 0;

    let stLabel = "수동 검수 대기";
    let stCls = "";
    if (step.media.status === "verified") {
      stLabel = "✓ 확정됨 (verified)";
      stCls = "verified";
    } else if (step.media.status === "auto_fetched") {
      stLabel = "Wikimedia 자동수집";
      stCls = "auto";
    } else if (step.media.status === "loading") {
      stLabel = "Wikimedia 검색 중…";
      stCls = "loading";
    }

    const imgSrc = step.media.image_url || makePlaceholderSvg(step.date_badge, step.spine_title);
    const creditHtml = step.media.source_page_url
      ? `<a href="${escapeHtml(step.media.source_page_url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(step.media.credit || "Wikimedia Commons")}</a> · ${escapeHtml(step.media.license || "PD/CC")}`
      : escapeHtml(step.media.caption || "상단 '사진 자동 수집'으로 Wikimedia 아카이브 사진을 채울 수 있습니다.");

    const article = document.createElement("article");
    article.className = "step" + (idx === 0 ? " is-active" : "");
    article.id = "step-" + step.step_id;
    article.dataset.stepId = step.step_id;

    article.innerHTML = `
      <!-- Column 1: Spine Title -->
      <div class="col-spine">
        <h2 class="spine-title">${escapeHtml(step.spine_title)}</h2>
        ${step.headline ? `<p class="spine-headline">${escapeHtml(step.headline)}</p>` : ""}
        <div class="spine-range">${escapeHtml(step.date_range)}</div>
        <div class="spine-theaters">
          ${(step.theaters || []).map((t) => `<span class="mini-tag">${escapeHtml(t)}</span>`).join("")}
        </div>
      </div>

      <!-- Column 2: Featured Archival Photo + Big Date + Tier-3 Expanded -->
      <div class="col-center">
        <div class="photo-frame">
          <img id="img-${escapeHtml(step.step_id)}" src="${escapeHtml(imgSrc)}" alt="${escapeHtml(step.media.caption || step.spine_title)}" loading="lazy" />
          <div class="photo-gradient"></div>
          <div class="date-badge">${escapeHtml(step.date_badge)}</div>
          <div id="status-${escapeHtml(step.step_id)}" class="photo-status-pill ${stCls}">${stLabel}</div>
        </div>

        <div class="photo-controls">
          <div class="photo-credit" id="credit-${escapeHtml(step.step_id)}" title="${escapeHtml(step.media.caption || "")}">
            📷 ${creditHtml}
          </div>
          <div class="photo-btns">
            ${
              cands.length > 1
                ? `<button class="mini-btn" type="button" data-action="prev-photo" data-step="${escapeHtml(step.step_id)}" title="이전 사진 후보">◀</button>
                   <span style="font-size:11px; color:var(--text-dim); padding:0 2px;">${candPos}/${cands.length}</span>
                   <button class="mini-btn" type="button" data-action="next-photo" data-step="${escapeHtml(step.step_id)}" title="다음 사진 후보">▶</button>`
                : ""
            }
            <button class="mini-btn warn" type="button" data-action="edit-photo" data-step="${escapeHtml(step.step_id)}">교체·수정</button>
            <button class="mini-btn ok" type="button" data-action="verify-photo" data-step="${escapeHtml(step.step_id)}">
              ${step.media.status === "verified" ? "확정됨" : "✓ 확정"}
            </button>
          </div>
        </div>

        <div class="tier3-list">
          ${
            filteredT3.length
              ? filteredT3
                  .map(
                    (ev) => `
            <div class="tier3-card${ev.event_id === highlightEventId ? " highlighted-event" : ""}" data-event-id="${escapeHtml(ev.event_id)}">
              <div class="tier3-meta">
                <span>★★★ 핵심 전환점</span>
                <span>·</span>
                <span>${escapeHtml(ev.date)}</span>
                <span>·</span>
                <span>${escapeHtml(ev.category)}</span>
                ${ev.track_b_count ? `<span class="tb-count-pill">위키 연계 ${ev.track_b_count}</span>` : ""}
              </div>
              <h3 class="tier3-title">${escapeHtml(ev.title)}</h3>
              <p class="tier3-summary">${escapeHtml(ev.summary)}</p>
              <div class="card-footer">
                <span>원본: ${escapeHtml(ev.origin_part)} ${ev.has_unverified_sources ? "· ⚠️ 보충검증 대기" : ""}</span>
                <button class="wiki-link-btn" type="button" data-open-wiki="${escapeHtml(ev.event_id)}">위키 원문 보기 →</button>
              </div>
            </div>`
                  )
                  .join("")
              : `<div style="font-size:12.5px; color:var(--text-dim); padding:10px 0;">선택한 전구(${escapeHtml(STATE.currentFilter)})에 해당하는 3성급 사건이 없습니다.</div>`
          }
        </div>
      </div>

      <!-- Column 3: Tier 1~2 Chronological White-Title Accordion -->
      <div class="col-right">
        <div class="right-header">
          <span class="right-header-title">1~2성급 사건 · 시간순 (${filteredT12.length}건)</span>
          <button class="mini-btn" type="button" data-toggle-all="${escapeHtml(step.step_id)}">모두 펼치기</button>
        </div>
        <div class="acc-list">
          ${
            filteredT12.length
              ? filteredT12
                  .map(
                    (ev) => `
            <div class="acc-item${ev.event_id === highlightEventId ? " open highlighted-event" : ""}" data-event-id="${escapeHtml(ev.event_id)}">
              <button class="acc-trigger" type="button" aria-expanded="${ev.event_id === highlightEventId ? "true" : "false"}">
                <span class="acc-title-wrap">
                  <span class="acc-stars ${ev.importance >= 2 ? "t2" : "t1"}" title="${ev.importance}성급 사건">${"★".repeat(Math.max(1, Math.min(2, ev.importance)))}</span>
                  <span class="acc-title">${escapeHtml(ev.short_title)}</span>
                </span>
                <span class="acc-icon">+</span>
              </button>
              <div class="acc-panel">
                <div class="acc-panel-inner">
                  <div class="acc-body">
                    <div class="acc-tags">
                      <span class="pill-cat">${escapeHtml(ev.category)}</span>
                      <span class="mini-tag">${escapeHtml(ev.theater)}</span>
                      ${ev.track_b_count ? `<span class="tb-count-pill">위키 연계 ${ev.track_b_count}</span>` : ""}
                      ${ev.has_unverified_sources && ev.linked_issues.length ? `<span class="pill-warn">이슈 ${ev.linked_issues.length}건</span>` : ""}
                    </div>
                    <p>${escapeHtml(ev.summary)}</p>
                    ${ev.split_note ? `<div style="font-size:11px; color:var(--text-dim); margin-bottom:8px;">※ ${escapeHtml(ev.split_note)}</div>` : ""}
                    <button class="wiki-link-btn" type="button" data-open-wiki="${escapeHtml(ev.event_id)}">위키 원문 보기 →</button>
                  </div>
                </div>
              </div>
            </div>`
                  )
                  .join("")
              : `<div style="font-size:12.5px; color:var(--text-dim); padding:10px 4px;">선택한 전구(${escapeHtml(STATE.currentFilter)})의 1~2성급 사건이 없습니다.</div>`
          }
        </div>
      </div>
    `;

    root.appendChild(article);
  });

  bindStepInteractions();
  setupScrollObserver();
  if (data.steps.length > 0) {
    updateBackdropForStep(data.steps[0].step_id);
  }
}

function bindStepInteractions() {
  document.querySelectorAll(".acc-trigger").forEach((btn) => {
    btn.addEventListener("click", () => {
      const item = btn.closest(".acc-item");
      const isOpen = item.classList.toggle("open");
      btn.setAttribute("aria-expanded", String(isOpen));
    });
  });

  document.querySelectorAll("[data-toggle-all]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const stepEl = document.getElementById("step-" + btn.dataset.toggleAll);
      if (!stepEl) return;
      const items = Array.from(stepEl.querySelectorAll(".acc-item"));
      const anyClosed = items.some((i) => !i.classList.contains("open"));
      items.forEach((i) => {
        i.classList.toggle("open", anyClosed);
        const trig = i.querySelector(".acc-trigger");
        if (trig) trig.setAttribute("aria-expanded", String(anyClosed));
      });
      btn.textContent = anyClosed ? "모두 접기" : "모두 펼치기";
    });
  });

  document.querySelectorAll("[data-open-wiki]").forEach((btn) => {
    btn.addEventListener("click", () => openWikiDrawer(btn.dataset.openWiki));
  });

  document.querySelectorAll("[data-action='prev-photo']").forEach((btn) => {
    btn.addEventListener("click", () => cyclePhotoCandidate(btn.dataset.step, -1));
  });

  document.querySelectorAll("[data-action='next-photo']").forEach((btn) => {
    btn.addEventListener("click", () => cyclePhotoCandidate(btn.dataset.step, +1));
  });

  document.querySelectorAll("[data-action='verify-photo']").forEach((btn) => {
    btn.addEventListener("click", () => {
      const step = STATE.currentData.steps.find((s) => s.step_id === btn.dataset.step);
      if (!step) return;
      step.media.status = step.media.status === "verified" ? "auto_fetched" : "verified";
      saveLocalOverride(step);
      renderTimeline();
    });
  });

  document.querySelectorAll("[data-action='edit-photo']").forEach((btn) => {
    btn.addEventListener("click", () => openPhotoModal(btn.dataset.step));
  });
}

function focusAndOpenEvent(eventId) {
  const el = document.querySelector(`[data-event-id="${CSS.escape(eventId)}"]`);
  if (el) {
    const stepEl = el.closest(".step");
    if (stepEl) {
      stepEl.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }
  openWikiDrawer(eventId);
}

// ==================== Scroll Choreography ====================

function setupScrollObserver() {
  if (STATE.observer) STATE.observer.disconnect();
  const steps = document.querySelectorAll(".step");
  STATE.observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          steps.forEach((s) => s.classList.remove("is-active"));
          entry.target.classList.add("is-active");
          const sid = entry.target.dataset.stepId;
          updateBackdropForStep(sid);
          document.querySelectorAll("#stepNav .pill").forEach((p) => {
            p.classList.toggle("active", p.dataset.jump === sid);
          });
        }
      });
    },
    { rootMargin: "-28% 0px -45% 0px", threshold: 0.05 }
  );
  steps.forEach((s) => STATE.observer.observe(s));
}

function updateBackdropForStep(stepId) {
  if (!STATE.currentData) return;
  const step = STATE.currentData.steps.find((s) => s.step_id === stepId);
  const backdrop = document.getElementById("backdrop");
  if (step && step.media.image_url) {
    backdrop.style.backgroundImage = `url("${step.media.image_url}")`;
  } else {
    backdrop.style.backgroundImage = "none";
  }
}

// ==================== Live Wikimedia Commons CORS Fetcher ====================

async function searchWikimediaCommons(query) {
  const url =
    "https://commons.wikimedia.org/w/api.php" +
    "?action=query&format=json&origin=*" +
    "&generator=search&gsrnamespace=6&gsrlimit=8" +
    "&gsrsearch=" +
    encodeURIComponent(query + " filetype:bitmap") +
    "&prop=imageinfo&iiprop=url|extmetadata|mime&iiurlwidth=1200";

  const resp = await fetch(url);
  if (!resp.ok) throw new Error("HTTP " + resp.status);
  const data = await resp.json();
  const pages = Object.values((data.query && data.query.pages) || {});

  const badWords = ["flag of", "coat of arms", "locator map", "blank map", "signature", "logo", "icon", ".svg", ".pdf", ".djvu"];
  const results = [];
  for (const p of pages) {
    const info = (p.imageinfo && p.imageinfo[0]) || null;
    if (!info) continue;
    const mime = (info.mime || "").toLowerCase();
    if (!mime.startsWith("image/") || mime.includes("svg") || mime.includes("tiff")) continue;
    const titleLower = (p.title || "").toLowerCase();
    if (badWords.some((w) => titleLower.includes(w))) continue;
    const meta = info.extmetadata || {};
    const artist = stripHtmlTags(meta.Artist && meta.Artist.value) || "Wikimedia Commons Archive";
    const license = stripHtmlTags(meta.LicenseShortName && meta.LicenseShortName.value) || "Public Domain / CC";
    const desc = stripHtmlTags(meta.ImageDescription && meta.ImageDescription.value) || p.title.replace(/^File:/, "");
    results.push({
      archive_id: p.title,
      image_url: info.thumburl || info.url,
      source_page_url: info.descriptionurl || "https://commons.wikimedia.org/wiki/" + encodeURIComponent(p.title),
      credit: artist.slice(0, 90),
      license,
      description: desc.slice(0, 140),
    });
  }
  return results;
}

async function fetchPhotosForStep(step, customQuery = null) {
  if (step.media.status === "verified" && !customQuery) return;
  step.media.status = "loading";
  const stEl = document.getElementById("status-" + step.step_id);
  if (stEl) {
    stEl.textContent = "Wikimedia 검색 중…";
    stEl.className = "photo-status-pill loading";
  }

  const queries = customQuery ? [customQuery] : step.media.search_keywords || [];
  const found = [];
  for (const q of queries) {
    try {
      const res = await searchWikimediaCommons(q);
      for (const item of res) {
        if (!found.some((f) => f.image_url === item.image_url)) found.push(item);
      }
      if (found.length >= 5) break;
    } catch (err) {
      console.warn("Wikimedia fetch failed for", q, err);
    }
  }

  if (found.length > 0) {
    STATE.photoCandidates[step.step_id] = found;
    STATE.photoCandidateIndex[step.step_id] = 0;
    applyCandidate(step, found[0]);
  } else {
    step.media.status = "pending_fetch";
  }
}

function applyCandidate(step, cand) {
  step.media.image_url = cand.image_url;
  step.media.source_page_url = cand.source_page_url;
  step.media.archive_id = cand.archive_id || cand.title || null;
  step.media.credit = cand.credit;
  step.media.license = cand.license;
  step.media.status = "auto_fetched";
  saveLocalOverride(step);
}

function cyclePhotoCandidate(stepId, delta) {
  if (!STATE.currentData) return;
  const step = STATE.currentData.steps.find((s) => s.step_id === stepId);
  const cands = STATE.photoCandidates[stepId] || (step && step.media.candidates) || [];
  if (!step || cands.length === 0) return;
  const cur = STATE.photoCandidateIndex[stepId] ?? 0;
  const next = (cur + delta + cands.length) % cands.length;
  STATE.photoCandidateIndex[stepId] = next;
  applyCandidate(step, cands[next]);
  renderTimeline();
  updateBackdropForStep(stepId);
}

async function fetchMissingPhotosForCurrentPeriod() {
  if (!STATE.currentData) return;
  const btn = document.getElementById("btnFetchPhotos");
  btn.textContent = "수집 중…";
  btn.disabled = true;
  for (const step of STATE.currentData.steps) {
    if (step.media.status === "verified") continue;
    await fetchPhotosForStep(step);
  }
  btn.textContent = "사진 자동 수집";
  btn.disabled = false;
  renderTimeline();
  const active = document.querySelector(".step.is-active");
  if (active) updateBackdropForStep(active.dataset.stepId);
}

// ==================== Wiki Reader Slide-Over Drawer ====================

function openWikiDrawer(eventId) {
  if (!STATE.currentData) return;
  const ev = (STATE.currentData.wiki_events || {})[eventId];
  if (!ev) return;

  updateUrl(STATE.currentPeriodKey, eventId, false);
  document.getElementById("drawerCode").textContent =
    `${ev.event_id} · ${ev.category} · 원본: ${ev.origin_part}`;
  document.getElementById("drawerTitle").textContent = ev.title || ev.event_id;

  const sourcesMap = STATE.currentData.wiki_sources || {};
  const srcCards = (ev.sources || [])
    .map((sid) => {
      const s = sourcesMap[sid];
      if (!s) return `<div class="source-card"><b>${escapeHtml(sid)}</b></div>`;
      return `<div class="source-card">
        <div><b>${escapeHtml(s.id)}</b> · <span style="color:var(--warn)">${escapeHtml(s.read_status || "출처 기재")}</span></div>
        <div style="color:#fff; margin-top:2px;">${escapeHtml(s.title)}</div>
        <div style="color:var(--text-dim); margin-top:2px;">${escapeHtml(s.author)} ${s.date ? `(${escapeHtml(s.date)})` : ""} ${s.identifier ? `· ${escapeHtml(s.identifier)}` : ""}</div>
      </div>`;
    })
    .join("");

  const issuesMap = STATE.currentData.issues_lookup || {};
  const issueCards = (ev.linked_issues || [])
    .map((iid) => {
      const iss = issuesMap[iid];
      if (!iss) {
        return `<div class="issue-card"><span class="issue-badge open">추적중</span><b>${escapeHtml(iid)}</b></div>`;
      }
      const stCls = iss.status === "resolved" ? "resolved" : iss.status === "hold" ? "hold" : "open";
      return `<div class="issue-card">
        <div>
          <span class="issue-badge ${stCls}">${escapeHtml(iss.raw_status || iss.status)}</span>
          <b>${escapeHtml(iss.issue_id)}</b>
          ${iss.backlog_group ? `<span style="color:var(--text-dim);"> · ${escapeHtml(iss.backlog_group)}</span>` : ""}
        </div>
        ${iss.topic ? `<div style="color:#fff; margin-top:3px;">${escapeHtml(iss.topic)}</div>` : ""}
        ${iss.method ? `<div style="color:var(--text-dim); margin-top:2px;">검증 방법: ${escapeHtml(iss.method)}</div>` : ""}
      </div>`;
    })
    .join("");

  const tbLinks = ev.track_b_links || [];
  const tbHtml = tbLinks.length
    ? `<div class="drawer-field">
         <div class="drawer-field-label">관련 조사 B 백과사전 위키 (${tbLinks.length}건)</div>
         <div class="track-b-links-grid">
           ${tbLinks
             .map(
               (r) =>
                 `<a class="track-b-chip" href="${escapeHtml(r.wiki_url)}">
                    <span>📖 ${escapeHtml(r.country_name)} · ${escapeHtml(r.category_name || r.doc_id)}</span>
                    <span style="opacity:0.7;">↗</span>
                  </a>`
             )
             .join("")}
         </div>
       </div>`
    : "";

  const ghEditUrl = ev.source_md_path ? `${GITHUB_BLOB_BASE}${ev.source_md_path}` : "";

  const sections = [];
  if (ev.date_region) {
    sections.push(`<div class="drawer-field"><div class="drawer-field-label">날짜·지역</div><div class="drawer-field-text">${formatSafeRichText(ev.date_region)}</div></div>`);
  }
  if (ev.background) {
    sections.push(`<div class="drawer-field"><div class="drawer-field-label">배경 및 원인</div><div class="drawer-field-text">${formatSafeRichText(ev.background)}</div></div>`);
  }
  if (ev.development) {
    sections.push(`<div class="drawer-field"><div class="drawer-field-label">전개 및 세부 서술</div><div class="drawer-field-text">${formatSafeRichText(ev.development)}</div></div>`);
  }
  if (ev.result) {
    sections.push(`<div class="drawer-field"><div class="drawer-field-label">결과</div><div class="drawer-field-text">${formatSafeRichText(ev.result)}</div></div>`);
  }
  if (ev.actors) {
    sections.push(`<div class="drawer-field"><div class="drawer-field-label">관련 주체·지휘관</div><div class="drawer-field-text">${formatSafeRichText(ev.actors)}</div></div>`);
  }
  if (ev.military_details) {
    sections.push(`<div class="drawer-field"><div class="drawer-field-label">군사 사건 기재 요소</div><div class="drawer-field-text">${formatSafeRichText(ev.military_details)}</div></div>`);
  }
  if (tbHtml) {
    sections.push(tbHtml);
  }
  if (srcCards) {
    sections.push(`<div class="drawer-field"><div class="drawer-field-label">출처 및 사료 검증 (${(ev.sources || []).length}건)</div>${srcCards}</div>`);
  }
  sections.push(`
    <div class="drawer-field">
      <div class="drawer-field-label">연결 이슈 장부 (ISS-xxx · ${(ev.linked_issues || []).length}건)</div>
      ${issueCards || `<div style="font-size:12px; color:var(--text-dim);">연결된 미해결 이슈 없음</div>`}
      ${
        ghEditUrl
          ? `<div style="margin-top:10px;">
               <a class="btn btn-accent" href="${escapeHtml(ghEditUrl)}" target="_blank" rel="noopener noreferrer">
                 GitHub 정본 마크다운 열기 (${escapeHtml(ev.doc_id)}.md) ↗
               </a>
             </div>`
          : ""
      }
    </div>
  `);

  document.getElementById("drawerBody").innerHTML = sections.join("");
  document.getElementById("drawerOverlay").classList.add("open");
  document.getElementById("wikiDrawer").classList.add("open");
  document.getElementById("wikiDrawer").setAttribute("aria-hidden", "false");
}

function closeOverlays() {
  document.getElementById("drawerOverlay").classList.remove("open");
  document.getElementById("wikiDrawer").classList.remove("open");
  document.getElementById("wikiDrawer").setAttribute("aria-hidden", "true");
  document.getElementById("photoModal").classList.remove("open");
  STATE.activeModalStepId = null;
  if (STATE.currentPeriodKey) {
    updateUrl(STATE.currentPeriodKey, "", false);
  }
}

// ==================== Photo Override Modal & YAML Export ====================

function openPhotoModal(stepId) {
  if (!STATE.currentData) return;
  const step = STATE.currentData.steps.find((s) => s.step_id === stepId);
  if (!step) return;
  STATE.activeModalStepId = stepId;
  document.getElementById("photoModalStepLabel").textContent = `${step.date_badge} — ${step.spine_title}`;
  document.getElementById("inputPhotoUrl").value = step.media.image_url || "";
  document.getElementById("inputPhotoSource").value = step.media.source_page_url || "";
  document.getElementById("inputPhotoCredit").value = step.media.credit || "";
  document.getElementById("inputPhotoCaption").value = step.media.caption || "";
  document.getElementById("inputCustomSearch").value =
    (step.media.search_keywords && step.media.search_keywords[0]) || "";
  document.getElementById("drawerOverlay").classList.add("open");
  document.getElementById("photoModal").classList.add("open");
}

function downloadTextFile(filename, content, mime) {
  const blob = new Blob([content], { type: mime });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = filename;
  a.click();
  URL.revokeObjectURL(a.href);
}

function exportPhotosYaml() {
  if (!STATE.currentData) return;
  const lines = [
    `# media/timeline_photos_${STATE.currentPeriodKey}.yaml (인터랙티브 타임라인에서 내보냄)`,
    "# status: verified 항목을 media/timeline_photos.yaml에 반영하면 자동 수집 시 영구 보존됩니다.",
    "",
  ];
  for (const s of STATE.currentData.steps || []) {
    const m = s.media;
    lines.push(`${s.step_id}:`);
    lines.push(`  date_badge: ${JSON.stringify(s.date_badge)}`);
    lines.push(`  spine_title: ${JSON.stringify(s.spine_title)}`);
    lines.push(`  status: ${JSON.stringify(m.status)}`);
    lines.push(`  image_url: ${m.image_url ? JSON.stringify(m.image_url) : "null"}`);
    lines.push(`  source_page_url: ${m.source_page_url ? JSON.stringify(m.source_page_url) : "null"}`);
    lines.push(`  archive_id: ${m.archive_id ? JSON.stringify(m.archive_id) : "null"}`);
    lines.push(`  credit: ${m.credit ? JSON.stringify(m.credit) : "null"}`);
    lines.push(`  license: ${m.license ? JSON.stringify(m.license) : "null"}`);
    lines.push(`  caption: ${JSON.stringify(m.caption || "")}`);
    lines.push("");
  }
  downloadTextFile(`timeline_photos_${STATE.currentPeriodKey}.yaml`, lines.join("\n"), "text/yaml;charset=utf-8");
}

// ==================== Boot & Global Event Wiring ====================

function bindGlobalEvents() {
  document.getElementById("btnPrologue").addEventListener("click", () => loadPeriod("PROLOGUE", "", true));
  document.getElementById("btnEpilogue").addEventListener("click", () => loadPeriod("EPILOGUE", "", true));
  document.getElementById("btnPrevPeriod").addEventListener("click", () => navigateRelative(-1));
  document.getElementById("btnNextPeriod").addEventListener("click", () => navigateRelative(+1));
  document.getElementById("btnBottomPrev").addEventListener("click", () => navigateRelative(-1));
  document.getElementById("btnBottomNext").addEventListener("click", () => navigateRelative(+1));

  document.getElementById("yearSelect").addEventListener("change", (e) => {
    STATE.selectedYear = e.target.value;
    const curMonth =
      STATE.currentPeriodKey && /^\d{4}-\d{2}$/.test(STATE.currentPeriodKey)
        ? STATE.currentPeriodKey.slice(5, 7)
        : "01";
    loadPeriod(`${STATE.selectedYear}-${curMonth}`, "", true);
  });

  document.getElementById("theaterFilter").addEventListener("change", (e) => {
    STATE.currentFilter = e.target.value;
    renderTimeline();
  });

  document.getElementById("btnFetchPhotos").addEventListener("click", fetchMissingPhotosForCurrentPeriod);
  document.getElementById("btnExportYaml").addEventListener("click", exportPhotosYaml);
  document.getElementById("btnExportJson").addEventListener("click", () => {
    if (!STATE.currentData) return;
    downloadTextFile(
      `timeline_${STATE.currentPeriodKey}.json`,
      JSON.stringify(STATE.currentData, null, 2),
      "application/json;charset=utf-8"
    );
  });

  document.getElementById("btnCloseDrawer").addEventListener("click", closeOverlays);
  document.getElementById("drawerOverlay").addEventListener("click", closeOverlays);
  document.getElementById("btnCancelPhotoModal").addEventListener("click", closeOverlays);

  document.getElementById("btnSavePhotoModal").addEventListener("click", () => {
    if (!STATE.currentData) return;
    const step = STATE.currentData.steps.find((s) => s.step_id === STATE.activeModalStepId);
    if (!step) return;
    step.media.image_url = document.getElementById("inputPhotoUrl").value.trim() || null;
    step.media.source_page_url = document.getElementById("inputPhotoSource").value.trim() || null;
    step.media.credit = document.getElementById("inputPhotoCredit").value.trim() || null;
    step.media.caption = document.getElementById("inputPhotoCaption").value.trim() || step.media.caption;
    step.media.status = step.media.image_url ? "verified" : "pending_fetch";
    saveLocalOverride(step);
    const sid = step.step_id;
    closeOverlays();
    renderTimeline();
    updateBackdropForStep(sid);
  });

  document.getElementById("btnReSearchSingle").addEventListener("click", async () => {
    if (!STATE.currentData) return;
    const step = STATE.currentData.steps.find((s) => s.step_id === STATE.activeModalStepId);
    const q = document.getElementById("inputCustomSearch").value.trim();
    if (!step || !q) return;
    const btn = document.getElementById("btnReSearchSingle");
    btn.textContent = "검색 중…";
    btn.disabled = true;
    await fetchPhotosForStep(step, q);
    btn.textContent = "즉시 재검색";
    btn.disabled = false;
    document.getElementById("inputPhotoUrl").value = step.media.image_url || "";
    document.getElementById("inputPhotoSource").value = step.media.source_page_url || "";
    document.getElementById("inputPhotoCredit").value = step.media.credit || "";
    renderTimeline();
    updateBackdropForStep(step.step_id);
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeOverlays();
  });

  window.addEventListener("popstate", () => {
    const { period, eventId } = readRouteFromUrl();
    if (period && STATE.periodMetaByKey.has(period)) {
      loadPeriod(period, eventId, false);
    }
  });
}

async function init() {
  loadLocalOverrides();
  bindGlobalEvents();

  try {
    const resp = await fetch(MANIFEST_URL);
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    STATE.manifest = await resp.json();
    STATE.periodOrder = (STATE.manifest.periods || []).map((p) => p.period_key);
    for (const p of STATE.manifest.periods || []) {
      STATE.periodMetaByKey.set(p.period_key, p);
    }
  } catch (err) {
    document.getElementById("timelineRoot").innerHTML =
      `<div class="loading-box">타임라인 매니페스트를 불러오지 못했습니다: ${escapeHtml(err.message)}</div>`;
    return;
  }

  const { period, eventId } = readRouteFromUrl();
  const initialPeriod =
    period && STATE.periodMetaByKey.has(period)
      ? period
      : STATE.manifest.default_period || STATE.periodOrder[0];

  await loadPeriod(initialPeriod, eventId, false);
}

init();
