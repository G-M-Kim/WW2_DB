// WW2_Archive Static Wiki — Country/Category Directory, Rendered Spec Tables,
// and Korean + Native + Historical<->Modern Place Synonym Search

const INDEX_CANDIDATES = [
  "./data/wiki_search_index.json",
  "../../dist_data/wiki_search_index.json",
];

const COUNTRIES = [
  { slug: "germany", code: "DE", name: "독일" },
  { slug: "france", code: "FR", name: "프랑스" },
  { slug: "united-kingdom", code: "GB", name: "영국" },
  { slug: "united-states", code: "US", name: "미국" },
  { slug: "japan", code: "JP", name: "일본" },
  { slug: "italy", code: "IT", name: "이탈리아" },
  { slug: "soviet-union", code: "SU", name: "소련" },
];

let WIKI_DATA = null;
let ACTIVE_COUNTRY_TAB = "germany";
let ACTIVE_DOC_ID = null;

function normalizeQuery(str) {
  return (str || "").toLowerCase().replace(/\s+/g, " ").trim();
}

function escapeHtml(str) {
  return String(str || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function renderInlineMarkdown(text) {
  let out = escapeHtml(text || "");
  out = out.replace(/\[([^\]]+)\]\((https?:\/\/[^\)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1</a>');
  out = out.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  out = out.replace(/(?<!\*)\*([^*]+)\*(?!\*)/g, "<em>$1</em>");
  out = out.replace(/`([^`]+)`/g, "<code>$1</code>");
  return out;
}

function splitMdTableCells(line) {
  let inner = line.trim();
  if (inner.startsWith("|")) inner = inner.slice(1);
  if (inner.endsWith("|") && !inner.endsWith("\\|")) inner = inner.slice(0, -1);
  // Split on unescaped pipe
  const cells = [];
  let cur = "";
  for (let i = 0; i < inner.length; i++) {
    if (inner[i] === "\\" && inner[i + 1] === "|") {
      cur += "|";
      i++;
    } else if (inner[i] === "|") {
      cells.push(cur.trim());
      cur = "";
    } else {
      cur += inner[i];
    }
  }
  cells.push(cur.trim());
  return cells;
}

export function renderMarkdownToHtml(rawMd) {
  // Strip YAML frontmatter block
  let md = (rawMd || "").replace(/\r\n/g, "\n");
  if (md.startsWith("---\n")) {
    const endIdx = md.indexOf("\n---\n", 4);
    if (endIdx !== -1) {
      md = md.slice(endIdx + 5);
    }
  }

  const lines = md.split("\n");
  const htmlParts = [];
  let i = 0;

  while (i < lines.length) {
    const line = lines[i];
    const trimmed = line.trim();

    if (!trimmed) {
      i++;
      continue;
    }

    // HTML anchor tag <a id="..."></a>
    const mAnchor = trimmed.match(/^<a id="([a-zA-Z0-9_\-가-힣]+)"><\/a>$/);
    if (mAnchor) {
      htmlParts.push(`<a id="${escapeHtml(mAnchor[1])}"></a>`);
      i++;
      continue;
    }

    // Horizontal rule
    if (/^---+$/.test(trimmed)) {
      htmlParts.push("<hr />");
      i++;
      continue;
    }

    // Headings
    const mHead = trimmed.match(/^(#{1,4})\s+(.+)$/);
    if (mHead) {
      const lvl = mHead[1].length;
      htmlParts.push(`<h${lvl}>${renderInlineMarkdown(mHead[2])}</h${lvl}>`);
      i++;
      continue;
    }

    // Markdown table block
    if (trimmed.startsWith("|") && trimmed.endsWith("|")) {
      const tblLines = [];
      while (i < lines.length && lines[i].trim().startsWith("|") && lines[i].trim().endsWith("|")) {
        tblLines.push(lines[i].trim());
        i++;
      }
      if (tblLines.length >= 2 && /^\|[\s:\-\|]+\|$/.test(tblLines[1])) {
        const headerCells = splitMdTableCells(tblLines[0]);
        const bodyRows = tblLines.slice(2).map(splitMdTableCells);
        const thead = `<thead><tr>${headerCells.map((c) => `<th>${renderInlineMarkdown(c)}</th>`).join("")}</tr></thead>`;
        const tbody = `<tbody>${bodyRows
          .map((r) => `<tr>${r.map((c) => `<td>${renderInlineMarkdown(c)}</td>`).join("")}</tr>`)
          .join("")}</tbody>`;
        htmlParts.push(`<div class="table-scroll"><table class="wiki-table">${thead}${tbody}</table></div>`);
        continue;
      }
      htmlParts.push(`<p>${renderInlineMarkdown(tblLines.join(" "))}</p>`);
      continue;
    }

    // Unordered list block
    if (/^[-*]\s+/.test(trimmed)) {
      const items = [];
      while (i < lines.length && /^[-*]\s+/.test(lines[i].trim())) {
        items.push(`<li>${renderInlineMarkdown(lines[i].trim().replace(/^[-*]\s+/, ""))}</li>`);
        i++;
      }
      htmlParts.push(`<ul>${items.join("")}</ul>`);
      continue;
    }

    // Regular paragraph
    htmlParts.push(`<p>${renderInlineMarkdown(trimmed)}</p>`);
    i++;
  }

  return htmlParts.join("\n");
}

export function expandQueryWithPlaceSynonyms(rawQuery) {
  const q = normalizeQuery(rawQuery);
  if (!q) return { primary: "", expandedTerms: [], matchedAliases: [] };

  const expanded = new Set([q]);
  const matchedEntries = [];

  for (const entry of (WIKI_DATA && WIKI_DATA.place_aliases) || []) {
    const aliases = entry.aliases || [];
    const hit = aliases.some((a) => {
      const na = normalizeQuery(a);
      return na && (na.includes(q) || q.includes(na));
    });
    if (hit) {
      matchedEntries.push(entry);
      for (const a of aliases) {
        const na = normalizeQuery(a);
        if (na.length >= 2) expanded.add(na);
      }
    }
  }

  return {
    primary: q,
    expandedTerms: Array.from(expanded),
    matchedAliases: matchedEntries,
  };
}

function matchesAnyTerm(haystack, terms) {
  if (!terms.length) return true;
  const h = normalizeQuery(haystack);
  return terms.some((t) => h.includes(t));
}

async function loadWikiIndex() {
  for (const url of INDEX_CANDIDATES) {
    try {
      const resp = await fetch(url);
      if (resp.ok) {
        return await resp.json();
      }
    } catch (_) {}
  }
  throw new Error("wiki_search_index.json을 찾을 수 없습니다.");
}

function populateCategories(docs) {
  const select = document.getElementById("categoryFilter");
  const seen = new Map();
  for (const d of docs) {
    if (!seen.has(d.category_no)) {
      seen.set(d.category_no, d.category_name);
    }
  }
  const sorted = Array.from(seen.entries()).sort((a, b) => a[0].localeCompare(b[0]));
  for (const [no, name] of sorted) {
    const opt = document.createElement("option");
    opt.value = no;
    opt.textContent = `${no} — ${name}`;
    select.appendChild(opt);
  }
}

function renderCountryDirectory() {
  if (!WIKI_DATA) return;
  const tabsEl = document.getElementById("countryTabs");
  const gridEl = document.getElementById("categoryGrid");

  tabsEl.innerHTML = COUNTRIES.map(
    (c) => `
    <button
      type="button"
      class="country-tab ${c.slug === ACTIVE_COUNTRY_TAB ? "active" : ""}"
      data-country="${c.slug}"
    >${c.name} (${c.code})</button>`
  ).join("");

  const docs = WIKI_DATA.documents
    .filter((d) => d.country_slug === ACTIVE_COUNTRY_TAB)
    .sort((a, b) => a.category_no.localeCompare(b.category_no));

  gridEl.innerHTML = docs
    .map(
      (d) => `
      <button
        type="button"
        class="cat-chip ${d.doc_id === ACTIVE_DOC_ID ? "active" : ""}"
        data-doc-id="${escapeHtml(d.doc_id)}"
      >
        <span class="cat-no">${escapeHtml(d.category_no)}</span>
        <span>${escapeHtml(d.category_name)}</span>
      </button>`
    )
    .join("");

  tabsEl.querySelectorAll(".country-tab").forEach((btn) => {
    btn.addEventListener("click", () => {
      ACTIVE_COUNTRY_TAB = btn.getAttribute("data-country");
      renderCountryDirectory();
    });
  });

  const docById = new Map(WIKI_DATA.documents.map((d) => [d.doc_id, d]));
  gridEl.querySelectorAll(".cat-chip").forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = docById.get(btn.getAttribute("data-doc-id"));
      if (target) renderDocumentDetail(target);
    });
  });
}

function renderStats(filteredDocs, filteredEntities, matchedAliases) {
  const bar = document.getElementById("statsBar");
  const st = WIKI_DATA.stats || {};
  bar.textContent =
    `전체 ${st.total_docs || 0}개 정본 문서 · ${(st.total_entities || 0).toLocaleString()}개 엔티티 · ` +
    `${st.total_place_aliases || 0}개 당시↔현대 지명 동의어 | ` +
    `현재 검색: 문서 ${filteredDocs.length}건 · 엔티티 ${filteredEntities.length}건 · 지명 ${matchedAliases.length}건`;
}

function renderDocumentDetail(doc) {
  ACTIVE_DOC_ID = doc.doc_id;
  ACTIVE_COUNTRY_TAB = doc.country_slug;
  renderCountryDirectory();

  const pane = document.getElementById("detailPane");
  const suppsHtml = (doc.supplements || [])
    .map(
      (s) => `
      <div class="supplement-box">
        <strong>[검증 완료 보완 사료] ${escapeHtml(s.issue_id)} — ${escapeHtml(s.title)}</strong>
        <div class="card-meta">검증일: ${escapeHtml(s.verified_at || "기록")} · 파일: ${escapeHtml(s.supplement_file)}</div>
        <div class="md-rendered">${renderMarkdownToHtml(s.body_markdown)}</div>
      </div>`
    )
    .join("");

  const refsHtml = (doc.cross_refs || [])
    .map((r) => `<span class="badge badge-ok">${escapeHtml(r)}</span>`)
    .join(" ");

  pane.innerHTML = `
    <h2>${escapeHtml(doc.title)}</h2>
    <div class="card-meta">
      <span class="badge badge-ok">${escapeHtml(doc.country_name)} (${escapeHtml(doc.country_code)})</span>
      <span class="badge">카테고리 ${escapeHtml(doc.category_no)}</span>
      <span class="badge">병합 파트 ${doc.parts_merged}부</span>
      <span class="badge">출처 ${doc.source_count}건</span>
      <span class="badge">SHA-256: ${escapeHtml(doc.sha256)}</span>
    </div>
    <p class="card-meta">정본 경로: <code>content/track_b_countries/${escapeHtml(doc.github_path)}</code></p>
    ${suppsHtml}
    ${refsHtml ? `<div style="margin-bottom:0.75rem;">${refsHtml}</div>` : ""}
    <div id="renderedMdContainer" class="md-rendered"><p class="card-meta">정본 문서 로딩 중...</p></div>
  `;

  const mdCandidates = [
    `./content/track_b_countries/${doc.github_path}`,
    `../../content/track_b_countries/${doc.github_path}`,
  ];
  (async () => {
    for (const u of mdCandidates) {
      try {
        const res = await fetch(u);
        if (res.ok) {
          const text = await res.text();
          const holder = document.getElementById("renderedMdContainer");
          if (holder) {
            holder.innerHTML = renderMarkdownToHtml(text);
          }
          return;
        }
      } catch (_) {}
    }
    const holder = document.getElementById("renderedMdContainer");
    if (holder) {
      holder.innerHTML = `<p>${escapeHtml(doc.excerpt)}</p>`;
    }
  })();
}

function renderResults() {
  if (!WIKI_DATA) return;
  const rawQ = document.getElementById("searchInput").value;
  const country = document.getElementById("countryFilter").value;
  const cat = document.getElementById("categoryFilter").value;
  const etype = document.getElementById("entityTypeFilter").value;

  const { primary, expandedTerms, matchedAliases } = expandQueryWithPlaceSynonyms(rawQ);

  const synBanner = document.getElementById("synonymBanner");
  if (primary && matchedAliases.length > 0) {
    const sample = matchedAliases
      .slice(0, 4)
      .map((a) => `${a.historical_primary} ↔ ${a.modern_primary}`)
      .join(" · ");
    synBanner.textContent = `당시↔현대 지명 동의어 자동 확장 적용 (${matchedAliases.length}건): ${sample}`;
    synBanner.classList.remove("hidden");
  } else {
    synBanner.classList.add("hidden");
  }

  const filteredDocs = WIKI_DATA.documents.filter((d) => {
    if (country && d.country_slug !== country) return false;
    if (cat && d.category_no !== cat) return false;
    if (!expandedTerms.length) return true;
    const hay = [
      d.doc_id,
      d.title,
      d.country_name,
      d.category_name,
      d.excerpt,
      (d.headings || []).join(" "),
      (d.keywords || []).join(" "),
      d.supplement_excerpt || "",
    ].join(" ");
    return matchesAnyTerm(hay, expandedTerms);
  });

  const filteredEntities = WIKI_DATA.entities.filter((e) => {
    if (etype === "docs") return false;
    if (etype !== "all" && e.entity_type !== etype) return false;
    if (country && e.country_slug !== country) return false;
    if (cat && e.category_no !== cat) return false;
    if (!expandedTerms.length) return etype !== "all";
    const hay = [e.name, e.native_name, e.doc_id, e.country_name, (e.archive_photo_ids || []).join(" ")].join(" ");
    return matchesAnyTerm(hay, expandedTerms);
  });

  renderStats(filteredDocs, filteredEntities, matchedAliases);

  const aliasBox = document.getElementById("aliasResults");
  if (matchedAliases.length > 0 && (etype === "all" || etype === "historical_place")) {
    aliasBox.classList.remove("hidden");
    aliasBox.innerHTML =
      `<h3 class="group-title">당시 지명 ↔ 현대 지명 매칭 (${matchedAliases.length}건)</h3>` +
      matchedAliases
        .slice(0, 15)
        .map(
          (a) => `
        <div class="card" data-doc-id="${escapeHtml(a.doc_id)}">
          <div class="card-header">
            <span class="card-title">${escapeHtml(a.historical_raw)} → ${escapeHtml(a.modern_raw)}</span>
            <span class="badge">${escapeHtml(a.country_name)}</span>
          </div>
          <div class="card-meta">${escapeHtml(a.change_history || a.strategic_note || "")}</div>
        </div>`
        )
        .join("");
  } else {
    aliasBox.classList.add("hidden");
    aliasBox.innerHTML = "";
  }

  const entBox = document.getElementById("entityResults");
  if (filteredEntities.length > 0 && etype !== "docs") {
    entBox.innerHTML =
      `<h3 class="group-title">엔티티 검색 결과 (${filteredEntities.length}건 중 상위 30건)</h3>` +
      filteredEntities
        .slice(0, 30)
        .map((e) => {
          const badges = [
            `<span class="badge">${escapeHtml(e.country_name)}</span>`,
            `<span class="badge">${escapeHtml(e.entity_type)}</span>`,
          ];
          if (e.deployment_status) {
            const cls =
              e.deployment_status === "제식" ? "badge-ok" : e.deployment_status === "시제품" ? "badge-warn" : "badge-plan";
            badges.push(`<span class="badge ${cls}">${escapeHtml(e.deployment_status)}</span>`);
          }
          if (e.scale_score !== null && e.scale_score !== undefined) {
            badges.push(`<span class="badge badge-ok">규모 ${e.scale_score}/10</span>`);
          }
          if (e.needs_human_review) {
            badges.push(`<span class="badge badge-warn">사람 검토 필요</span>`);
          }
          const thumbHtml = e.image_url
            ? `<img class="entity-thumb" src="${escapeHtml(e.image_url)}" alt="${escapeHtml(e.name)}" loading="lazy" />`
            : "";
          return `
            <div class="card" data-doc-id="${escapeHtml(e.doc_id)}">
              <div class="card-entity-row">
                ${thumbHtml}
                <div style="flex:1;min-width:0;">
                  <div class="card-header">
                    <span class="card-title">${escapeHtml(e.name)}</span>
                    <span class="card-meta">${escapeHtml(e.native_name || "")}</span>
                  </div>
                  <div>${badges.join("")}</div>
                </div>
              </div>
            </div>`;
        })
        .join("");
  } else {
    entBox.innerHTML = "";
  }

  const docBox = document.getElementById("docResults");
  if (etype === "all" || etype === "docs") {
    docBox.innerHTML =
      `<h3 class="group-title">정본 문서 (${filteredDocs.length}건)</h3>` +
      filteredDocs
        .slice(0, 40)
        .map(
          (d) => `
        <div class="card" data-doc-id="${escapeHtml(d.doc_id)}">
          <div class="card-header">
            <span class="card-title">${escapeHtml(d.doc_id)} · ${escapeHtml(d.category_name)}</span>
            <span class="badge">${escapeHtml(d.country_name)}</span>
          </div>
          <div class="card-meta">
            파트 ${d.parts_merged}부 · 출처 ${d.source_count}건 · 미결이슈 ${d.open_issue_count}건
            ${d.supplements && d.supplements.length ? `· <span class="badge badge-ok">보완검증 ${d.supplements.length}건</span>` : ""}
          </div>
          <p class="card-excerpt">${escapeHtml(d.excerpt)}</p>
        </div>`
        )
        .join("");
  } else {
    docBox.innerHTML = "";
  }

  const docById = new Map(WIKI_DATA.documents.map((d) => [d.doc_id, d]));
  document.querySelectorAll(".card[data-doc-id]").forEach((el) => {
    el.addEventListener("click", () => {
      const target = docById.get(el.getAttribute("data-doc-id"));
      if (target) renderDocumentDetail(target);
    });
  });
}

async function init() {
  try {
    WIKI_DATA = await loadWikiIndex();
    populateCategories(WIKI_DATA.documents || []);
    renderCountryDirectory();
    renderResults();

    // Pre-open Germany 01-tanks by default so spec table is immediately inspectable
    const defaultDoc = WIKI_DATA.documents.find((d) => d.doc_id === "DE_01-tanks") || WIKI_DATA.documents[0];
    if (defaultDoc) renderDocumentDetail(defaultDoc);

    document.getElementById("searchInput").addEventListener("input", renderResults);
    document.getElementById("countryFilter").addEventListener("change", () => {
      const c = document.getElementById("countryFilter").value;
      if (c) {
        ACTIVE_COUNTRY_TAB = c;
        renderCountryDirectory();
      }
      renderResults();
    });
    document.getElementById("categoryFilter").addEventListener("change", renderResults);
    document.getElementById("entityTypeFilter").addEventListener("change", renderResults);
    document.getElementById("clearBtn").addEventListener("click", () => {
      document.getElementById("searchInput").value = "";
      document.getElementById("countryFilter").value = "";
      document.getElementById("categoryFilter").value = "";
      document.getElementById("entityTypeFilter").value = "all";
      renderResults();
    });
  } catch (err) {
    document.getElementById("statsBar").textContent = `오류: ${err.message}`;
  }
}

if (typeof document !== "undefined") {
  init();
}
