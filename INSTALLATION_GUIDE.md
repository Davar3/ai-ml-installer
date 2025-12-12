# AI/ML Libraries Installation Guide

## 📦 Installation Files

You have 3 installation options:

### Option 1: Quick Install Script (Recommended)
Run one of these automated scripts:

**Windows (CMD):**
```batch
install_ai_libraries.bat
```

**Windows (PowerShell):**
```powershell
.\install_ai_libraries.ps1
```

### Option 2: Using requirements.txt (Exact Versions)
Install the exact same versions that are currently installed:
```bash
pip install -r requirements.txt
```

### Option 3: Using ai_ml_requirements.txt (Latest Compatible)
Install the latest compatible versions of main packages:
```bash
pip install -r ai_ml_requirements.txt
```

---

## 📚 Installed Libraries Summary

### Data Science & Numerical Computing
- `numpy` - Numerical arrays and computations
- `pandas` - Data manipulation and analysis  
- `scipy` - Scientific computing
- `statsmodels` - Statistical modeling

### Visualization
- `matplotlib` - Basic plotting
- `seaborn` - Statistical visualizations
- `plotly` - Interactive plots

### Machine Learning
- `scikit-learn` - Traditional ML algorithms
- `xgboost` - Gradient boosting
- `lightgbm` - Fast gradient boosting
- `catboost` - Categorical boosting
- `imbalanced-learn` - Handling imbalanced datasets

### Deep Learning
- `tensorflow` + `keras` - Google's DL framework
- `torch` (PyTorch) + `torchvision` + `torchaudio` - Facebook's DL framework

### Computer Vision
- `opencv-python` - Computer vision
- `opencv-contrib-python` - Extended CV features
- `scikit-image` - Image processing
- `pillow` - Image handling

### Natural Language Processing
- `nltk` - Classic NLP toolkit
- `spacy` - Industrial NLP
- `gensim` - Topic modeling
- `transformers` - Hugging Face transformers
- `huggingface-hub` - Model hub access

### Reinforcement Learning
- `gym` - RL environments (classic)
- `gymnasium` - RL environments (maintained)
- `stable-baselines3` - RL algorithms

### MLOps & Experiment Tracking
- `mlflow` - Experiment tracking
- `wandb` - Weights & Biases tracking
- `optuna` - Hyperparameter optimization

### Development Tools
- `jupyter` - Jupyter Notebook
- `jupyterlab` - JupyterLab IDE
- `ipython` - Enhanced Python REPL
- `notebook` - Classic notebook interface

### Additional Utilities
- `dask` - Parallel computing
- `h5py` - HDF5 file handling
- `joblib` - Pipeline persistence
- `fastapi` + `uvicorn` - API development

---

## 🚀 Quick Start on New PC

1. Install Python (3.11 or higher recommended)
2. Copy all files to your new PC
3. Run the installation script:
   ```batch
   install_ai_libraries.bat
   ```
   OR
   ```powershell
   .\install_ai_libraries.ps1
   ```

4. Wait for installation to complete
5. Verify installation:
   ```python
   import numpy, pandas, tensorflow, torch
   print("All libraries ready!")
   ```

---

## 💡 Tips

- **For GPU support (NVIDIA):** After installation, reinstall PyTorch with CUDA:
  ```bash
  pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
  ```

- **Update all packages:**
  ```bash
  pip install --upgrade -r ai_ml_requirements.txt
  ```

- **Create virtual environment (recommended):**
  ```bash
  python -m venv myenv
  myenv\Scripts\activate
  pip install -r ai_ml_requirements.txt
  ```

---

Created: December 2025
