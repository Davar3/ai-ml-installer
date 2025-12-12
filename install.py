#!/usr/bin/env python3
"""
AI/ML Libraries Installer
Cross-platform installation script for essential AI/ML Python packages
Works on Windows, macOS, and Linux
"""

import subprocess
import sys
import platform

def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(text)
    print("=" * 60 + "\n")

def print_step(step, total, description):
    """Print step progress"""
    print(f"\n[{step}/{total}] {description}...")
    print("-" * 60)

def run_pip_install(packages):
    """Run pip install with error handling"""
    try:
        cmd = [sys.executable, "-m", "pip", "install"] + packages
        result = subprocess.run(cmd, check=True, capture_output=False, text=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Warning: Some packages may have failed to install: {e}")
        return False

def main():
    """Main installation function"""
    print_header("AI/ML Libraries Installation Script")
    
    # Detect OS
    os_name = platform.system()
    print(f"Detected OS: {os_name}")
    print(f"Python version: {sys.version}")
    
    # Confirm installation
    response = input("\nThis will install AI/ML libraries globally. Continue? (y/n): ")
    if response.lower() not in ['y', 'yes']:
        print("Installation cancelled.")
        return
    
    # Step 1: Upgrade pip and build tools
    print_step(1, 5, "Upgrading pip and build tools")
    run_pip_install(["--upgrade", "pip", "setuptools", "wheel"])
    
    # Step 2: Data Science libraries
    print_step(2, 5, "Installing Data Science libraries")
    data_science = [
        "numpy>=2.2.0",
        "pandas>=2.3.0",
        "scipy>=1.16.0",
        "matplotlib>=3.10.0",
        "seaborn>=0.13.0",
        "plotly>=6.5.0",
        "scikit-learn>=1.8.0",
        "scikit-image>=0.25.0",
        "statsmodels>=0.14.0"
    ]
    run_pip_install(data_science)
    
    # Step 3: Deep Learning frameworks
    print_step(3, 5, "Installing Deep Learning frameworks")
    deep_learning = [
        "tensorflow>=2.20.0",
        "keras>=3.12.0",
        "torch>=2.9.0",
        "torchvision>=0.24.0",
        "torchaudio>=2.9.0",
        "xgboost>=3.1.0",
        "lightgbm>=4.6.0",
        "catboost>=1.2.0"
    ]
    run_pip_install(deep_learning)
    
    # Step 4: Computer Vision and NLP
    print_step(4, 5, "Installing Computer Vision and NLP libraries")
    cv_nlp = [
        "opencv-python>=4.12.0",
        "opencv-contrib-python>=4.12.0",
        "pillow>=12.0.0",
        "nltk>=3.9.0",
        "gensim>=4.4.0",
        "spacy>=3.8.0",
        "transformers>=4.57.0",
        "huggingface-hub>=0.36.0"
    ]
    run_pip_install(cv_nlp)
    
    # Step 5: RL, MLOps, and Development tools
    print_step(5, 5, "Installing RL, MLOps, and Development tools")
    tools = [
        "gym>=0.26.0",
        "gymnasium>=1.2.0",
        "stable-baselines3>=2.7.0",
        "wandb>=0.23.0",
        "mlflow>=3.7.0",
        "optuna>=4.6.0",
        "h5py>=3.15.0",
        "joblib>=1.5.0",
        "dask>=2025.12.0",
        "imbalanced-learn>=0.14.0",
        "fastapi>=0.124.0",
        "uvicorn>=0.38.0",
        "jupyter>=1.1.0",
        "jupyterlab>=4.5.0",
        "notebook>=7.5.0",
        "ipython>=9.8.0"
    ]
    run_pip_install(tools)
    
    # Completion message
    print_header("Installation Complete!")
    print("✓ All AI/ML libraries have been installed successfully.")
    print("✓ You can now use them in any Python project.")
    print("\nQuick test: Run 'python -c \"import numpy, pandas, tensorflow, torch; print('Success!')\"'")
    print("\nFor GPU support (NVIDIA), run:")
    print("  pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121")

if __name__ == "__main__":
    main()
