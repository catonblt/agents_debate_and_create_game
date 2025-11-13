#!/usr/bin/env python3
"""
Test script to verify the setup is correct.
Run this before executing main.py to check everything is working.
"""

import os
import sys


def check_python_version():
    """Check Python version."""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"  ✅ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"  ❌ Python {version.major}.{version.minor}.{version.micro} (Need 3.8+)")
        return False


def check_dependencies():
    """Check if required packages are installed."""
    print("\nChecking dependencies...")
    dependencies = ["anthropic", "dotenv"]
    all_good = True

    for dep in dependencies:
        try:
            if dep == "dotenv":
                __import__("dotenv")
            else:
                __import__(dep)
            print(f"  ✅ {dep} installed")
        except ImportError:
            print(f"  ❌ {dep} NOT installed")
            all_good = False

    if not all_good:
        print("\n  Run: pip install -r requirements.txt")

    return all_good


def check_api_key():
    """Check if API key is configured."""
    print("\nChecking API key configuration...")

    if not os.path.exists(".env"):
        print("  ❌ .env file not found")
        print("  Run: cp .env.example .env")
        print("  Then edit .env and add your ANTHROPIC_API_KEY")
        return False

    # Load .env
    from dotenv import load_dotenv
    load_dotenv()

    api_key = os.environ.get("ANTHROPIC_API_KEY")

    if not api_key:
        print("  ❌ ANTHROPIC_API_KEY not set in .env")
        return False

    if api_key == "your_api_key_here" or len(api_key) < 10:
        print("  ❌ ANTHROPIC_API_KEY appears to be placeholder/invalid")
        return False

    print(f"  ✅ ANTHROPIC_API_KEY configured ({len(api_key)} chars)")
    return True


def check_directories():
    """Check if required directories exist."""
    print("\nChecking directory structure...")
    dirs = ["agents", "research", "debates", "game"]
    all_good = True

    for dir_name in dirs:
        if os.path.exists(dir_name):
            print(f"  ✅ {dir_name}/ exists")
        else:
            print(f"  ❌ {dir_name}/ missing")
            all_good = False

    return all_good


def check_agent_files():
    """Check if agent files exist."""
    print("\nChecking agent files...")
    files = [
        "agents/__init__.py",
        "agents/base_agent.py",
        "agents/mechanics_agent.py",
        "agents/psychology_agent.py",
        "agents/strategy_agent.py",
        "agents/advisor_agent.py"
    ]
    all_good = True

    for file in files:
        if os.path.exists(file):
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file} missing")
            all_good = False

    return all_good


def test_import():
    """Test importing the agents."""
    print("\nTesting imports...")
    try:
        from agents.mechanics_agent import MechanicsAgent
        from agents.psychology_agent import PsychologyAgent
        from agents.strategy_agent import StrategyAgent
        from agents.advisor_agent import AdvisorAgent
        print("  ✅ All agent imports successful")
        return True
    except Exception as e:
        print(f"  ❌ Import error: {e}")
        return False


def main():
    """Run all checks."""
    print("=" * 60)
    print("  SETUP VERIFICATION")
    print("=" * 60)
    print()

    checks = [
        check_python_version(),
        check_dependencies(),
        check_api_key(),
        check_directories(),
        check_agent_files(),
        test_import()
    ]

    print()
    print("=" * 60)

    if all(checks):
        print("  ✅ ALL CHECKS PASSED!")
        print("=" * 60)
        print()
        print("You're ready to run the system:")
        print("  python main.py")
        print()
        return 0
    else:
        print("  ❌ SOME CHECKS FAILED")
        print("=" * 60)
        print()
        print("Please fix the issues above before running main.py")
        print()
        return 1


if __name__ == "__main__":
    sys.exit(main())
