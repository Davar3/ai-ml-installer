@echo off
echo ========================================
echo AI/ML Libraries Installation Script
echo ========================================
echo.
echo This script will install all essential AI/ML libraries globally
echo.
pause

echo.
echo [1/5] Upgrading pip and build tools...
python -m pip install --upgrade pip setuptools wheel

echo.
echo [2/5] Installing Data Science libraries...
pip install numpy pandas scipy matplotlib seaborn plotly scikit-learn scikit-image statsmodels

echo.
echo [3/5] Installing Deep Learning frameworks...
pip install tensorflow keras torch torchvision torchaudio xgboost lightgbm catboost

echo.
echo [4/5] Installing Computer Vision and NLP libraries...
pip install opencv-python opencv-contrib-python nltk gensim spacy transformers huggingface-hub

echo.
echo [5/5] Installing RL, MLOps, and Development tools...
pip install gym gymnasium stable-baselines3 wandb mlflow optuna h5py pillow joblib dask imbalanced-learn fastapi uvicorn jupyter jupyterlab notebook ipython

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo All AI/ML libraries have been installed successfully.
echo You can now use them in any Python project.
echo.
pause
