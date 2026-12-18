# CLAUDE.md

## What this is
AgentForge: an AI dev team that works a product backlog in Scrum sprints. A learning project, built step by step. Two independent pieces so far:
- `agents/rawloop/`: hand-written agent loop (Python, stdlib only)
- `app/`: TypeScript Express service

`docs/learning-log.md` is the owner's own notes. Don't write or rewrite entries unless asked.

## Environment rules
- Windows 11, PowerShell. Chain commands with `;`, not `&&`.
- No paid APIs or API keys. LLM calls go to local Ollama (`http://localhost:11434`, `qwen3:8b`); start it with `ollama serve`.

## agents/rawloop
```powershell
python agents/rawloop/agent.py
cd agents/rawloop; python -m unittest discover -s sandbox
```
- `sandbox/` is the fixture the agent debugs. The bug in `mathutils.average` is intentional: don't fix it unless asked.
- Sandbox tests import by bare name (`from mathutils import ...`); no `__init__.py`.

## app/ (Express 5, ESM, Node >= 26)
Run from `app/`:
```powershell
npm run dev        # tsx watch, PORT default 3000
npm test           # vitest run
npm run typecheck  # tsc --noEmit (src + test)
npm run build      # tsc -p tsconfig.build.json -> dist/
```
- `src/app.ts` builds and exports `app` and never listens; only `src/server.ts` calls `listen()`. Tests use supertest on `app`. Keep that split.
- NodeNext + `verbatimModuleSyntax`: relative imports need `.js`, and type-only imports use `import type`.
- Before saying a change is done, run `npm run typecheck` and `npm test`.

## Conventions
- Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`), linear history on `main`.
- Ignore `.github/modernize/.runtime/` (VS Code extension output).