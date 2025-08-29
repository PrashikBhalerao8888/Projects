#!/usr/bin/env python3
"""
Project Setup Script for LogiTrack Linfox DataCore Insights
Initializes project structure and generates initial data
"""

import os
import sys
from pathlib import Path
import subprocess
import shutil

def create_directory_structure():
    """Create the complete project directory structure"""
    directories = [
        "data/sample_data",
        "data/processed",
        "data/streaming",
        "data/streaming_processed",
        "logs",
        "notebooks",
        "tests",
        "docs"
    ]
    
    print("Creating directory structure...")
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"  ✓ Created: {directory}")

def create_init_files():
    """Create __init__.py files for Python packages"""
    init_dirs = [
        "src",
        "src/utils",
        "src/etl",
        "src/streaming",
        "src/data_models",
        "src/monitoring",
        "tests"
    ]
    
    print("\nCreating Python package init files...")
    for init_dir in init_dirs:
        init_file = Path(init_dir) / "__init__.py"
        if not init_file.exists():
            init_file.touch()
            print(f"  ✓ Created: {init_file}")

def install_dependencies():
    """Install Python dependencies"""
    print("\nInstalling Python dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True, capture_output=True)
        print("  ✓ Dependencies installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"  ✗ Failed to install dependencies: {e}")
        print("  Please run 'pip install -r requirements.txt' manually")

def generate_sample_data():
    """Generate initial sample data"""
    print("\nGenerating sample data...")
    try:
        # Import and run data generator
        sys.path.append(str(Path("src")))
        from utils.data_generator import LogisticsDataGenerator
        
        generator = LogisticsDataGenerator(seed=42)
        
        # Generate smaller dataset for initial setup
        counts = {
            'warehouses': 3,
            'drivers': 10,
            'fleet': 25,
            'customers': 50,
            'suppliers': 25,
            'shipments': 200,
            'gps_tracking': 500,
            'routes': 100,
            'inventory': 500,
            'maintenance': 75,
            'fuel_transactions': 200
        }
        
        all_data = generator.generate_all_data(counts)
        generator.save_to_csv(all_data, "data/sample_data")
        
        total_records = sum(len(data) for data in all_data.values())
        print(f"  ✓ Generated {total_records} sample records")
        
    except Exception as e:
        print(f"  ✗ Failed to generate sample data: {e}")
        print("  You can generate data later using: python src/etl/main.py --generate-data")

def create_git_repo():
    """Initialize Git repository if not already present"""
    if not Path(".git").exists():
        print("\nInitializing Git repository...")
        try:
            subprocess.run(["git", "init"], check=True, capture_output=True)
            subprocess.run(["git", "add", "."], check=True, capture_output=True)
            subprocess.run(["git", "commit", "-m", "Initial commit: LogiTrack Linfox DataCore Insights"], 
                          check=True, capture_output=True)
            print("  ✓ Git repository initialized")
        except subprocess.CalledProcessError:
            print("  ⚠ Git not available or failed to initialize")
    else:
        print("\nGit repository already exists")

def create_sample_notebooks():
    """Create sample Jupyter notebooks"""
    notebooks_dir = Path("notebooks")
    
    # Sample ETL notebook
    etl_notebook = notebooks_dir / "01_etl_pipeline_demo.ipynb"
    if not etl_notebook.exists():
        etl_notebook_content = '''{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# LogiTrack ETL Pipeline Demo\\n",
    "\\n",
    "This notebook demonstrates the ETL pipeline functionality for LogiTrack Linfox DataCore Insights."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Import required modules\\n",
    "import sys\\n",
    "sys.path.append('../src')\\n",
    "\\n",
    "from utils.config_manager import ConfigManager\\n",
    "from etl.spark_session import SparkSessionManager\\n",
    "from etl.data_ingestion import DataIngestion"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Initialize configuration and Spark\\n",
    "config_manager = ConfigManager('../config')\\n",
    "spark_manager = SparkSessionManager(config_manager)\\n",
    "spark = spark_manager.create_spark_session('Notebook Demo')\\n",
    "\\n",
    "print(f'Spark version: {spark.version}')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": [
    "# Read sample data\\n",
    "data_ingestion = DataIngestion(spark)\\n",
    "shipments_df = data_ingestion.read_csv('../data/sample_data/shipments.csv')\\n",
    "\\n",
    "print(f'Total shipments: {shipments_df.count()}')\\n",
    "shipments_df.show(5)"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 4
}'''
        
        with open(etl_notebook, 'w') as f:
            f.write(etl_notebook_content)
        print("  ✓ Created sample ETL notebook")

def create_documentation():
    """Create initial documentation files"""
    docs_dir = Path("docs")
    
    # ETL Guide
    etl_guide = docs_dir / "etl_guide.md"
    if not etl_guide.exists():
        etl_guide_content = """# ETL Pipeline Guide

## Overview
The ETL pipeline processes logistics data from various sources and transforms it into analytics-ready formats.

## Usage

### Generate Sample Data
```bash
python src/etl/main.py --generate-data
```

### Run ETL Pipeline
```bash
python src/etl/main.py --run-pipeline
```

### Process Specific Data
```bash
python src/etl/main.py --input-dir data/sample_data --output-dir data/processed
```

## Data Types
- **Shipments**: Delivery tracking and performance metrics
- **Fleet**: Vehicle information and maintenance status
- **GPS Tracking**: Real-time location and telemetry data
- **Routes**: Transportation planning and execution
- **Inventory**: Warehouse stock levels and management

## Output Formats
- Processed data is saved in Parquet format for optimal performance
- Data quality validation is performed during processing
- Transformations add business metrics and insights
"""
        
        with open(etl_guide, 'w') as f:
            f.write(etl_guide_content)
        print("  ✓ Created ETL guide documentation")

def main():
    """Main setup function"""
    print("🚀 Setting up LogiTrack Linfox DataCore Insights Project")
    print("=" * 60)
    
    # Create directory structure
    create_directory_structure()
    
    # Create Python package files
    create_init_files()
    
    # Install dependencies
    install_dependencies()
    
    # Generate sample data
    generate_sample_data()
    
    # Create sample notebooks
    create_sample_notebooks()
    
    # Create documentation
    create_documentation()
    
    # Initialize Git repository
    create_git_repo()
    
    print("\n" + "=" * 60)
    print("✅ Project setup completed successfully!")
    print("\nNext steps:")
    print("1. Review the generated sample data in data/sample_data/")
    print("2. Run the ETL pipeline: python src/etl/main.py --run-pipeline")
    print("3. Start the streaming pipeline: python src/streaming/main.py --run-pipeline")
    print("4. Explore the Jupyter notebooks in notebooks/")
    print("5. Check the documentation in docs/")
    print("\nHappy coding! 🎉")

if __name__ == "__main__":
    main()

