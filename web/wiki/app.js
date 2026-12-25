// WW2_Archive Static Wiki — Korean + Native + Historical<->Modern Place Synonym Search

const INDEX_CANDIDATES = [
  "./data/wiki_search_index.json",
  "../../dist_data/wiki_search_index.json",
];

let WIKI_DATA = null;
let ALIAS_MAP = new Map(); // normalized alias -> Set of sibling aliases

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

function buildSynonymIndex(placeAliases) {
  ALIAS_MAP = new Map();
  for (const entry of placeAliases || []) {
    const group = (entry.aliases || []).map((a) => normalizeQuery(a)).filter(Boolean);
    for (const term of group) {
      if (!ALIAS_MAP.has(term)) ALIAS_MAP.set(term, new Set());
      const set = ALIAS_MAP.get(term);
      for (const sibling of group) {
        set.add(sibling);
      }
    }
  }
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
    } catch (_) {
      // try next candidate
    }
  }
  throw new Error("wiki_search_index.json을 찾을 수 없습니다. build_wiki.py 또는 파이프라인을 실행하세요.");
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

function renderStats(filteredDocs, filteredEntities, matchedAliases) {
  const bar = document.getElementById("statsBar");
  const st = WIKI_DATA.stats || {};
  bar.textContent =
    `전체 ${st.total_docs || 0}개 정본 문서 · ${st.total_entities || 0}개 엔티티 · ` +
    `${st.total_place_aliases || 0}개 당시↔현대 지명 동의어 | ` +
    `검색 결과: 문서 ${filteredDocs.length}건 · 엔티티 ${filteredEntities.length}건 · 지명 ${matchedAliases.length}건`;
}

function renderDocumentDetail(doc) {
  const pane = document.getElementById("detailPane");
  const suppsHtml = (doc.supplements || [])
    .map(
      (s) => `
      <div class="supplement-box">
        <strong>[검증 완료 보완 사료] ${escapeHtml(s.issue_id)} — ${escapeHtml(s.title)}</strong>
        <div class="card-meta">검증일: ${escapeHtml(s.verified_at || "기록")} · 파일: ${escapeHtml(s.supplement_file)}</div>
        <div class="md-preview">${escapeHtml(s.body_markdown)}</div>
      </div>`
    )
    .join("");

  const headingsHtml = (doc.headings || [])
    .slice(0, 20)
    .map((h) => `<span class="badge">${escapeHtml(h)}</span>`)
    .join(" ");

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
    <h3>요약 발췌</h3>
    <p>${escapeHtml(doc.excerpt)}</p>
    ${headingsHtml ? `<h3>주요 목차</h3><div>${headingsHtml}</div>` : ""}
    ${refsHtml ? `<h3>교차참조 문서</h3><div>${refsHtml}</div>` : ""}
    <div id="rawMdContainer" style="margin-top:1rem;"></div>
  `;

  // Attempt to load full canonical Markdown if served alongside wiki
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
          const holder = document.getElementById("rawMdContainer");
          if (holder) {
            holder.innerHTML = `<h3>정본 Markdown 원문</h3><div class="md-preview">${escapeHtml(text.slice(0, 25000))}</div>`;
          }
          return;
        }
      } catch (_) {}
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
    synBanner.textContent = `지명 동의어 자동 확장 적용 (${matchedAliases.length}건): ${sample}`;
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

  // 1. Render matched place aliases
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

  // 2. Render entities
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
            const cls = e.deployment_status === "제식" ? "badge-ok" : e.deployment_status === "시제품" ? "badge-warn" : "badge-plan";
            badges.push(`<span class="badge ${cls}">${escapeHtml(e.deployment_status)}</span>`);
          }
          if (e.scale_score !== null && e.scale_score !== undefined) {
            badges.push(`<span class="badge badge-ok">규모 ${e.scale_score}/10</span>`);
          }
          if (e.needs_human_review) {
            badges.push(`<span class="badge badge-warn">사람 검토 필요</span>`);
          }
          return `
            <div class="card" data-doc-id="${escapeHtml(e.doc_id)}">
              <div class="card-header">
                <span class="card-title">${escapeHtml(e.name)}</span>
                <span class="card-meta">${escapeHtml(e.native_name || "")}</span>
              </div>
              <div>${badges.join("")}</div>
            </div>`;
        })
        .join("");
  } else {
    entBox.innerHTML = "";
  }

  // 3. Render documents
  const docBox = document.getElementById("docResults");
  if (etype === "all" || etype === "docs") {
    docBox.innerHTML =
      `<h3 class="group-title">정본 문서 (${filteredDocs.length}건)</h3>` +
      filteredDocs
        .slice(0, 50)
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

  // Wire click listeners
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
    buildSynonymIndex(WIKI_DATA.place_aliases || []);
    populateCategories(WIKI_DATA.documents || []);
    renderResults();

    document.getElementById("searchInput").addEventListener("input", renderResults);
    document.getElementById("countryFilter").addEventListener("change", renderResults);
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
