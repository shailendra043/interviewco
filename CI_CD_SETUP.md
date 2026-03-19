# CI/CD Pipeline Documentation

## GitHub Actions Setup

This project includes a complete CI/CD pipeline for automated building and testing.

### Workflows

#### 1. **build.yml** - Build Windows EXE
Triggered by:
- Push to `main` or `develop` branches
- Git tags (v*)
- Pull requests
- Manual workflow dispatch

**Steps:**
1. ✅ Run tests
2. ✅ Build EXE with PyInstaller
3. ✅ Create portable ZIP
4. ✅ Create NSIS installer
5. ✅ Upload artifacts
6. ✅ Create GitHub release (on tagged push)

**Artifacts:**
- `InterviewHelperAI.exe` - Standalone executable
- `InterviewHelperAI-portable-*.zip` - Portable package
- `InterviewHelperAI-installer-*.exe` - Windows installer

#### 2. **test.yml** - Run Tests
Triggered by:
- Push to `main` or `develop`
- Pull requests
- Weekly schedule (Sunday)

**Steps:**
1. ✅ Run on multiple OS (Windows, Ubuntu, macOS)
2. ✅ Test Python 3.9, 3.10, 3.11
3. ✅ Run pytest
4. ✅ Code linting (flake8, black, isort)
5. ✅ Type checking (mypy)
6. ✅ Upload coverage to Codecov

---

## Local Building

### Quick Build

```bash
# Build everything (test, exe, zip, installer)
python build.py

# Build EXE only
python build.py --exe

# Skip tests
python build.py --skip-tests

# Clean artifacts
python build.py --clean
```

### Prerequisites

```bash
# Install build tools
pip install -r requirements.txt
pip install pyinstaller

# For NSIS installer (Windows only)
choco install nsis
```

### Build Steps

**Step 1: Clone and Setup**
```bash
git clone https://github.com/yourusername/interviewco.git
cd interviewco
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

**Step 2: Build Locally**
```bash
# Test
pytest tests/

# Build EXE
pyinstaller build_exe.spec

# Create ZIP
python build.py --zip

# Create installer (Windows only)
makensis installer.nsi
```

**Step 3: Package**
```bash
# All files end up in dist/, release/, and project root
ls dist/         # EXE files
ls release/      # ZIP and other distributions
ls *.exe         # Installers
```

---

## GitHub Release Setup

### Prerequisites

1. **Create GitHub repository**
   ```bash
   git init
   git remote add origin https://github.com/yourusername/interviewco.git
   ```

2. **Push code**
   ```bash
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git push -u origin main
   ```

3. **Create release**
   ```bash
   git tag v1.0.0
   git push origin v1.0.0
   ```

### Automatic Release

When you push a tag starting with `v` (e.g., `v1.0.0`):

1. GitHub Actions builds the project
2. Tests run first
3. EXE, ZIP, and installers are created
4. GitHub Release is automatically created
5. Files are attached to the release

---

## GitHub Secrets (Required for Advanced Features)

No secrets required for basic builds!

Optional secrets:
- `CODECOV_TOKEN` - For Codecov coverage reports
- `GITHUB_TOKEN` - Automatically provided

---

## Version Management

### Updating Version

Edit `setup.py`:
```python
setup(
    name="interviewco",
    version="1.1.0",  # Update this
    ...
)
```

Then create a release:
```bash
git tag v1.1.0
git push origin v1.1.0
```

---

## Build Artifacts

### EXE File
- **Name:** `InterviewHelperAI.exe`
- **Size:** ~100-200 MB
- **Features:** Single executable, no dependencies needed
- **Run:** Just double-click!

### Portable ZIP
- **Name:** `InterviewHelperAI-portable-{version}-windows.zip`
- **Contents:** EXE + config files + documentation
- **Use:** Extract and run anywhere

### Windows Installer
- **Name:** `InterviewHelperAI-installer-{version}.exe`
- **Features:** Standard Windows installer
- **Installs to:** `C:\Program Files\InterviewHelperAI`
- **Add:** Start menu shortcuts, uninstaller

---

## Distribution

### GitHub Releases
Releases are automatically created when you tag commits:
- All artifacts attached
- Release notes auto-generated
- Easy for users to download

### Direct Download
Users can download from:
- GitHub Releases page
- Artifacts from workflow runs (7 day retention)

### Website Download
Host the EXE on your website:
```html
<a href="releases/InterviewHelperAI.exe">Download EXE</a>
<a href="releases/InterviewHelperAI-portable.zip">Download Portable</a>
<a href="releases/InterviewHelperAI-installer.exe">Download Installer</a>
```

---

## Troubleshooting

### Build fails on GitHub Actions

1. Check workflow logs:
   - Go to GitHub → Actions
   - Click failed workflow
   - Expand failed step

2. Common issues:
   - **Import errors:** Add to `hiddenimports` in `build_exe.spec`
   - **Missing files:** Add to `datas` in `build_exe.spec`
   - **Test failures:** Fix code, push, workflow re-runs

### Local build fails

```bash
# Clean and rebuild
python build.py --clean
python build.py --skip-tests

# Or manually:
rm -rf dist/ build/
pyinstaller build_exe.spec
```

### EXE doesn't run

1. Check PyQt6 is installed: `pip install PyQt6`
2. Run with command line to see errors:
   ```cmd
   InterviewHelperAI.exe 2>&1
   ```
3. Update `hiddenimports` in spec file

---

## Advanced Configuration

### Modify Build Spec

Edit `build_exe.spec`:
```python
# Add more data files
datas += [
    ('assets/icons', 'assets/icons'),
    ('data/templates', 'data/templates'),
]

# Add more hidden imports
hiddenimports += [
    'your_module',
]

# Change icon
exe = EXE(
    ...
    icon='path/to/icon.ico',
)
```

### Modify Installer

Edit `installer.nsi`:
```nsi
; Change installation directory
InstallDir "$APPDATA\InterviewHelperAI"

; Add file associations
AssociateFringe ".iha" "InterviewHelperAI"

; Add registry entries
WriteRegStr HKCU "..." "Key" "Value"
```

### Modify Build Script

Edit `build.py`:
```python
class BuildManager:
    def custom_build_step(self):
        """Add custom build steps"""
        print("Running custom steps...")
        # Your code here
```

---

## Security

### Code Signing (Optional)

For production, sign your executables:

```bash
# Using Signtool (Windows)
signtool sign /f certificate.pfx /p password /t timestamp_url InterviewHelperAI.exe

# Using osslsigncode (cross-platform)
osslsigncode sign -pkcs12 cert.p12 -pass password ...
```

### API Keys

⚠️ **Never commit .env files!**
- .env is in .gitignore
- Users must create their own .env
- .env.example shows required keys

---

## Performance

### Build Time
- **EXE:** 2-3 minutes
- **ZIP:** 30 seconds
- **Installer:** 1 minute
- **Tests:** 1-2 minutes
- **Total:** ~5-10 minutes per full build

### File Sizes
- **EXE:** 100-200 MB
- **ZIP:** 90-150 MB
- **Installer:** 100-200 MB

---

## References

- [PyInstaller Documentation](https://pyinstaller.org/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [NSIS Documentation](https://nsis.sourceforge.io/)
- [softprops/action-gh-release](https://github.com/softprops/action-gh-release)

---

## Support

For CI/CD issues:
1. Check [GitHub Actions logs](https://github.com/yourusername/interviewco/actions)
2. Review [build.yml](.github/workflows/build.yml)
3. Test locally with `python build.py`
4. Review [PyInstaller docs](https://pyinstaller.org/)

---

**Last Updated:** March 19, 2026
