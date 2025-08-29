#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Quick Start Script for LogiTrack Linfox DataCore Insights
A simple way to get started with the project
"""

import os
import sys
import subprocess
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors gracefully"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        if e.stderr:
            print(f"Error details: {e.stderr}")
        return False

def check_prerequisites():
    """Check if required tools are installed"""
    print("🔍 Checking prerequisites...")
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 8):
        print("❌ Python 3.8+ is required")
        return False
    print(f"✅ Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    # Check if pip is available
    try:
        subprocess.run([sys.executable, "-m", "pip", "--version"], 
                      check=True, capture_output=True)
        print("✅ pip is available")
    except subprocess.CalledProcessError:
        print("❌ pip is not available")
        return False
    
    # Check if git is available
    try:
        subprocess.run(["git", "--version"], check=True, capture_output=True)
        print("✅ Git is available")
    except subprocess.CalledProcessError:
        print("⚠️  Git is not available (optional)")
    
    return True

def install_dependencies():
    """Install Python dependencies"""
    print("\n📦 Installing Python dependencies...")
    
    # Upgrade pip first
    run_command(f"{sys.executable} -m pip install --upgrade pip", "Upgrading pip")
    
    # Install requirements
    if not run_command(f"{sys.executable} -m pip install -r requirements.txt", 
                      "Installing project dependencies"):
        print("\n❌ Failed to install dependencies. Please check the error above.")
        print("You can try installing manually with: pip install -r requirements.txt")
        return False
    
    return True

def setup_project():
    """Set up the project structure and generate initial data"""
    print("\n🚀 Setting up project...")
    
    # Run the setup script
    if not run_command(f"{sys.executable} scripts/setup_project.py", "Running project setup"):
        print("\n❌ Project setup failed. Please check the error above.")
        return False
    
    return True

def run_demo():
    """Run a quick demo of the ETL pipeline"""
    print("\n🎯 Running ETL pipeline demo...")
    
    # Generate sample data
    if not run_command(f"{sys.executable} src/etl/main.py --generate-data", 
                      "Generating sample data"):
        print("⚠️  Sample data generation failed, but continuing...")
    
    # Run ETL pipeline
    if not run_command(f"{sys.executable} src/etl/main.py --run-pipeline", 
                      "Running ETL pipeline"):
        print("⚠️  ETL pipeline failed, but continuing...")
    
    print("\n✅ Demo completed!")

def show_next_steps():
    """Show what to do next"""
    print("\n" + "="*60)
    print("🎉 LogiTrack Linfox DataCore Insights is ready!")
    print("="*60)
    
    print("\n📚 What you can do next:")
    print("1. Explore the sample data: data/sample_data/")
    print("2. Check the processed data: data/processed/")
    print("3. Run the ETL pipeline: python src/etl/main.py --run-pipeline")
    print("4. Start streaming: python src/streaming/main.py --run-pipeline")
    print("5. Open Jupyter notebooks: jupyter notebook notebooks/")
    print("6. Read the documentation: docs/")
    
    print("\n🔧 Useful commands:")
    print("• Generate more data: python src/etl/main.py --generate-data")
    print("• Process specific data: python src/etl/main.py --input-dir data/sample_data --output-dir data/processed")
    print("• Simulate GPS stream: python src/streaming/main.py --simulate-stream --stream-duration 2")
    
    print("\n📖 Learn more:")
    print("• README.md - Project overview and architecture")
    print("• docs/etl_guide.md - ETL pipeline documentation")
    print("• notebooks/ - Interactive examples and demos")
    
    print("\n🚀 Happy coding with LogiTrack!")

def main():
    """Main quick start function"""
    print("🚀 LogiTrack Linfox DataCore Insights - Quick Start")
    print("=" * 60)
    
    # Check prerequisites
    if not check_prerequisites():
        print("\n❌ Prerequisites check failed. Please install the required tools and try again.")
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Dependency installation failed. Please check the error and try again.")
        sys.exit(1)
    
    # Setup project
    if not setup_project():
        print("\n❌ Project setup failed. Please check the error and try again.")
        sys.exit(1)
    
    # Run demo
    run_demo()
    
    # Show next steps
    show_next_steps()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)

