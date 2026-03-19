#!/usr/bin/env python3
"""
Build script for creating executable and distributable packages
Supports: EXE, ZIP, MSI installer
"""

import os
import shutil
import subprocess
import sys
import platform
from pathlib import Path


class BuildManager:
    """Manage build process"""
    
    def __init__(self):
        self.root = Path(__file__).parent
        self.dist_dir = self.root / "dist"
        self.build_dir = self.root / "build"
        self.release_dir = self.root / "release"
        
    def clean(self):
        """Clean build artifacts"""
        print("🧹 Cleaning build artifacts...")
        for directory in [self.dist_dir, self.build_dir]:
            if directory.exists():
                shutil.rmtree(directory)
                print(f"   Removed {directory}")
    
    def setup_environment(self):
        """Setup build environment"""
        print("⚙️  Setting up environment...")
        
        # Install build dependencies
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pyinstaller"], check=True)
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements.txt"], check=True)
        print("   ✓ Dependencies installed")
    
    def build_exe(self):
        """Build executable using PyInstaller"""
        print("🔨 Building EXE with PyInstaller...")
        
        if not (self.root / "build_exe.spec").exists():
            print("   ✗ build_exe.spec not found")
            return False
        
        cmd = [
            sys.executable,
            "-m", "PyInstaller",
            str(self.root / "build_exe.spec"),
            "--distpath", str(self.dist_dir),
            "--buildpath", str(self.build_dir),
        ]
        
        result = subprocess.run(cmd, cwd=str(self.root))
        if result.returncode == 0:
            exe_path = self.dist_dir / "InterviewHelperAI.exe"
            if exe_path.exists():
                print(f"   ✓ EXE created: {exe_path}")
                return True
        
        print("   ✗ Build failed")
        return False
    
    def create_portable_zip(self):
        """Create portable ZIP distribution"""
        print("📦 Creating portable ZIP...")
        
        if not self.release_dir.exists():
            self.release_dir.mkdir()
        
        # Copy files to release directory
        exe_path = self.dist_dir / "InterviewHelperAI.exe"
        if exe_path.exists():
            shutil.copy(exe_path, self.release_dir / "InterviewHelperAI.exe")
        
        files_to_copy = [".env.example", "README.md", "GETTING_STARTED.md"]
        for file in files_to_copy:
            src = self.root / file
            if src.exists():
                shutil.copy(src, self.release_dir / file)
        
        # Create ZIP
        version = self._get_version()
        zip_name = f"InterviewHelperAI-portable-{version}-windows"
        zip_path = self.release_dir / zip_name
        
        shutil.make_archive(str(zip_path), 'zip', str(self.release_dir))
        print(f"   ✓ ZIP created: {zip_path}.zip")
    
    def build_installer(self):
        """Build Windows installer with NSIS"""
        print("📥 Building NSIS installer...")
        
        if platform.system() != "Windows":
            print("   ⚠️  NSIS installer only works on Windows")
            return False
        
        # Check if NSIS is installed
        nsis_path = Path("C:\\Program Files (x86)\\NSIS\\makensis.exe")
        if not nsis_path.exists():
            nsis_path = Path("C:\\Program Files\\NSIS\\makensis.exe")
        
        if not nsis_path.exists():
            print("   ⚠️  NSIS not found. Install with: choco install nsis")
            return False
        
        version = self._get_version()
        cmd = [str(nsis_path), f"/DVERSION={version}", str(self.root / "installer.nsi")]
        
        result = subprocess.run(cmd, cwd=str(self.root))
        if result.returncode == 0:
            installer_path = self.root / f"InterviewHelperAI-installer-{version}.exe"
            if installer_path.exists():
                print(f"   ✓ Installer created: {installer_path}")
                return True
        
        print("   ✗ Installer build failed")
        return False
    
    def run_tests(self):
        """Run test suite"""
        print("🧪 Running tests...")
        
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pytest", "pytest-cov"], check=True)
        
        result = subprocess.run([sys.executable, "-m", "pytest", "tests/", "-v"], cwd=str(self.root))
        
        if result.returncode == 0:
            print("   ✓ All tests passed")
            return True
        else:
            print("   ✗ Tests failed")
            return False
    
    def _get_version(self):
        """Extract version from setup.py"""
        setup_file = self.root / "setup.py"
        if setup_file.exists():
            with open(setup_file) as f:
                for line in f:
                    if "version=" in line:
                        version = line.split('version="')[1].split('"')[0]
                        return version
        return "1.0.0"
    
    def build_all(self, skip_tests=False):
        """Build everything"""
        print("=" * 60)
        print("InterviewHelperAI Build System")
        print("=" * 60)
        
        self.clean()
        self.setup_environment()
        
        if not skip_tests:
            if not self.run_tests():
                print("\n❌ Build failed: Tests did not pass")
                return False
        
        if not self.build_exe():
            print("\n❌ Build failed: EXE creation failed")
            return False
        
        self.create_portable_zip()
        
        if platform.system() == "Windows":
            self.build_installer()
        
        print("\n" + "=" * 60)
        print("✅ Build complete!")
        print("=" * 60)
        print(f"📦 Output: {self.release_dir}")
        print(f"   - EXE: {self.dist_dir / 'InterviewHelperAI.exe'}")
        print(f"   - ZIP: {self.release_dir}/*.zip")
        if platform.system() == "Windows":
            print(f"   - MSI: {self.root / 'InterviewHelperAI-installer-*.exe'}")
        
        return True


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Build InterviewHelperAI")
    parser.add_argument("--clean", action="store_true", help="Clean build artifacts")
    parser.add_argument("--exe", action="store_true", help="Build EXE only")
    parser.add_argument("--zip", action="store_true", help="Create ZIP only")
    parser.add_argument("--installer", action="store_true", help="Build installer only")
    parser.add_argument("--all", action="store_true", default=True, help="Build all (default)")
    parser.add_argument("--skip-tests", action="store_true", help="Skip running tests")
    
    args = parser.parse_args()
    
    builder = BuildManager()
    
    if args.clean:
        builder.clean()
    elif args.exe:
        builder.setup_environment()
        builder.build_exe()
    elif args.zip:
        builder.create_portable_zip()
    elif args.installer:
        builder.build_installer()
    else:
        builder.build_all(skip_tests=args.skip_tests)


if __name__ == "__main__":
    main()
