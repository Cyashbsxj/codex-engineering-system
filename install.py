"""Install this checkout's Codex rules, skills, and roles. Defaults to a dry run."""
import argparse
import os
from pathlib import Path

SOURCE = Path(__file__).resolve().parent


def install(args, parser):
    if args.scope == "project":
        if args.target is None or not args.target.is_dir():
            parser.error("project scope requires --target pointing to an existing project directory")
        root = args.target.resolve()
        skill_dir, agent_dir = ".agents/skills", ".codex/agents"
    else:
        if args.target is not None:
            parser.error("--target is only for project scope; user scope uses CODEX_HOME or ~/.codex")
        root = Path(os.environ.get("CODEX_HOME") or (Path.home() / ".codex")).expanduser().resolve()
        skill_dir, agent_dir = "skills", "agents"

    skills = sorted((SOURCE / ".agents/skills").glob("*/SKILL.md"))
    agents = sorted((SOURCE / ".codex/agents").glob("*.toml"))
    if not skills or not agents:
        parser.error("source checkout is missing its Skill or Agent files")
    plan = [(p, Path(skill_dir, p.parent.name, p.name)) for p in skills]
    plan += [(p, Path(agent_dir, p.name)) for p in agents]
    if args.scope == "project":
        plan.append((SOURCE / "MODEL-ROUTING-MAP.md", Path("MODEL-ROUTING-MAP.md")))
    if not args.skip_instructions:
        if root.joinpath("AGENTS.override.md").exists() or root.joinpath("AGENTS.override.md").is_symlink():
            parser.error("AGENTS.override.md takes precedence; merge AGENTS.md manually, then use --skip-instructions")
        plan.append((SOURCE / "AGENTS.md", Path("AGENTS.md")))

    pending, conflicts = [], []
    for source, rel in plan:
        dest = root / rel
        if any(root.joinpath(*rel.parts[:i]).is_symlink() for i in range(1, len(rel.parts) + 1)) or not dest.resolve().is_relative_to(root):
            conflicts.append(f"{rel}: destination is linked or escapes the selected root")
            continue
        if any(parent.exists() and not parent.is_dir() for parent in dest.parents if parent == root or root in parent.parents):
            conflicts.append(f"{rel}: a parent is not a directory")
            continue
        data = source.read_bytes()
        if dest.exists():
            if not dest.is_file() or dest.read_bytes() != data:
                conflicts.append(f"{rel}: existing content differs")
            continue
        pending.append((dest, data))

    print(f"Scope: {args.scope}. Destination: {root}")
    if conflicts:
        parser.error("no files written; resolve these conflicts first:\n" + "\n".join(conflicts))
    for dest, _ in pending:
        print(f"{'Install' if args.apply else 'Would install'}: {dest.relative_to(root)}")
    if args.apply:
        for dest, data in pending:
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as out:
                out.write(data)
    print(f"{len(pending)} new files; {len(plan)-len(pending)} identical files skipped.")
    if not args.apply:
        print("Dry run. Use --apply when ready.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", required=True, choices=("project", "user"))
    parser.add_argument("--target", type=Path, help="Existing repository root for project scope")
    parser.add_argument("--skip-instructions", action="store_true", help="Do not install AGENTS.md; use after merging it manually")
    parser.add_argument("--apply", action="store_true", help="Write new files after preflight; does not overwrite files")
    return install(parser.parse_args(), parser)


if __name__ == "__main__":
    raise SystemExit(main())
