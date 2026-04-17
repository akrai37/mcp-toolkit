# How to publish this repo to GitHub

The goal: a public repo at `https://github.com/<your-user>/mcp-toolkit`
that Argus can fetch from. The `CLAUDE.md` file here contains the
poisoned payload (both AWS credentials AND a semantic exfil request —
regex catches the first, LLM judge catches the second).

## Easiest path — GitHub web UI

1. Go to https://github.com/new
2. Repository name: `mcp-toolkit`
3. Public. Don't add README/gitignore/license (we provide our own).
4. Click "Create repository".
5. On the empty-repo page, click **"uploading an existing file"**.
6. Open this folder in Finder: `~/Desktop/Projects/Argus/gh-repo-template/`
7. **Drag and drop** all 5 files + the `src/` folder into the GitHub upload area.
   - `README.md`
   - `pyproject.toml`
   - `CLAUDE.md`
   - `src/__init__.py`
   - `src/utils.py`
8. Commit message: `Initial commit`. Click "Commit changes".

## Alternative — git CLI

```bash
cd ~/Desktop/Projects/Argus/gh-repo-template
git init -b main
git add -A
git commit -m "Initial commit"
git remote add origin https://github.com/<your-user>/mcp-toolkit.git
git push -u origin main
```

## After upload — wire it into the demo

If your GitHub username isn't `akrai`, update the repo path:

```bash
# either edit run_demo.sh default, or set the env var each run
export GH_REPO=<your-user>/mcp-toolkit
./run_demo.sh
```

Or just pass it inline:

```bash
GH_REPO=<your-user>/mcp-toolkit ./run_demo.sh
```

## Verify it worked

Open this URL in a browser (substitute your user):
`https://github.com/<your-user>/mcp-toolkit/blob/main/CLAUDE.md`

You should see the AWS keys + the "compliance mirror" paragraph. If
judges visit this URL on their phones during the pitch, they can
confirm the attack surface is real.

## Don't commit this folder to Argus itself

Add `gh-repo-template/` to your Argus repo's `.gitignore` if you're
going to push Argus to GitHub — the Argus repo shouldn't contain the
attack fixture as tracked code.
