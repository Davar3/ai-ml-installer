# AI/ML Libraries Installer 🤖

A cross-platform Python script to quickly install essential AI/ML libraries on **Windows**, **macOS**, and **Linux**.

## 🚀 Quick Start

### Prerequisites
- Python 3.11 or higher
- pip (comes with Python)

### Installation

1. **Clone or download this repository:**
   ```bash
   git clone https://github.com/yourusername/ai-ml-installer.git
   cd ai-ml-installer
   ```

2. **Run the installer:**

   **On macOS/Linux:**
   ```bash
   python3 install.py
   ```

   **On Windows:**
   ```bash
   python install.py
   ```

3. **Wait for installation to complete** (may take 5-15 minutes depending on your internet speed)

4. **Verify installation:**
   ```bash
   python -c "import numpy, pandas, tensorflow, torch; print('✓ All libraries installed!')"
   ```

## 📦 What Gets Installed

### Data Science & Numerical Computing
- **numpy** - Numerical arrays and computations
- **pandas** - Data manipulation and analysis
- **scipy** - Scientific computing
- **statsmodels** - Statistical modeling

### Visualization
- **matplotlib** - Basic plotting
- **seaborn** - Statistical visualizations
- **plotly** - Interactive plots

### Machine Learning
- **scikit-learn** - Traditional ML algorithms
- **scikit-image** - Image processing
- **xgboost** - Gradient boosting
- **lightgbm** - Fast gradient boosting
- **catboost** - Categorical boosting
- **imbalanced-learn** - Handling imbalanced datasets

### Deep Learning
- **TensorFlow** + **Keras** - Google's deep learning framework
- **PyTorch** + **torchvision** + **torchaudio** - Facebook's deep learning framework

### Computer Vision
- **opencv-python** - Computer vision library
- **opencv-contrib-python** - Extended CV features
- **pillow** - Image handling

### Natural Language Processing (NLP)
- **nltk** - Classic NLP toolkit
- **spacy** - Industrial-strength NLP
- **gensim** - Topic modeling and document similarity
- **transformers** - Hugging Face transformers (BERT, GPT, etc.)
- **huggingface-hub** - Model hub access

### Reinforcement Learning
- **gym** - RL environments (classic)
- **gymnasium** - RL environments (maintained fork)
- **stable-baselines3** - RL algorithms implementation

### MLOps & Experiment Tracking
- **mlflow** - Experiment tracking and model registry
- **wandb** - Weights & Biases tracking
- **optuna** - Hyperparameter optimization

### Development Tools
- **jupyter** - Jupyter Notebook
- **jupyterlab** - JupyterLab IDE
- **ipython** - Enhanced Python REPL
- **notebook** - Classic notebook interface

### Additional Utilities
- **dask** - Parallel computing
- **h5py** - HDF5 file handling
- **joblib** - Pipeline persistence
- **fastapi** + **uvicorn** - API development

## 🔧 Advanced Usage

### Using Virtual Environment (Recommended)

**Create and activate a virtual environment:**

**macOS/Linux:**
```bash
python3 -m venv ai_env
source ai_env/bin/activate
python install.py
```

**Windows:**
```bash
python -m venv ai_env
ai_env\Scripts\activate
python install.py
```

### Using requirements.txt

If you prefer pip directly:

```bash
pip install -r ai_ml_requirements.txt
```

### GPU Support (NVIDIA)

For GPU acceleration with PyTorch:

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

For TensorFlow GPU support, install CUDA and cuDNN separately, then:
```bash
pip install tensorflow[and-cuda]
```

## 📋 Alternative Files

- **`ai_ml_requirements.txt`** - Requirements file for pip install
- **`requirements.txt`** - Exact package versions (locked dependencies)
- **`install_ai_libraries.bat`** - Windows batch script (legacy)
- **`install_ai_libraries.ps1`** - PowerShell script (legacy)

## 🐛 Troubleshooting

### Common Issues

**Issue: "pip is not recognized"**
- Solution: Make sure Python is added to PATH during installation

**Issue: Permission denied**
- macOS/Linux: Try `sudo python3 install.py` (not recommended)
- Better: Use a virtual environment

**Issue: Package build failed**
- Solution: Install build tools:
  - **Windows:** Install Visual Studio Build Tools
  - **macOS:** Install Xcode Command Line Tools: `xcode-select --install`
  - **Linux:** Install build-essential: `sudo apt-get install build-essential python3-dev`

**Issue: Slow installation**
- Use a faster mirror: `pip install -r ai_ml_requirements.txt --index-url https://pypi.tuna.tsinghua.edu.cn/simple`

**Issue: Out of memory during installation**
- Install packages in smaller batches or increase swap space

## 🔄 Updating Packages

To update all packages to their latest versions:

```bash
pip install --upgrade -r ai_ml_requirements.txt
```

## 📊 Testing Your Installation

Quick test script:

```python
import numpy as np
import pandas as pd
import tensorflow as tf
import torch
import sklearn
import cv2

print("NumPy:", np.__version__)
print("Pandas:", pd.__version__)
print("TensorFlow:", tf.__version__)
print("PyTorch:", torch.__version__)
print("Scikit-learn:", sklearn.__version__)
print("OpenCV:", cv2.__version__)
print("\n✓ All core libraries working!")
```

## 💡 Tips

- **Use virtual environments** to avoid conflicts between projects
- **Update regularly** to get bug fixes and new features
- **Check GPU availability** with:
  ```python
  import torch
  print("CUDA available:", torch.cuda.is_available())
  ```
- **Download NLP models** after installation:
  ```python
  import nltk
  nltk.download('popular')
  
  # For spaCy
  # python -m spacy download en_core_web_sm
  ```

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new libraries
- Submit pull requests

## ⭐ Support

If this helped you, please give it a star on GitHub!

---

**Created:** December 2025  
**Platform:** Cross-platform (Windows, macOS, Linux)  
**Python:** 3.11+
