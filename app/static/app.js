const form = document.getElementById("briefing-form");
const runButton = document.getElementById("run-button");
const resetButton = document.getElementById("reset-button");
const resultState = document.getElementById("result-state");
const resultContent = document.getElementById("result-content");
const skillStrip = document.getElementById("skill-strip");

const defaultCaseSummary =
  "Review whether the Q3 capex package should proceed under current market conditions, given softer demand growth, concentration risk in procurement, and the need to preserve liquidity discipline.";

function setPlaceholder(message, isError = false) {
  resultState.textContent = message;
  resultState.className = isError ? "placeholder error-box" : "placeholder";
  resultContent.classList.add("hidden");
}

function renderList(targetId, items) {
  const target = document.getElementById(targetId);
  target.innerHTML = "";
  for (const item of items) {
    const li = document.createElement("li");
    li.textContent = item;
    target.appendChild(li);
  }
}

function renderEvidence(items) {
  const target = document.getElementById("evidence-list");
  target.innerHTML = "";
  if (!items.length) {
    target.className = "stack-list placeholder";
    target.textContent = "No evidence returned.";
    return;
  }

  target.className = "stack-list";
  for (const item of items) {
    const node = document.createElement("article");
    node.className = "stack-item";
    node.innerHTML = `
      <strong>${item.source_name}</strong>
      <small>${item.source_type} • relevance ${item.relevance_score}</small>
      <p>${item.summary}</p>
      <small>${item.citation}</small>
    `;
    target.appendChild(node);
  }
}

function renderPolicyResults(items) {
  const target = document.getElementById("policy-results");
  target.innerHTML = "";
  for (const item of items) {
    const node = document.createElement("div");
    node.className = "stack-item";
    node.innerHTML = `
      <strong>${item.policy_name}</strong>
      <p>${item.reason}</p>
      <span class="policy-pill">${item.passed ? "Passed" : "Blocked"}</span>
    `;
    target.appendChild(node);
  }
}

function renderMemory(records) {
  const target = document.getElementById("memory-list");
  target.innerHTML = "";
  if (!records.length) {
    target.className = "stack-list placeholder";
    target.textContent = "No decision memory has been written yet.";
    return;
  }

  target.className = "stack-list";
  for (const record of records.slice(0, 6)) {
    const node = document.createElement("article");
    node.className = "stack-item";
    node.innerHTML = `
      <strong>${record.decision_id}</strong>
      <small>run ${record.execution_run_id}</small>
      <p>${record.case_summary}</p>
      <small>Recommended action: ${record.recommended_action}</small>
    `;
    target.appendChild(node);
  }
}

function renderSkills(skills) {
  skillStrip.innerHTML = "";
  for (const skill of skills) {
    const node = document.createElement("span");
    node.className = "skill-pill";
    node.textContent = skill.skill_id;
    skillStrip.appendChild(node);
  }
}

async function loadSkills() {
  const response = await fetch("/catalog/skills");
  const payload = await response.json();
  renderSkills(payload.skills);
}

async function loadMemory() {
  const response = await fetch("/memory/decisions");
  const payload = await response.json();
  renderMemory(payload);
}

async function runBriefing(event) {
  event.preventDefault();
  runButton.disabled = true;
  runButton.textContent = "Running...";
  setPlaceholder("Running governed briefing flow...");

  const formData = new FormData(form);
  const payload = Object.fromEntries(formData.entries());

  const response = await fetch("/runs/executive-briefing", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  const body = await response.json();

  if (!response.ok) {
    const detail = body.detail ?? {};
    const reasons = Array.isArray(detail.reasons) ? detail.reasons.join(" ") : "The request was rejected.";
    setPlaceholder(reasons, true);
    if (Array.isArray(detail.policy_results)) {
      renderPolicyResults(detail.policy_results);
    }
    document.getElementById("autonomy-summary").textContent =
      `${detail.requested_autonomy_level ?? "-"} request blocked. Escalation required: ${detail.escalation_required ?? true}`;
    runButton.disabled = false;
    runButton.textContent = "Run briefing";
    await loadMemory();
    return;
  }

  resultState.className = "hidden";
  resultContent.classList.remove("hidden");
  document.getElementById("recommended-action").textContent = body.recommended_action;
  document.getElementById("why-this-matters").textContent = body.why_this_matters;
  document.getElementById("interpretation").textContent = body.interpretation;
  renderList("assumptions", body.assumptions);
  renderList("risks", body.risks);
  renderEvidence(body.evidence);
  renderPolicyResults(body.policy_results);
  document.getElementById("autonomy-summary").textContent =
    `${body.autonomy_decision.requested_autonomy_level} requested, ${body.autonomy_decision.granted_autonomy_level} granted.`;
  document.getElementById("run-id").textContent = body.execution_run_id;
  document.getElementById("trace-endpoint").textContent = body.trace_reference;
  document.getElementById("memory-id").textContent = body.decision_memory_id;

  const escalationBanner = document.getElementById("escalation-banner");
  escalationBanner.textContent = body.escalation_note || "No escalation was required for this run.";

  const traceResponse = await fetch(body.trace_reference);
  const trace = await traceResponse.json();
  document.getElementById("run-status").textContent = trace.status;
  document.getElementById("run-tokens").textContent = String(trace.total_tokens);
  document.getElementById("run-latency").textContent = `${trace.total_latency_ms} ms`;

  runButton.disabled = false;
  runButton.textContent = "Run briefing";
  await loadMemory();
}

resetButton.addEventListener("click", () => {
  form.case_summary.value = defaultCaseSummary;
  form.role.value = "strategy_lead";
  form.requested_autonomy_level.value = "L0";
  setPlaceholder("Submit a briefing to see evidence, interpretation, risks, trace metadata, and memory output.");
});

form.addEventListener("submit", runBriefing);

void loadSkills();
void loadMemory();
