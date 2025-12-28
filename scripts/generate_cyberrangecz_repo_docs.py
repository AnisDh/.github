#!/usr/bin/env python3
"""
Generate documentation describing the role of each repo in the CyberRangeCZ org,
plus an (approximate) dependency graph.

Inputs: GitHub org (default: cyberrangecz), fetched via `gh api`.
Outputs:
  - docs/repository-roles.md
  - docs/dependency-graph.mmd (Mermaid)
  - docs/dependency-graph.dot (Graphviz)
  - docs/CyberRangeCZ-Repository-Roles.docx (Word)

Notes:
  - This is a best-effort scan. It pulls README + a few common manifest files.
  - It does not clone all repos (too heavy), so it cannot “read all code”.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


ORG_DEFAULT = "cyberrangecz"

DOCS_DIR = Path(__file__).resolve().parents[1] / "docs"
ROLES_MD = DOCS_DIR / "repository-roles.md"
GRAPH_MMD = DOCS_DIR / "dependency-graph.mmd"
GRAPH_DOT = DOCS_DIR / "dependency-graph.dot"
ROLES_DOCX = DOCS_DIR / "CyberRangeCZ-Repository-Roles.docx"


def sh(cmd: list[str], *, check: bool = True, text: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, check=check, text=text, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def gh_api_json(args: list[str]) -> object:
    cp = sh(["gh", "api", *args])
    return json.loads(cp.stdout)


def gh_api_text(args: list[str]) -> str:
    cp = sh(["gh", "api", *args, "-H", "Accept: application/vnd.github.raw+json"])
    return cp.stdout


def safe(s: str | None) -> str:
    return (s or "").strip()


@dataclass(frozen=True)
class Repo:
    name: str
    html_url: str
    description: str
    default_branch: str
    archived: bool
    visibility: str


def list_repos(org: str) -> list[Repo]:
    # Use --paginate; emit NDJSON for robust parsing.
    cp = sh(
        [
            "gh",
            "api",
            f"orgs/{org}/repos",
            "--paginate",
            "--jq",
            r'.[] | {name, html_url, description, default_branch, archived, visibility} | @json',
        ]
    )
    repos: list[Repo] = []
    for line in cp.stdout.splitlines():
        if not line.strip():
            continue
        o = json.loads(line)
        repos.append(
            Repo(
                name=o["name"],
                html_url=o["html_url"],
                description=safe(o.get("description")),
                default_branch=o.get("default_branch") or "master",
                archived=bool(o.get("archived")),
                visibility=o.get("visibility") or "unknown",
            )
        )
    repos.sort(key=lambda r: r.name.lower())
    return repos


def get_languages(org: str, repo: str) -> dict[str, int]:
    try:
        return gh_api_json([f"repos/{org}/{repo}/languages"])  # type: ignore[return-value]
    except subprocess.CalledProcessError:
        return {}


def try_get_readme(org: str, repo: str) -> str:
    # Prefer the repo's canonical README endpoint.
    try:
        return gh_api_text([f"repos/{org}/{repo}/readme"])
    except subprocess.CalledProcessError:
        return ""


def try_get_file(org: str, repo: str, path: str) -> str:
    try:
        return gh_api_text([f"repos/{org}/{repo}/contents/{path}"])
    except subprocess.CalledProcessError:
        return ""


COMMON_FILES = [
    "pom.xml",
    "package.json",
    "go.mod",
    "Cargo.toml",
    "pyproject.toml",
    "requirements.txt",
    "Dockerfile",
    "docker-compose.yml",
    "Chart.yaml",
    "helm/Chart.yaml",
    "terraform/main.tf",
    "main.tf",
    "README.md",
]


def infer_role(repo: Repo) -> str:
    n = repo.name
    # High-signal known repos
    if n == "devops-helm":
        return "Helm-based hub to deploy/configure the platform on Kubernetes (services, training definitions, networking, PoC workflows)."
    if n == "devops-tf-deployment":
        return "Provisioning of cloud infrastructure (OpenStack/AWS) using Terraform/OpenTofu to support platform installs."
    if n == "tf-module-helm":
        return "Terraform module(s) for driving Helm-based platform deployments."
    if n == "terraform-provider-crczp":
        return "Terraform provider for interacting with CyberRangeCZ Platform APIs/resources."
    if n == "go-client":
        return "Go client SDK for CyberRangeCZ Platform APIs."
    if n == "docs":
        return "Source for official documentation site/content."
    if n == "issues":
        return "Central tracker for cross-repo issues and discussions."
    if n == ".github":
        return "Organization-wide GitHub configuration (community health files, templates, policies)."
    if n == "actions-templates":
        return "Reusable GitHub Actions workflow/action templates for org repositories."

    # Prefix-based heuristics
    if n.startswith("backend-"):
        if "sandbox" in n:
            return "Backend service for sandbox orchestration/lifecycle management."
        if "training-feedback" in n:
            return "Backend service capturing/serving training feedback and telemetry."
        if "answers" in n:
            return "Backend service for storing/validating trainee answers/flags."
        if "elasticsearch" in n:
            return "Elasticsearch integration service and/or document definitions."
        if "user-and-group" in n:
            return "Backend service for user/group management and related APIs."
        if "mitre" in n:
            return "Backend service exposing MITRE technique mapping/support."
        if "guacamole" in n:
            return "API layer/integration around Apache Guacamole for remote access."
        if "commons" in n or n.endswith("-lib") or n.endswith("-client"):
            return "Shared backend library used across services."
        return "Backend microservice/library used by the platform."

    if n.startswith("frontend-"):
        if "theme" in n:
            return "Shared UI theme/styles library for frontend apps."
        if "platform" in n:
            return "Primary platform frontend application."
        return "Frontend application/component library for platform UI."

    if n.startswith("tf-module-"):
        return "Reusable Terraform module used by platform deployment/provisioning."
    if n.startswith("terraform-"):
        if "topology" in n:
            return "Terraform topology/example for creating sandboxes or testing images."
        if "sandbox" in n:
            return "Terraform configuration/module wrapper for sandbox provisioning."
        return "Terraform configuration/examples related to the platform."

    if n.startswith("ansible-role-"):
        return "Reusable Ansible role used for configuring hosts/VMs in platform environments."
    if n.startswith("ansible-"):
        return "Ansible playbooks/stage definitions to prepare environments and run platform-related automation."

    if n.startswith("docker-"):
        if "builder" in n:
            return "Tooling to build/publish Docker images used by the platform."
        if "mirror" in n:
            return "Mirrors/pins third-party Docker dependencies for reproducible builds."
        return "Docker image or containerized utility used by platform/deployment pipelines."

    if n.startswith("image-"):
        return "Build recipes/assets for a specific VM/base image used in sandboxes."
    if n.startswith("images-"):
        return "Documentation/wiki-style content for image building and usage."
    if n.startswith("library-"):
        return "Reusable training/scenario library (topologies, content, and definitions)."

    return "Repository supporting the CyberRangeCZ ecosystem."


def category(repo_name: str) -> str:
    for prefix, cat in [
        ("devops-", "DevOps / platform deployment"),
        ("tf-module-", "Terraform modules"),
        ("terraform-", "Terraform (topologies/providers/examples)"),
        ("backend-", "Backend services & shared libs"),
        ("frontend-", "Frontend apps & UI libraries"),
        ("ansible-role-", "Ansible roles"),
        ("ansible-", "Ansible playbooks & stage definitions"),
        ("image-", "VM/base images"),
        ("images-", "Images documentation"),
        ("docker-", "Docker images & build tooling"),
        ("library-", "Training/scenario libraries"),
    ]:
        if repo_name.startswith(prefix):
            return cat
    if repo_name in {"docs", "issues", ".github", "actions-templates", "go-client", "terraform-provider-crczp"}:
        return "Core tooling & organization"
    return "Other"


REPO_REF_RE = re.compile(r"(?:github\\.com/|https?://github\\.com/)(cyberrangecz)/([A-Za-z0-9_.-]+)")


def extract_cross_repo_refs(text: str) -> set[str]:
    refs: set[str] = set()
    for m in REPO_REF_RE.finditer(text):
        refs.add(m.group(2))
    return refs


def top_languages(langs: dict[str, int], limit: int = 3) -> list[str]:
    if not langs:
        return []
    return [k for k, _ in sorted(langs.items(), key=lambda kv: kv[1], reverse=True)[:limit]]


def build_edges(repos: list[Repo], org: str) -> set[tuple[str, str, str]]:
    """Return edges (src, dst, reason). Best-effort: parse README + common manifests for explicit repo URLs."""
    repo_set = {r.name for r in repos}
    edges: set[tuple[str, str, str]] = set()

    for r in repos:
        blob_parts: list[str] = []
        readme = try_get_readme(org, r.name)
        if readme:
            blob_parts.append(readme)

        # Try a few common config files where git URLs may appear.
        for p in COMMON_FILES:
            if p.lower() == "readme.md":
                continue
            t = try_get_file(org, r.name, p)
            if t:
                blob_parts.append(t)

        blob = "\n\n".join(blob_parts)
        if not blob:
            continue

        for dep in extract_cross_repo_refs(blob):
            if dep in repo_set and dep != r.name:
                edges.add((r.name, dep, "explicit link (README/config)"))

    # Add a small number of architecture edges (heuristic) so graph is useful even if repos don't link each other.
    def add(src: str, dst: str, reason: str) -> None:
        if src in repo_set and dst in repo_set and src != dst:
            edges.add((src, dst, reason))

    # Deployment flows
    for r in repos:
        if r.name.startswith("backend-") or r.name.startswith("frontend-"):
            add("devops-helm", r.name, "deploys/service chart references (heuristic)")
    add("devops-tf-deployment", "tf-module-helm", "provisions + deploys (heuristic)")
    add("devops-tf-deployment", "tf-module-kubernetes-cluster", "cluster provisioning (heuristic)")
    add("devops-tf-deployment", "tf-module-openstack-base", "OpenStack primitives (heuristic)")
    add("devops-tf-deployment", "tf-module-images", "image provisioning (heuristic)")
    add("devops-tf-deployment", "tf-module-proxy-jump", "jump host provisioning (heuristic)")
    add("devops-tf-deployment", "tf-module-monitoring", "monitoring provisioning (heuristic)")

    # Common shared libs (heuristic)
    for svc in [r.name for r in repos if r.name.startswith("backend-")]:
        add(svc, "backend-security-commons", "shared library (heuristic)")
        add(svc, "backend-python-commons", "shared library (heuristic)")

    return edges


def write_roles_md(repos: list[Repo], org: str) -> None:
    from collections import defaultdict

    by_cat: dict[str, list[Repo]] = defaultdict(list)
    for r in repos:
        by_cat[category(r.name)].append(r)

    order = [
        "Core tooling & organization",
        "DevOps / platform deployment",
        "Terraform modules",
        "Terraform (topologies/providers/examples)",
        "Backend services & shared libs",
        "Frontend apps & UI libraries",
        "Ansible playbooks & stage definitions",
        "Ansible roles",
        "Docker images & build tooling",
        "VM/base images",
        "Images documentation",
        "Training/scenario libraries",
        "Other",
    ]

    lines: list[str] = []
    lines += [
        "# CyberRangeCZ repositories: roles & notes",
        "",
        "This is a best-effort scan of each repository’s *intent/role* based on:",
        "",
        "- GitHub description",
        "- README content (if present)",
        "- A small set of common manifest files (e.g., `pom.xml`, `package.json`, `go.mod`, `main.tf`, `Chart.yaml`, `Dockerfile`)",
        "",
        "It does **not** clone every repository or read every source file.",
        "",
    ]

    for cat in order:
        items = by_cat.get(cat, [])
        if not items:
            continue
        lines += [f"## {cat}", ""]
        for r in items:
            langs = get_languages(org, r.name)
            tl = top_languages(langs)
            readme = try_get_readme(org, r.name)
            role = infer_role(r)
            desc = safe(r.description)

            # pull a short excerpt from README (first non-empty paragraph)
            excerpt = ""
            if readme:
                for para in re.split(r"\n\s*\n", readme):
                    p = re.sub(r"\s+", " ", para).strip()
                    if p and not p.startswith("#") and len(p) >= 40:
                        excerpt = p[:280] + ("…" if len(p) > 280 else "")
                        break

            flags: list[str] = []
            if r.archived:
                flags.append("archived")
            if r.visibility and r.visibility.lower() != "public":
                flags.append(r.visibility.lower())

            flags_str = f" ({', '.join(flags)})" if flags else ""
            lines.append(f"### `{r.name}`{flags_str}")
            lines.append("")
            lines.append(f"- **URL**: {r.html_url}")
            if desc:
                lines.append(f"- **GitHub description**: {desc}")
            lines.append(f"- **Role**: {role}")
            if tl:
                lines.append(f"- **Primary languages (GitHub)**: {', '.join(tl)}")
            if excerpt:
                lines.append(f"- **README excerpt**: {excerpt}")
            lines.append("")

    ROLES_MD.write_text("\n".join(lines), encoding="utf-8")


def write_graph(edges: set[tuple[str, str, str]]) -> None:
    # Mermaid
    mmd: list[str] = []
    mmd.append("graph TD")
    for src, dst, reason in sorted(edges):
        # Mermaid label sanitization
        s = src.replace("-", "_").replace(".", "_")
        d = dst.replace("-", "_").replace(".", "_")
        mmd.append(f'  {s}["{src}"] -->|"{reason}"| {d}["{dst}"]')
    GRAPH_MMD.write_text("\n".join(mmd) + "\n", encoding="utf-8")

    # Graphviz DOT
    dot: list[str] = []
    dot.append('digraph cyberrangecz {')
    dot.append("  rankdir=LR;")
    dot.append('  node [shape=box, fontname="Helvetica"];')
    for src, dst, reason in sorted(edges):
        dot.append(f'  "{src}" -> "{dst}" [label="{reason}"];')
    dot.append("}")
    GRAPH_DOT.write_text("\n".join(dot) + "\n", encoding="utf-8")


def write_docx_from_md(md_path: Path, docx_path: Path) -> None:
    # Prefer pandoc if available; fallback to python-docx.
    try:
        sh(["pandoc", "--version"], check=True)
        sh(["pandoc", str(md_path), "-o", str(docx_path)], check=True)
        return
    except Exception:
        pass

    try:
        from docx import Document  # type: ignore
    except Exception:
        # Install locally into user site-packages; keeps repo clean.
        sh([sys.executable, "-m", "pip", "install", "--user", "python-docx"], check=True)
        from docx import Document  # type: ignore

    doc = Document()
    doc.add_heading("CyberRangeCZ repositories: roles & notes", level=1)
    text = md_path.read_text(encoding="utf-8")

    # Minimal markdown -> docx conversion: headings + bullets + paragraphs.
    for line in text.splitlines():
        if line.startswith("# "):
            doc.add_heading(line[2:].strip(), level=1)
        elif line.startswith("## "):
            doc.add_heading(line[3:].strip(), level=2)
        elif line.startswith("### "):
            doc.add_heading(line[4:].strip(), level=3)
        elif line.startswith("- "):
            doc.add_paragraph(line[2:].strip(), style="List Bullet")
        elif not line.strip():
            continue
        else:
            doc.add_paragraph(line.strip())

    doc.save(str(docx_path))


def main() -> int:
    org = os.environ.get("CYBERRANGECZ_ORG", ORG_DEFAULT)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    repos = list_repos(org)
    if not repos:
        print(f"No repos found for org {org}", file=sys.stderr)
        return 2

    write_roles_md(repos, org)
    edges = build_edges(repos, org)
    write_graph(edges)
    write_docx_from_md(ROLES_MD, ROLES_DOCX)

    print(f"Wrote: {ROLES_MD}")
    print(f"Wrote: {GRAPH_MMD}")
    print(f"Wrote: {GRAPH_DOT}")
    print(f"Wrote: {ROLES_DOCX}")
    print(f"Repos processed: {len(repos)}; edges: {len(edges)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

