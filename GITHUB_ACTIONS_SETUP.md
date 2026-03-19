# How to Set Up GitHub Actions CI/CD

## 5-Minute Setup Guide

### Step 1: Initialize Git (If Not Done)
```bash
cd interviewco
git init
git add .
git commit -m "Initial commit with CI/CD setup"
```

### Step 2: Create GitHub Repository
1. Go to [GitHub.com](https://github.com/new)
2. Create new repository: `interviewco`
3. Don't initialize with README (you already have one)
4. Click "Create repository"

### Step 3: Push Code
```bash
git remote add origin https://github.com/YOUR_USERNAME/interviewco.git
git branch -M main
git push -u origin main
```

### Step 4: Verify Workflows
1. Go to your repository on GitHub
2. Click **"Actions"** tab
3. You should see two workflows:
   - **Build Windows EXE**
   - **Run Tests**

### Step 5: Create Your First Release
```bash
git tag v1.0.0
git push origin v1.0.0
```

GitHub Actions will automatically:
- Run tests
- Build EXE
- Create ZIP
- Build installer
- Create GitHub Release
- Attach files

Done! 🎉

---

## File Structure

```
.github/workflows/
├── build.yml          ← Main CI/CD pipeline (EXE building)
└── test.yml           ← Test pipeline (pytest, linting)

build.py               ← Local build script
build_exe.spec         ← PyInstaller configuration
installer.nsi          ← NSIS installer script
.gitignore            ← What to exclude from git
```

---

## What Gets Built

When you push a tag (release):

| Artifact | Purpose | Size |
|----------|---------|------|
| InterviewHelperAI.exe | Standalone executable | 100-200 MB |
| InterviewHelperAI-portable.zip | Portable package | 90-150 MB |
| InterviewHelperAI-installer.exe | Windows installer | 100-200 MB |

---

## Running Workflows

### Automatic (No Action Needed)
- ✅ Runs on every push to `main` or `develop`
- ✅ Runs on every pull request
- ✅ Runs on tag creation (v*)

### Manual Trigger
1. Go to **Actions** tab
2. Select **Build Windows EXE**
3. Click **Run workflow**
4. Choose branch
5. Click **Run workflow**

---

## Downloading Builds

### From GitHub Releases
```
https://github.com/YOUR_USERNAME/interviewco/releases
```

### From Workflow Artifacts
1. Go to Actions → Workflow run
2. Scroll to "Artifacts"
3. Download directly

---

## Adding Status Badges

Add to your README.md:

```markdown
![Build Status](https://github.com/YOUR_USERNAME/interviewco/workflows/Build%20Windows%20EXE/badge.svg)
![Tests](https://github.com/YOUR_USERNAME/interviewco/workflows/Run%20Tests/badge.svg)
```

---

## Troubleshooting

### Workflow Not Triggering
- Check workflows are enabled: Settings → Actions
- Check branch protection rules
- Ensure files are committed

### Build Fails
1. Check workflow logs (Actions → Workflow)
2. Look for error message
3. Common fixes:
   - Update `build_exe.spec` with missing imports
   - Check `hiddenimports` list
   - Run `python build.py` locally to test

### Tests Fail
- Fix code locally
- Push changes
- Workflow re-runs automatically

---

## Next Steps

1. ✅ Push code to GitHub
2. ✅ Create a tag: `git tag v1.0.0 && git push origin v1.0.0`
3. ✅ Watch Actions build automatically
4. ✅ Download from Releases

---

See [CI_CD_SETUP.md](CI_CD_SETUP.md) for detailed documentation.
