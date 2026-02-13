# Setup Instructions for AI Python Project

## Prerequisites
Make sure you have the following installed:
- Python 3.8 or higher
- pip
- Virtual environment support

## Step-by-step Installation

1. **Create and activate virtual environment:**
```bash
python3 -m venv venv

## en MAC OS INTEL usar python 3.10
python3.10 -m venv venv

source venv/bin/activate
```

2. **Upgrade pip:**
```bash
pip install --upgrade pip
```

3. **Install dependencies**
Install dependencies with:
```bash
# For Windows
pip install -r requirements.txt

# For Macos intel
pip install -r requirements_macos_intel.txt
```

## Running the Application
After installation, you can run the application with:
```bash
python main.py
```

## Troubleshooting
If you encounter build issues:
1. Install system build tools:
   - On macOS: `xcode-select --install`
   - On Ubuntu/Debian: `sudo apt-get install build-essential`
   - On CentOS/RHEL: `sudo yum groupinstall "Development Tools"`

2. If you continue having issues with ChromaDB, you can try:
   ```bash
   pip install --no-build-isolation chromadb==0.4.15
   ```