const repo = "1HazyOne707/github-showcase";

/* ---------------- GitHub Stats ---------------- */
async function loadGitHub() {
  const repoData = await fetch(`https://api.github.com/repos/${repo}`).then(r => r.json());
  const prs = await fetch(`https://api.github.com/repos/${repo}/pulls?state=open`).then(r => r.json());
  const issues = await fetch(`https://api.github.com/repos/${repo}/issues?state=open`).then(r => r.json());
  const runs = await fetch(`https://api.github.com/repos/${repo}/actions/runs?per_page=1`).then(r => r.json());

  const intelligence = {
    repo: repoData,
    prs,
    issues,
    ci: runs.workflow_runs?.[0] || null
  };

  document.getElementById("status").innerText =
    repoData.full_name + " ⭐ " + repoData.stargazers_count;

  document.getElementById("prs").innerText = "PRs: " + prs.length;
  document.getElementById("issues").innerText = "Issues: " + issues.length;

  document.getElementById("ci").innerText =
    intelligence.ci
      ? "CI: " + intelligence.ci.conclusion
      : "CI: none";

  return intelligence;
}


/* ---------------- Project Intelligence Cards ---------------- */
async function loadProjectIntelligence(github) {
  const data = await fetch("./data/github-showcase.json").then(r => r.json());

  const project = data.project;
  const modules = data.modules || [];
  const relationships = data.relationships || [];

  const repo = github?.repo || {};
  const ci = github?.ci;

  const container = document.getElementById("project-cards");
  const cards = [];

  function createCard(title, lines) {
    const card = document.createElement("div");
    card.className = "card";

    const heading = document.createElement("h3");
    heading.textContent = title;
    card.append(heading);

    for (const line of lines) {
      const paragraph = document.createElement("p");
      paragraph.textContent = line;
      card.append(paragraph);
    }

    return card;
  }

  cards.push(createCard(project.name, [
    `Modules: ${modules.length}`,
    `Relationships: ${relationships.length}`
  ]));

  cards.push(createCard("Repository", [
    `⭐ Stars: ${repo.stargazers_count || 0}`,
    `🍴 Forks: ${repo.forks_count || 0}`,
    `Updated: ${repo.updated_at ? new Date(repo.updated_at).toLocaleDateString() : "unknown"}`
  ]));

  cards.push(createCard("Engineering", [
    `Open PRs: ${github?.prs?.length || 0}`,
    `Open Issues: ${github?.issues?.length || 0}`,
    `CI: ${ci?.conclusion || "unknown"}`
  ]));

  for (const module of modules) {
    cards.push(createCard(module.name, [`Type: ${module.type}`]));
  }

  container.replaceChildren(...cards);
}


/* ---------------- Ontology Graph ---------------- */
async function loadGraph() {
  const data = await fetch("./data/github-showcase.json").then(r => r.json());

  const nodes = {};

  nodes[data.project.id] = {
    id: data.project.id
  };

  data.modules.forEach(m => {
    nodes[m.id] = {
      id: m.id
    };
  });

  const nodeList = Object.values(nodes);

  const links = data.relationships.map(rel => ({
    source: rel.from,
    target: rel.to,
    type: rel.type
  }));

  const svg = d3.select("#graph");
  const width = 900;
  const height = 500;

  const simulation = d3.forceSimulation(nodeList)
    .force("link", d3.forceLink(links).id(d => d.id).distance(120))
    .force("charge", d3.forceManyBody().strength(-300))
    .force("center", d3.forceCenter(width/2, height/2));

  const link = svg.append("g")
    .selectAll("line")
    .data(links)
    .enter()
    .append("line")
    .attr("stroke", "#aaa");

  const node = svg.append("g")
    .selectAll("circle")
    .data(nodeList)
    .enter()
    .append("circle")
    .attr("r", 10)
    .attr("fill", "steelblue");

  const label = svg.append("g")
    .selectAll("text")
    .data(nodeList)
    .enter()
    .append("text")
    .text(d => d.id)
    .attr("font-size", 12);

  simulation.on("tick", () => {
    link
      .attr("x1", d => d.source.x)
      .attr("y1", d => d.source.y)
      .attr("x2", d => d.target.x)
      .attr("y2", d => d.target.y);

    node
      .attr("cx", d => d.x)
      .attr("cy", d => d.y);

    label
      .attr("x", d => d.x + 12)
      .attr("y", d => d.y + 4);
  });
}


loadGitHub().then(loadProjectIntelligence);
loadGraph();
