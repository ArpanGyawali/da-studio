# Survival channel — production repo

Real people, impossible situations, and the decision that decided everything.

## First-time setup (about 1 hour)

1. Unzip this folder somewhere sensible, open a terminal in it, and run:
   ```
   git init
   git add .
   git commit -m "Starter repo"
   ```
2. Copy `.env.example` to `.env` and add a free YouTube Data API v3 key
   (Google Cloud Console → new project → enable "YouTube Data API v3" → Credentials → Create API key).
3. Start Claude Code in this folder: `claude`
4. Install the official skills (inside Claude Code):
   ```
   /plugin install skill-creator@claude-plugins-official
   ```
   and in your terminal (needs Node.js):
   ```
   npx skills add remotion-dev/skills
   ```
5. The six channel skills are already in `.claude/skills/` and load automatically in this folder.
6. Optional MCP servers (read their code first; they are community projects):
   - YouTube Data API: github.com/ZubeidHendricks/youtube-mcp-server
   - Wikipedia: github.com/Rudra-ravi/wikipedia-mcp
   Ask Claude Code: "Read the README of <repo> and add it as an MCP server for this project, using YOUTUBE_API_KEY from .env."
7. Free tools to install on your laptop: DaVinci Resolve (free), whisper.cpp, Blender + BlenderGIS, QGIS, Python 3.11+, Node.js LTS.
8. Download the Himalayan Database (free, Windows) from himalayandatabase.com and put its data files in `data/raw/himalayan-db/`.

## Your first session in Claude Code

Paste these one at a time:

1. "Read CLAUDE.md and the skills in .claude/skills. Tell me anything unclear or missing before we start."
2. "Set up a Python venv and a Remotion project in /remotion with one reusable template: an animated timeline that marks a turnaround time against arrival times."
3. "Run topic-scout on backlog/topics.csv."
4. "Run story-dossier for everest-1996 as episode 01."

## Weekly loop
topic-scout (Sun) → story-dossier → lens-finder → script-writer → your rewrite → fact-check → record → visuals → edit → shorts-cutter → schedule.

See CLAUDE.md for the house rules.
