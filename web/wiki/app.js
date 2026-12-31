// WW2_Archive Wiki v1 — Vanilla ES Module SPA
// - Local bundled marked.min.js + strict DOM XSS sanitizer (preserves <a id="..."> anchors)
// - Wide spec table auto-wrapping (.table-scroll-wrap + sticky thead)
// - Internal [참조: CC_NN-slug] cross-reference auto-linking
// - Right-side H2~H3 TOC + collapsible bottom 3 verification cards
// - Lightweight index + lazy Markdown fetch() + URL deep-link routing (?doc=...#anchor)
// - Archive photo gallery (entity_photos.json), verified supplements, Track A backlinks slot
// - Archival Dark Mode (#0e1013 + #d9a441) <-> Light Reading Mode toggle

const DATA_BASE = "./data";
const CONTENT_BASE = "./content/track_b_countries";

const COUNTRIES = [
  { slug: "global", code: "GL", name: "통합 총람" },
  { slug: "germany", code: "DE", name: "독일" },
  { slug: "france", code: "FR", name: "프랑스" },
  { slug: "united-kingdom", code: "GB", name: "영국" },
  { slug: "united-states", code: "US", name: "미국" },
  { slug: "japan", code: "JP", name: "일본" },
  { slug: "italy", code: "IT", name: "이탈리아" },
  { slug: "soviet-union", code: "SU", name: "소련" },
  { slug: "other-countries", code: "OT", name: "기타 주요국" },
];

const COUNTRY_CODE_TO_SLUG = Object.fromEntries(COUNTRIES.map((c) => [c.code, c.slug]));

const CATEGORY_GROUPS = {
  all: () => true,
  equipment: (n) => n >= 1 && n <= 6,
  people_media: (n) => n >= 7 && n <= 10,
  society_geo: (n) => n >= 11 && n <= 15,
  facilities: (n) => n >= 16 && n <= 19,
  doctrine: (n) => n >= 20 && n <= 22,
  espionage: (n) => n === 23,
};

const ALLOWED_TAGS = new Set([
  "H1", "H2", "H3", "H4", "H5", "H6",
  "P", "BR", "HR", "BLOCKQUOTE", "PRE", "CODE",
  "STRONG", "B", "EM", "I", "DEL", "S", "SUP", "SUB", "MARK",
  "UL", "OL", "LI",
  "TABLE", "THEAD", "TBODY", "TFOOT", "TR", "TH", "TD",
  "A", "SPAN", "DIV", "DETAILS", "SUMMARY",
]);

const FORBIDDEN_TAGS = new Set([
  "SCRIPT", "IFRAME", "OBJECT", "EMBED", "STYLE", "LINK", "META", "FORM", "INPUT", "TEXTAREA", "SVG",
]);

const STATE = {
  index: null,
  photos: { summary: {}, by_doc: {}, by_entity: {} },
  supplements: { total_supplements: 0, by_target: {} },
  backlinks: { a_to_b: {}, b_to_a: {}, b_to_b: {} },
  docByPath: new Map(), // "germany/01-tanks" -> doc meta
  docById: new Map(),   // "DE_01-tanks" -> doc meta
  mdCache: new Map(),   // "germany/01-tanks.md" -> raw markdown text
  activeDocPath: null,  // "germany/01-tanks"
  activeGroup: "all",
  activeCountry: "",
};

// ==================== Helpers ====================

function normalizeQuery(str) {
  return String(str || "").toLowerCase().replace(/\s+/g, " ").trim();
}

function escapeHtml(str) {
  return String(str || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function stripMdExt(path) {
  return String(path || "").replace(/\.md$/i, "").replace(/^\/+/, "");
}

function resolveDocRefToPath(refToken) {
  const clean = String(refToken || "").trim();
  const byId = STATE.docById.get(clean.toUpperCase()) || STATE.docById.get(clean);
  if (byId) return stripMdExt(byId.github_path);

  const m = clean.match(/^([A-Z]{2})_(\d{2}-[a-z0-9\-]+)$/i);
  if (m) {
    const cSlug = COUNTRY_CODE_TO_SLUG[m[1].toUpperCase()];
    if (cSlug) {
      const candidate = `${cSlug}/${m[2].toLowerCase()}`;
      if (STATE.docByPath.has(candidate)) return candidate;
    }
  }
  return null;
}

// ==================== Theme Management ====================

function applyTheme(theme) {
  const t = theme === "light" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", t);
  try {
    localStorage.setItem("ww2_wiki_theme", t);
  } catch (_) {}
  const icon = document.getElementById("themeIcon");
  const lbl = document.getElementById("themeLabel");
  if (icon && lbl) {
    if (t === "dark") {
      icon.textContent = "☀";
      lbl.textContent = "라이트 모드";
    } else {
      icon.textContent = "☾";
      lbl.textContent = "다크 모드";
    }
  }
}

function initTheme() {
  let saved = "dark";
  try {
    const v = localStorage.getItem("ww2_wiki_theme");
    if (v === "light" || v === "dark") saved = v;
  } catch (_) {}
  applyTheme(saved);
  document.getElementById("themeToggleBtn").addEventListener("click", () => {
    const cur = document.documentElement.getAttribute("data-theme");
    applyTheme(cur === "dark" ? "light" : "dark");
  });
}

// ==================== Marked.js + Safe Sanitizer ====================

function preprocessInternalRefs(mdBody) {
  // 1) Replace relative links like [germany/23-espionage-agents.md](./germany/23-espionage-agents.md)
  let out = mdBody.replace(/\[([^\]]+)\]\(\.\/([a-z\-]+\/\d{2}-[a-z0-9\-]+)\.md\)/gi, (full, label, target) => {
    const cleanTarget = target.toLowerCase();
    if (!STATE.docByPath.has(cleanTarget)) return full;
    return `<a class="internal-ref" href="?doc=${encodeURIComponent(cleanTarget)}" data-doc-path="${escapeHtml(cleanTarget)}">↗ ${escapeHtml(label)}</a>`;
  });
  // 2) Replace any CC_NN-slug reference inside [참조: ...] with clickable internal wiki links
  return out.replace(/\[참조:\s*([^\]]+)\]/g, (fullMatch, inner) => {
    let anyLinked = false;
    const rebuilt = inner.replace(/\b([A-Z]{2}_\d{2}-[a-z0-9\-]+)\b/gi, (tok) => {
      const targetPath = resolveDocRefToPath(tok);
      if (!targetPath) return tok;
      anyLinked = true;
      return `<a class="internal-ref" href="?doc=${encodeURIComponent(targetPath)}" data-doc-path="${escapeHtml(targetPath)}">↗ ${escapeHtml(tok)}</a>`;
    });
    return anyLinked ? rebuilt : fullMatch;
  });
}

function stripYamlFrontmatter(rawMd) {
  const normalized = (rawMd || "").replace(/\r\n/g, "\n");
  if (normalized.startsWith("---\n")) {
    const endIdx = normalized.indexOf("\n---\n", 4);
    if (endIdx !== -1) {
      return normalized.slice(endIdx + 5);
    }
  }
  return normalized;
}

function sanitizeNodeTree(rootEl) {
  const walker = document.createTreeWalker(rootEl, NodeFilter.SHOW_ELEMENT);
  const toRemove = [];
  const toUnwrap = [];

  let node = walker.nextNode();
  while (node) {
    const tag = node.tagName.toUpperCase();
    if (FORBIDDEN_TAGS.has(tag)) {
      toRemove.push(node);
    } else if (!ALLOWED_TAGS.has(tag)) {
      toUnwrap.push(node);
    } else {
      // Sanitize attributes
      for (const attr of Array.from(node.attributes)) {
        const name = attr.name.toLowerCase();
        const val = attr.value || "";
        if (name.startsWith("on")) {
          node.removeAttribute(attr.name);
          continue;
        }
        if (name === "id") {
          if (!/^[A-Za-z0-9_\-가-힣]+$/.test(val)) {
            node.removeAttribute(attr.name);
          }
          continue;
        }
        if (name === "href") {
          const safeHref =
            val.startsWith("https://") ||
            val.startsWith("http://") ||
            val.startsWith("?doc=") ||
            val.startsWith("#");
          if (!safeHref) {
            node.removeAttribute(attr.name);
          } else if (val.startsWith("http://") || val.startsWith("https://")) {
            node.setAttribute("target", "_blank");
            node.setAttribute("rel", "noopener noreferrer");
          }
          continue;
        }
        if (name === "class") {
          if (val !== "internal-ref") node.removeAttribute(attr.name);
          continue;
        }
        if (name === "data-doc-path") {
          if (!/^[a-z0-9\-]+(?:\/[a-z0-9\-]+)?$/.test(val)) {
            node.removeAttribute(attr.name);
          }
          continue;
        }
        if (name === "align" || name === "colspan" || name === "rowspan" || name === "title") {
          continue;
        }
        node.removeAttribute(attr.name);
      }
    }
    node = walker.nextNode();
  }

  for (const el of toRemove) el.remove();
  for (const el of toUnwrap) {
    if (!el.parentNode) continue;
    while (el.firstChild) el.parentNode.insertBefore(el.firstChild, el);
    el.remove();
  }
}

function escapeSingleTildes(mdBody) {
  // Prevent GFM single-tilde strikethrough on Korean date/number ranges (e.g. "2025~2026년 사이 5~8월")
  // while preserving double-tilde ~~strikethrough~~ and ~~~ fenced code blocks.
  return mdBody.replace(/(?<!~)~(?!~)/g, "&#126;");
}

function renderSafeMarkdownToFragment(rawMd, enableRefLinking = true) {
  const bodyMd = stripYamlFrontmatter(rawMd);
  const withRefs = enableRefLinking ? preprocessInternalRefs(bodyMd) : bodyMd;
  const prepared = escapeSingleTildes(withRefs);
  const html = window.marked
    ? window.marked.parse(prepared, { gfm: true, breaks: false })
    : `<pre>${escapeHtml(prepared)}</pre>`;

  const template = document.createElement("template");
  template.innerHTML = html;
  sanitizeNodeTree(template.content);

  // Wrap every wide table in .table-scroll-wrap
  for (const tbl of Array.from(template.content.querySelectorAll("table"))) {
    const wrap = document.createElement("div");
    wrap.className = "table-scroll-wrap";
    tbl.parentNode.insertBefore(wrap, tbl);
    wrap.appendChild(tbl);
  }
  return template.content;
}

// ==================== Verification Block Collapsible Upgrade ====================

const EMPTY_BODY_VERIFY_HEADING_RE =
  /^(?:\d+(?:\.\d+)?\.?\s*)?\[?\s*(?:공통\s*하단\s*검증\s*블록|출처\s*및\s*사료\s*검증|수치[·.\s/]*사료\s*불일치\s*분석|미해결\s*과제\s*및\s*검증\s*필요\s*항목)\s*\]?(?:\s*\([^\)]*\))?$/;

function removeEmptyBodyVerificationHeadings(articleEl) {
  // Hide empty duplicate verification headings in the main body (wiki display only;
  // full consolidated verification data lives in the bottom collapsible #verification-blocks).
  const headings = Array.from(articleEl.querySelectorAll("h2, h3, h4")).filter(
    (h) => !h.closest("#verification-blocks")
  );
  for (const h of headings) {
    const txt = (h.textContent || "").trim();
    if (!EMPTY_BODY_VERIFY_HEADING_RE.test(txt)) continue;

    // Check if there is any non-empty content before the next heading / hr / verification block
    let next = h.nextElementSibling;
    while (next && next.tagName === "P" && !next.textContent.trim()) {
      next = next.nextElementSibling;
    }
    const isEmptySection =
      !next ||
      /^H[1-6]$/.test(next.tagName) ||
      next.tagName === "HR" ||
      next.id === "verification-blocks";

    if (isEmptySection) {
      // Also remove immediately preceding empty <a id="..."></a> anchor (or <p><a id="..."></a></p>)
      const prev = h.previousElementSibling;
      if (prev) {
        if (prev.tagName === "A" && prev.id && !prev.textContent.trim()) {
          prev.remove();
        } else if (prev.tagName === "P" && !prev.textContent.trim() && prev.querySelector("a[id]")) {
          prev.remove();
        }
      }
      h.remove();
    }
  }
}

function transformVerificationBlocks(articleEl) {
  const h2List = Array.from(articleEl.querySelectorAll("h2"));
  const verifyH2 = h2List.find((h) => h.textContent.includes("공통 하단 검증 블록"));
  if (!verifyH2) return;

  const wrapper = document.createElement("section");
  wrapper.className = "verify-wrapper";
  wrapper.id = "verification-blocks";

  const titleEl = document.createElement("h2");
  titleEl.className = "verify-wrapper-title";
  titleEl.textContent = verifyH2.textContent.trim();
  wrapper.appendChild(titleEl);

  // Collect all sibling nodes after verifyH2
  const trailingNodes = [];
  let cur = verifyH2.nextSibling;
  while (cur) {
    const next = cur.nextSibling;
    trailingNodes.push(cur);
    cur = next;
  }

  // Remove preceding <hr> right before verifyH2 if present
  if (verifyH2.previousElementSibling && verifyH2.previousElementSibling.tagName === "HR") {
    verifyH2.previousElementSibling.remove();
  }
  verifyH2.remove();

  // Split trailingNodes by H3 subsections
  const groups = [];
  let activeGroup = null;
  for (const node of trailingNodes) {
    if (node.nodeType === Node.ELEMENT_NODE && node.tagName === "H3") {
      activeGroup = { heading: node.textContent.trim(), nodes: [] };
      groups.push(activeGroup);
    } else if (activeGroup) {
      activeGroup.nodes.push(node);
    }
  }

  for (const grp of groups) {
    const details = document.createElement("details");
    details.className = "verify-card";
    const body = document.createElement("div");
    body.className = "verify-card-body";
    for (const n of grp.nodes) body.appendChild(n);

    // Count items for summary badge
    const trCount = body.querySelectorAll("tbody tr").length;
    const liCount = body.querySelectorAll("li").length;
    const pCount = body.querySelectorAll("p").length;
    const count = trCount || liCount || pCount;
    const cleanTitle = grp.heading.replace(/^\[|\]$/g, "");
    const badgeCls = cleanTitle.includes("미해결")
      ? "badge-warn"
      : cleanTitle.includes("불일치")
      ? "badge-gold"
      : "badge-ok";

    const summary = document.createElement("summary");
    summary.innerHTML = `
      <span>${escapeHtml(cleanTitle)}</span>
      <span class="badge ${badgeCls}">${count}건 · 펼치기</span>
    `;
    details.addEventListener("toggle", () => {
      const b = summary.querySelector(".badge");
      if (b) b.textContent = `${count}건 · ${details.open ? "접기" : "펼치기"}`;
    });

    details.appendChild(summary);
    details.appendChild(body);
    wrapper.appendChild(details);
  }

  articleEl.appendChild(wrapper);
}

// ==================== Right Sidebar TOC ====================

function buildRightToc(articleEl, docPath) {
  const tocList = document.getElementById("tocList");
  tocList.innerHTML = "";
  const headings = Array.from(articleEl.querySelectorAll("h2, h3")).filter(
    (h) => !h.closest(".verify-card")
  );

  let autoIdx = 0;
  const items = [];
  for (const h of headings) {
    let targetId = h.id;
    // Check preceding <a id="..."></a> anchor injected by Stage B2 (directly or wrapped in empty <p>)
    const prev = h.previousElementSibling;
    if (!targetId && prev) {
      if (prev.tagName === "A" && prev.id) {
        targetId = prev.id;
      } else if (prev.tagName === "P" && !prev.textContent.trim()) {
        const innerAnchor = prev.querySelector("a[id]");
        if (innerAnchor) targetId = innerAnchor.id;
      }
    }
    if (!targetId && h.closest(".verify-wrapper")) {
      targetId = "verification-blocks";
    }
    if (!targetId) {
      autoIdx += 1;
      targetId = `sec-${autoIdx}`;
      h.id = targetId;
    }
    const isH3 = h.tagName === "H3";
    const link = document.createElement("a");
    link.className = `toc-link ${isH3 ? "toc-h3" : "toc-h2"}`;
    link.href = `?doc=${encodeURIComponent(docPath)}#${encodeURIComponent(targetId)}`;
    link.textContent = h.textContent.trim();
    link.addEventListener("click", (ev) => {
      ev.preventDefault();
      updateUrl(docPath, targetId, true);
      scrollToAnchor(targetId);
      setActiveToc(link);
    });
    tocList.appendChild(link);
    items.push({ link, targetId });
  }

  if (items.length === 0) {
    tocList.innerHTML = `<span class="card-meta" style="font-size:0.78rem;color:var(--muted);">표시할 목차가 없습니다.</span>`;
  }
}

function setActiveToc(activeLink) {
  document.querySelectorAll(".toc-link.active").forEach((el) => el.classList.remove("active"));
  if (activeLink) activeLink.classList.add("active");
}

function scrollToAnchor(anchorId) {
  if (!anchorId) return false;
  const decoded = decodeURIComponent(anchorId);
  const el = document.getElementById(decoded);
  if (!el) return false;
  el.scrollIntoView({ behavior: "smooth", block: "start" });
  const highlightTarget = el.tagName === "A" && el.nextElementSibling ? el.nextElementSibling : el;
  highlightTarget.classList.remove("anchor-highlight");
  void highlightTarget.offsetWidth;
  highlightTarget.classList.add("anchor-highlight");
  return true;
}

// ==================== Photo Gallery, Supplements & Backlinks ====================

function renderSupplements(doc) {
  const sec = document.getElementById("supplementSection");
  const fromFile = [
    ...(STATE.supplements.by_target[doc.doc_id] || []),
    ...(STATE.supplements.by_target[doc.github_path] || []),
  ];
  const fromIdx = doc.supplements || [];
  const seen = new Set();
  const merged = [];
  for (const s of [...fromFile, ...fromIdx]) {
    const key = s.supplement_file || s.issue_id;
    if (!seen.has(key)) {
      seen.add(key);
      merged.push(s);
    }
  }

  if (!merged.length) {
    sec.classList.add("hidden");
    sec.innerHTML = "";
    return;
  }

  sec.classList.remove("hidden");
  sec.innerHTML = `<h3>✓ 검증 완료 보충 사료 (${merged.length}건)</h3>`;
  for (const s of merged) {
    const item = document.createElement("div");
    item.className = "supplement-item";
    item.innerHTML = `
      <div style="display:flex;flex-wrap:wrap;gap:0.4rem;align-items:center;margin-bottom:0.35rem;">
        <span class="badge badge-ok">${escapeHtml(s.issue_id || "VERIFIED")}</span>
        <strong>${escapeHtml(s.title || s.supplement_file)}</strong>
        ${s.verified_at ? `<span class="badge">검증일 ${escapeHtml(s.verified_at)}</span>` : ""}
      </div>
    `;
    const frag = renderSafeMarkdownToFragment(s.body_markdown || "", true);
    item.appendChild(frag);
    sec.appendChild(item);
  }
}

function renderPhotoGallery(doc) {
  const sec = document.getElementById("photoGallerySection");
  const photos = (STATE.photos.by_doc && STATE.photos.by_doc[doc.doc_id]) || [];
  if (!photos.length) {
    sec.classList.add("hidden");
    sec.innerHTML = "";
    return;
  }

  const verifiedCount = photos.filter((p) => p.status === "verified").length;
  const autoCount = photos.length - verifiedCount;
  const displayLimit = 24;
  const shown = photos.slice(0, displayLimit);

  sec.classList.remove("hidden");
  sec.innerHTML = `
    <details class="gallery-details" open>
      <summary>
        <span>아카이브 사진 갤러리 (${photos.length}건${photos.length > displayLimit ? ` 중 상위 ${displayLimit}건` : ""})</span>
        <span>
          ${verifiedCount ? `<span class="badge badge-ok">확정 ${verifiedCount}</span>` : ""}
          ${autoCount ? `<span class="badge badge-gold">자동수집 ${autoCount}</span>` : ""}
        </span>
      </summary>
      <div class="gallery-grid">
        ${shown
          .map((p) => {
            const stBadge =
              p.status === "verified"
                ? `<span class="badge badge-ok">확정 verified</span>`
                : `<span class="badge badge-gold">자동수집</span>`;
            const srcLink = p.source_page_url
              ? `<a href="${escapeHtml(p.source_page_url)}" target="_blank" rel="noopener noreferrer">Wikimedia 출처 ↗</a>`
              : "";
            return `
              <figure class="photo-card" style="margin:0;">
                <a href="${escapeHtml(p.source_page_url || p.image_url)}" target="_blank" rel="noopener noreferrer">
                  <img src="${escapeHtml(p.image_url)}" alt="${escapeHtml(p.caption || p.name)}" loading="lazy" />
                </a>
                <figcaption class="photo-card-body">
                  <div class="photo-card-title">${escapeHtml(p.name || p.caption)}</div>
                  ${p.native_name ? `<div class="photo-card-meta">${escapeHtml(p.native_name)}</div>` : ""}
                  <div style="display:flex;flex-wrap:wrap;gap:0.25rem;align-items:center;">
                    ${stBadge}
                    <span class="badge">${escapeHtml(p.license || "PD/CC")}</span>
                  </div>
                  <div class="photo-card-meta">${escapeHtml(p.credit || "")} ${srcLink}</div>
                </figcaption>
              </figure>`;
          })
          .join("")}
      </div>
    </details>
  `;
}

function renderBacklinks(doc) {
  const sec = document.getElementById("backlinksSection");
  const events = (STATE.backlinks.b_to_a && STATE.backlinks.b_to_a[doc.doc_id]) || [];
  if (!events.length) {
    sec.classList.add("hidden");
    sec.innerHTML = "";
    return;
  }

  const limit = 15;
  const renderItems = (list) =>
    list
      .map((ev) => {
        const periodKey = ev.period_key || ev.track_a_doc || "1936-06";
        const href = ev.timeline_url || `./timeline/index.html?period=${encodeURIComponent(periodKey)}&event=${encodeURIComponent(ev.event_id || "")}`;
        return `
        <a class="backlink-item" href="${escapeHtml(href)}" style="text-decoration:none;color:inherit;display:flex;align-items:center;gap:0.45rem;flex-wrap:wrap;">
          <span class="badge badge-gold">${escapeHtml(ev.date || ev.track_a_doc)}</span>
          <strong style="flex:1;min-width:180px;">${escapeHtml(ev.title || ev.event_id)}</strong>
          <span class="badge">${escapeHtml(ev.track_a_doc || "")} ↗</span>
        </a>`;
      })
      .join("");

  const visible = events.slice(0, limit);
  const overflow = events.slice(limit);

  sec.classList.remove("hidden");
  sec.innerHTML = `
    <h3>관련 연표 사건 · 조사 A 타임라인 (${events.length}건)</h3>
    <div class="backlink-list">
      ${renderItems(visible)}
    </div>
    ${
      overflow.length
        ? `<details style="margin-top:0.6rem;">
             <summary style="cursor:pointer;font-size:0.85rem;color:var(--accent);">나머지 ${overflow.length}건 더 보기</summary>
             <div class="backlink-list" style="margin-top:0.5rem;">${renderItems(overflow)}</div>
           </details>`
        : ""
    }
  `;
}

// ==================== URL Deep-Link Routing ====================

function readRouteFromUrl() {
  const params = new URLSearchParams(window.location.search);
  const rawDoc = params.get("doc");
  const docPath = rawDoc ? stripMdExt(rawDoc) : null;
  const anchor = window.location.hash ? decodeURIComponent(window.location.hash.slice(1)) : "";
  return { docPath, anchor };
}

function updateUrl(docPath, anchor = "", push = true) {
  const url = new URL(window.location.href);
  url.searchParams.set("doc", stripMdExt(docPath));
  url.hash = anchor ? `#${anchor}` : "";
  if (push) {
    window.history.pushState({ docPath: stripMdExt(docPath), anchor }, "", url.toString());
  } else {
    window.history.replaceState({ docPath: stripMdExt(docPath), anchor }, "", url.toString());
  }
}

// ==================== Document Loading (Lazy fetch) ====================

async function openDocument(docPathOrId, anchor = "", pushHistory = true) {
  const cleanPath = stripMdExt(docPathOrId);
  const doc = STATE.docByPath.get(cleanPath) || STATE.docById.get(docPathOrId);
  if (!doc) return;

  const canonicalPath = stripMdExt(doc.github_path);
  STATE.activeDocPath = canonicalPath;
  updateUrl(canonicalPath, anchor, pushHistory);
  closeMobileSidebar();

  // Highlight active doc in left explorer
  document.querySelectorAll(".nav-doc-btn.active").forEach((el) => el.classList.remove("active"));
  const activeBtn = document.querySelector(`.nav-doc-btn[data-doc-path="${CSS.escape(canonicalPath)}"]`);
  if (activeBtn) activeBtn.classList.add("active");

  // Render header
  const headerEl = document.getElementById("docHeader");
  const overviewPill =
    doc.category_no === "23" && canonicalPath !== "espionage-overview" && STATE.docByPath.has("espionage-overview")
      ? `<a class="internal-ref" href="?doc=espionage-overview" data-doc-path="espionage-overview">↗ 첩보 요원 전체 총람 (8개국 64명)</a>`
      : "";
  headerEl.innerHTML = `
    <div class="doc-breadcrumb">
      <span>${escapeHtml(doc.country_name)} (${escapeHtml(doc.country_code)}) / ${escapeHtml(doc.category_no)} ${escapeHtml(doc.category_name)}</span>
      <div style="display:flex;gap:0.4rem;align-items:center;">
        ${overviewPill}
        <button id="copyDeepLinkBtn" class="copy-link-btn" type="button">🔗 링크 복사</button>
      </div>
    </div>
    <h1 class="doc-main-title">${escapeHtml(doc.title)}</h1>
    <div class="doc-meta-row">
      <span class="badge badge-gold">${escapeHtml(doc.doc_id)}</span>
      <span class="badge">병합 파트 ${doc.parts_merged}부</span>
      <span class="badge badge-ok">출처 ${doc.source_count}건</span>
      <span class="badge">미결이슈 ${doc.open_issue_count}건</span>
      ${doc.last_modified ? `<span class="badge">수정일 ${escapeHtml(doc.last_modified)}</span>` : ""}
      <span class="badge">SHA-256 ${escapeHtml(doc.sha256)}</span>
    </div>
  `;
  document.getElementById("copyDeepLinkBtn").addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(window.location.href);
      const btn = document.getElementById("copyDeepLinkBtn");
      if (btn) {
        btn.textContent = "✓ 복사됨";
        setTimeout(() => (btn.textContent = "🔗 링크 복사"), 1500);
      }
    } catch (_) {}
  });

  headerEl.querySelectorAll("a.internal-ref[data-doc-path]").forEach((linkEl) => {
    linkEl.addEventListener("click", (ev) => {
      if (ev.metaKey || ev.ctrlKey || ev.shiftKey) return;
      ev.preventDefault();
      const target = linkEl.getAttribute("data-doc-path");
      if (target) openDocument(target, "", true);
    });
  });

  renderSupplements(doc);
  renderPhotoGallery(doc);
  renderBacklinks(doc);

  const articleEl = document.getElementById("articleBody");
  articleEl.innerHTML = `<div class="loading-state">정본 문서(<code>${escapeHtml(doc.github_path)}</code>)를 불러오는 중...</div>`;

  try {
    let rawMd = STATE.mdCache.get(doc.github_path);
    if (!rawMd) {
      const resp = await fetch(`${CONTENT_BASE}/${doc.github_path}`);
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      rawMd = await resp.text();
      STATE.mdCache.set(doc.github_path, rawMd);
    }

    const fragment = renderSafeMarkdownToFragment(rawMd, true);
    articleEl.innerHTML = "";
    articleEl.appendChild(fragment);
    transformVerificationBlocks(articleEl);
    removeEmptyBodyVerificationHeadings(articleEl);
    buildRightToc(articleEl, canonicalPath);

    // Wire internal [참조: ...] links inside article
    articleEl.querySelectorAll("a.internal-ref[data-doc-path]").forEach((linkEl) => {
      linkEl.addEventListener("click", (ev) => {
        if (ev.metaKey || ev.ctrlKey || ev.shiftKey) return;
        ev.preventDefault();
        const target = linkEl.getAttribute("data-doc-path");
        if (target) openDocument(target, "", true);
      });
    });

    // Wire in-page #anchor links (e.g. espionage summary table -> #tb-gb-23-001)
    articleEl.querySelectorAll('a[href^="#"]').forEach((linkEl) => {
      linkEl.addEventListener("click", (ev) => {
        const hashId = (linkEl.getAttribute("href") || "").slice(1);
        if (!hashId) return;
        ev.preventDefault();
        updateUrl(canonicalPath, hashId, true);
        scrollToAnchor(hashId);
      });
    });

    if (anchor) {
      requestAnimationFrame(() => scrollToAnchor(anchor));
    } else {
      window.scrollTo({ top: 0, behavior: "instant" });
    }
  } catch (err) {
    articleEl.innerHTML = `<div class="loading-state">문서를 불러오지 못했습니다: ${escapeHtml(err.message)}</div>`;
  }
}

// ==================== Search & Explorer ====================

function expandQueryWithPlaceSynonyms(rawQuery) {
  const q = normalizeQuery(rawQuery);
  if (!q) return { primary: "", expandedTerms: [], synonymOnlyTerms: [], matchedAliases: [] };

  const expanded = new Set([q]);
  const synonymOnly = new Set();
  const matchedAliases = [];

  for (const entry of (STATE.index && STATE.index.place_aliases) || []) {
    const aliases = entry.aliases || [];
    const hit = aliases.some((a) => {
      const na = normalizeQuery(a);
      return na && (na.includes(q) || q.includes(na));
    });
    if (hit) {
      matchedAliases.push(entry);
      for (const a of aliases) {
        const na = normalizeQuery(a);
        if (na.length >= 2) {
          expanded.add(na);
          if (!na.includes(q) && !q.includes(na)) {
            synonymOnly.add(na);
          }
        }
      }
    }
  }

  return {
    primary: q,
    expandedTerms: Array.from(expanded),
    synonymOnlyTerms: Array.from(synonymOnly),
    matchedAliases,
  };
}

function docMatchesFilters(doc) {
  if (STATE.activeCountry && doc.country_slug !== STATE.activeCountry) return false;
  const catNo = parseInt(doc.category_no, 10);
  const groupFn = CATEGORY_GROUPS[STATE.activeGroup] || CATEGORY_GROUPS.all;
  return groupFn(catNo);
}

function renderExplorerAndSearch() {
  if (!STATE.index) return;
  const rawQ = document.getElementById("searchInput").value;
  const clearBtn = document.getElementById("clearSearchBtn");
  clearBtn.classList.toggle("hidden", !rawQ.trim());

  const { primary, expandedTerms, synonymOnlyTerms, matchedAliases } = expandQueryWithPlaceSynonyms(rawQ);
  const synBanner = document.getElementById("synonymBanner");
  const searchArea = document.getElementById("searchResultsArea");
  const explorerArea = document.getElementById("docExplorerArea");

  const stats = STATE.index.stats || {};
  const pSum = STATE.photos.summary || {};
  document.getElementById("indexStatsBar").textContent =
    `${stats.total_docs || 0}문서 · ${(stats.total_entities || 0).toLocaleString()}엔티티 · ` +
    `${stats.total_place_aliases || 0}지명 · 사진 ${((pSum.verified || 0) + (pSum.auto_fetched || 0)).toLocaleString()}건`;

  if (primary && matchedAliases.length > 0) {
    const sample = matchedAliases
      .slice(0, 3)
      .map((a) => `${a.historical_primary} ↔ ${a.modern_primary}`)
      .join(" · ");
    synBanner.innerHTML = `<span class="badge badge-alias" style="margin-right:0.35rem;">당시 지명 매칭</span> ${escapeHtml(sample)}`;
    synBanner.classList.remove("hidden");
  } else {
    synBanner.classList.add("hidden");
  }

  // Search Mode
  if (primary) {
    searchArea.classList.remove("hidden");
    explorerArea.classList.add("hidden");

    const filteredDocs = [];
    for (const d of STATE.index.documents) {
      if (!docMatchesFilters(d)) continue;
      const hay = normalizeQuery(
        [d.doc_id, d.title, d.country_name, d.category_name, d.excerpt, (d.headings || []).join(" "), (d.keywords || []).join(" ")].join(" ")
      );
      const directHit = hay.includes(primary);
      const synHit = !directHit && synonymOnlyTerms.some((t) => hay.includes(t));
      if (directHit || synHit) {
        filteredDocs.push({ doc: d, matchedViaSynonym: synHit || (matchedAliases.length > 0 && d.category_no === "13") });
      }
    }

    const filteredEntities = [];
    for (const e of STATE.index.entities) {
      if (STATE.activeCountry && e.country_slug !== STATE.activeCountry) continue;
      const groupFn = CATEGORY_GROUPS[STATE.activeGroup] || CATEGORY_GROUPS.all;
      if (!groupFn(parseInt(e.category_no, 10))) continue;
      const hay = normalizeQuery(
        [
          e.name,
          e.native_name,
          e.doc_id,
          e.country_name,
          e.affiliation_agency || "",
          e.spy_type || "",
          (e.codenames || []).join(" "),
          (e.aliases || []).join(" "),
        ].join(" ")
      );
      const directHit = hay.includes(primary);
      const synHit = !directHit && synonymOnlyTerms.some((t) => hay.includes(t));
      if (directHit || synHit) {
        filteredEntities.push({ ent: e, matchedViaSynonym: synHit });
      }
    }

    const parts = [];

    if (matchedAliases.length > 0) {
      parts.push(`<div class="list-section-title">당시 지명 ↔ 현대 지명 (${matchedAliases.length}건)</div>`);
      for (const a of matchedAliases.slice(0, 12)) {
        const dp = stripMdExt(a.github_path);
        parts.push(`
          <button type="button" class="search-card" data-doc-path="${escapeHtml(dp)}" data-anchor="${escapeHtml(a.anchor_id || "")}">
            <div class="search-card-body">
              <div class="search-card-title">${escapeHtml(a.historical_raw)} → ${escapeHtml(a.modern_raw)}</div>
              <div class="search-card-meta">
                <span class="badge badge-alias">당시 지명 매칭</span>
                <span class="badge">${escapeHtml(a.country_name)}</span>
              </div>
            </div>
          </button>`);
      }
    }

    if (filteredEntities.length > 0) {
      parts.push(`<div class="list-section-title">엔티티 (${filteredEntities.length}건 중 상위 20건)</div>`);
      for (const { ent, matchedViaSynonym } of filteredEntities.slice(0, 20)) {
        const dp = stripMdExt(ent.github_path);
        const photo = STATE.photos.by_entity[ent.entity_id];
        const imgUrl = (photo && photo.image_url) || ent.image_url || "";
        parts.push(`
          <button type="button" class="search-card" data-doc-path="${escapeHtml(dp)}" data-anchor="${escapeHtml(ent.anchor_id || "")}">
            ${imgUrl ? `<img class="search-thumb" src="${escapeHtml(imgUrl)}" alt="" loading="lazy" />` : ""}
            <div class="search-card-body">
              <div class="search-card-title">${escapeHtml(ent.name)}</div>
              <div class="search-card-meta">
                <span>${escapeHtml(ent.country_name)}</span>
                ${ent.native_name ? `<span>· ${escapeHtml(ent.native_name.slice(0, 28))}</span>` : ""}
                ${matchedViaSynonym ? `<span class="badge badge-alias">당시 지명 매칭</span>` : ""}
                ${ent.deployment_status ? `<span class="badge badge-gold">${escapeHtml(ent.deployment_status)}</span>` : ""}
                ${ent.scale_score !== null && ent.scale_score !== undefined ? `<span class="badge badge-ok">규모 ${ent.scale_score}/10</span>` : ""}
              </div>
            </div>
          </button>`);
      }
    }

    if (filteredDocs.length > 0) {
      parts.push(`<div class="list-section-title">정본 문서 (${filteredDocs.length}건)</div>`);
      for (const { doc, matchedViaSynonym } of filteredDocs.slice(0, 35)) {
        const dp = stripMdExt(doc.github_path);
        parts.push(`
          <button type="button" class="search-card" data-doc-path="${escapeHtml(dp)}" data-anchor="">
            <div class="search-card-body">
              <div class="search-card-title">${escapeHtml(doc.doc_id)} · ${escapeHtml(doc.category_name)}</div>
              <div class="search-card-meta">
                <span class="badge">${escapeHtml(doc.country_name)}</span>
                ${matchedViaSynonym ? `<span class="badge badge-alias">당시 지명 매칭</span>` : ""}
              </div>
            </div>
          </button>`);
      }
    }

    if (!parts.length) {
      parts.push(`<div class="loading-state" style="padding:1rem 0.5rem;">일치하는 검색 결과가 없습니다.</div>`);
    }

    searchArea.innerHTML = parts.join("");
    searchArea.querySelectorAll(".search-card").forEach((btn) => {
      btn.addEventListener("click", () => {
        openDocument(btn.getAttribute("data-doc-path"), btn.getAttribute("data-anchor") || "", true);
      });
    });
    return;
  }

  // Explorer Mode (grouped by country)
  searchArea.classList.add("hidden");
  explorerArea.classList.remove("hidden");

  const visibleDocs = STATE.index.documents.filter(docMatchesFilters);
  const byCountry = new Map();
  for (const c of COUNTRIES) byCountry.set(c.slug, []);
  for (const d of visibleDocs) {
    if (!byCountry.has(d.country_slug)) byCountry.set(d.country_slug, []);
    byCountry.get(d.country_slug).push(d);
  }

  const html = [];
  for (const c of COUNTRIES) {
    const list = (byCountry.get(c.slug) || []).sort((a, b) => a.category_no.localeCompare(b.category_no));
    if (!list.length) continue;
    html.push(`<div class="list-section-title">${escapeHtml(c.name)} (${c.code}) · ${list.length}</div>`);
    for (const d of list) {
      const dp = stripMdExt(d.github_path);
      const photoCount = (STATE.photos.by_doc[d.doc_id] || []).length;
      html.push(`
        <button
          type="button"
          class="nav-doc-btn ${dp === STATE.activeDocPath ? "active" : ""}"
          data-doc-path="${escapeHtml(dp)}"
        >
          <span class="nav-doc-top">
            <span class="nav-doc-no">${escapeHtml(d.category_no)}</span>
            <span>${escapeHtml(d.category_name)}</span>
          </span>
          <span class="nav-doc-sub">
            <span>${escapeHtml(d.doc_id)}</span>
            ${photoCount ? `<span class="badge badge-gold">📷 ${photoCount}</span>` : ""}
          </span>
        </button>`);
    }
  }

  explorerArea.innerHTML = html.join("");
  explorerArea.querySelectorAll(".nav-doc-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      openDocument(btn.getAttribute("data-doc-path"), "", true);
    });
  });
}

// ==================== Mobile Drawer ====================

function openMobileSidebar() {
  document.getElementById("leftSidebar").classList.add("open");
  document.getElementById("sidebarBackdrop").classList.remove("hidden");
  document.getElementById("mobileMenuBtn").setAttribute("aria-expanded", "true");
}

function closeMobileSidebar() {
  document.getElementById("leftSidebar").classList.remove("open");
  document.getElementById("sidebarBackdrop").classList.add("hidden");
  document.getElementById("mobileMenuBtn").setAttribute("aria-expanded", "false");
}

// ==================== Bootstrap ====================

async function safeFetchJson(url, fallback) {
  try {
    const r = await fetch(url);
    if (r.ok) return await r.json();
  } catch (_) {}
  return fallback;
}

async function init() {
  initTheme();

  document.getElementById("mobileMenuBtn").addEventListener("click", openMobileSidebar);
  document.getElementById("mobileCloseBtn").addEventListener("click", closeMobileSidebar);
  document.getElementById("sidebarBackdrop").addEventListener("click", closeMobileSidebar);

  try {
    const [indexData, photosData, supplementsData, backlinksData] = await Promise.all([
      safeFetchJson(`${DATA_BASE}/wiki_search_index.json`, null),
      safeFetchJson(`${DATA_BASE}/entity_photos.json`, { summary: {}, by_doc: {}, by_entity: {} }),
      safeFetchJson(`${DATA_BASE}/supplements.json`, { total_supplements: 0, by_target: {} }),
      safeFetchJson(`${DATA_BASE}/backlinks.json`, { a_to_b: {}, b_to_a: {}, b_to_b: {} }),
    ]);

    if (!indexData || !indexData.documents) {
      throw new Error("wiki_search_index.json을 불러올 수 없습니다. `python web/wiki/build_wiki.py`를 실행하세요.");
    }

    STATE.index = indexData;
    STATE.photos = photosData;
    STATE.supplements = supplementsData;
    STATE.backlinks = backlinksData;

    for (const d of indexData.documents) {
      STATE.docByPath.set(stripMdExt(d.github_path), d);
      STATE.docById.set(d.doc_id, d);
      STATE.docById.set(d.doc_id.toUpperCase(), d);
    }

    // Wire search & filter events
    document.getElementById("searchInput").addEventListener("input", renderExplorerAndSearch);
    document.getElementById("clearSearchBtn").addEventListener("click", () => {
      document.getElementById("searchInput").value = "";
      renderExplorerAndSearch();
    });
    document.getElementById("countryFilter").addEventListener("change", (ev) => {
      STATE.activeCountry = ev.target.value;
      renderExplorerAndSearch();
    });
    document.querySelectorAll("#catGroupPills .group-pill").forEach((pill) => {
      pill.addEventListener("click", () => {
        document.querySelectorAll("#catGroupPills .group-pill.active").forEach((p) => p.classList.remove("active"));
        pill.classList.add("active");
        STATE.activeGroup = pill.getAttribute("data-group") || "all";
        renderExplorerAndSearch();
      });
    });

    // Browser Back/Forward support
    window.addEventListener("popstate", () => {
      const { docPath, anchor } = readRouteFromUrl();
      if (docPath && STATE.docByPath.has(docPath)) {
        if (docPath === STATE.activeDocPath) {
          if (anchor) scrollToAnchor(anchor);
        } else {
          openDocument(docPath, anchor, false);
        }
      }
    });

    renderExplorerAndSearch();

    // Load initial document from ?doc=...#anchor or default to germany/01-tanks
    const { docPath, anchor } = readRouteFromUrl();
    const initialPath =
      docPath && STATE.docByPath.has(docPath)
        ? docPath
        : STATE.docByPath.has("germany/01-tanks")
        ? "germany/01-tanks"
        : stripMdExt(indexData.documents[0].github_path);

    await openDocument(initialPath, anchor, false);
  } catch (err) {
    document.getElementById("articleBody").innerHTML =
      `<div class="loading-state">초기화 오류: ${escapeHtml(err.message)}</div>`;
  }
}

if (typeof document !== "undefined") {
  init();
}
