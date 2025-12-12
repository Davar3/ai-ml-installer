# AI/ML Libraries Installation Script for PowerShell
# Run this script to install all essential AI/ML libraries

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "AI/ML Libraries Installation Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "This script will install all essential AI/ML libraries globally" -ForegroundColor Yellow
Write-Host ""
Read-Host "Press Enter to continue"

Write-Host ""
Write-Host "[1/5] Upgrading pip and build tools..." -ForegroundColor Green
python -m pip install --upgrade pip setuptools wheel

Write-Host ""
Write-Host "[2/5] Installing Data Science libraries..." -ForegroundColor Green
pip install numpy pandas scipy matplotlib seaborn plotly scikit-learn scikit-image statsmodels

Write-Host ""
Write-Host "[3/5] Installing Deep Learning frameworks..." -ForegroundColor Green
pip install tensorflow keras torch torchvision torchaudio xgboost lightgbm catboost

Write-Host ""
Write-Host "[4/5] Installing Computer Vision and NLP libraries..." -ForegroundColor Green
pip install opencv-python opencv-contrib-python nltk gensim spacy transformers huggingface-hub

Write-Host ""
Write-Host "[5/5] Installing RL, MLOps, and Development tools..." -ForegroundColor Green
pip install gym gymnasium stable-baselines3 wandb mlflow optuna h5py pillow joblib dask imbalanced-learn fastapi uvicorn jupyter jupyterlab notebook ipython

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Installation Complete!" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "All AI/ML libraries have been installed successfully." -ForegroundColor Green
Write-Host "You can now use them in any Python project." -ForegroundColor Green
Write-Host ""
Read-Host "Press Enter to exit"
