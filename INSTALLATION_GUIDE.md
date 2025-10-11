# 🚀 Neosis LLM System - Complete Installation Guide

## 📋 Overview

The **Neosis LLM System** is a revolutionary unified AI platform that combines:

- **🧠 Ribit 2.0**: Advanced AI reasoning and consciousness

- **💾 ASEEL-MANUS Memory Key**: Persistent AI memory and context

- **🏗️ Text-to-APK Engine**: Natural language to Android applications

- **🔧 Enhanced UEFI Engine**: Bare metal firmware development with LLVM

- **🎨 Image Generation**: AI-powered visual creativity

- **🌐 Matrix Integration**: Real-time collaboration and communication

- **🔍 Web Search & Wikipedia**: Information retrieval and research

## 🎯 System Requirements

### **Minimum Requirements**

- **OS**: Ubuntu 20.04+ / Debian 11+ / CentOS 8+ / macOS 11+ / Windows 10+ (WSL2)

- **RAM**: 8GB (16GB recommended)

- **Storage**: 20GB free space (50GB recommended)

- **CPU**: 4 cores (8 cores recommended)

- **Network**: Stable internet connection

### **Recommended Requirements**

- **OS**: Ubuntu 22.04 LTS

- **RAM**: 32GB

- **Storage**: 100GB SSD

- **CPU**: 8+ cores with AVX support

- **GPU**: NVIDIA GPU with 8GB+ VRAM (for enhanced image generation)

## 🛠️ Installation Methods

### **Method 1: Automated Installation (Recommended)**

```bash
# Clone the repository
git clone https://github.com/rabit232/the-neosis-llm-system.git
cd the-neosis-llm-system

# Run automated installation with dependency fixes
chmod +x install_unified.sh
./install_unified.sh

# The script will handle dependency conflicts automatically
```

### **Method 1b: Quick Fix for Dependency Issues**

If you encounter dependency errors like `google-generativeai>=0.3.0`, use this approach:

```bash
# Clone the repository
git clone https://github.com/rabit232/the-neosis-llm-system.git
cd the-neosis-llm-system

# Create virtual environment
python3 -m venv neosis_env
source neosis_env/bin/activate

# Install minimal requirements first
pip install -r requirements_minimal.txt

# Install additional packages individually (optional)
pip install "google-generativeai>=0.1.0rc1" || echo "Google AI skipped"
pip install matrix-nio || echo "Matrix support skipped"
pip install numba || echo "Image generation limited"
pip install wikipedia || echo "Wikipedia skipped"

# Test the system
python3 core/neosis_ribit_unified.py
```

### **Method 2: Manual Installation**

#### **Step 1: System Dependencies**

**Ubuntu/Debian:**

```bash
# Update system
1

# Install essential packages
sudo apt install -y python3 python3-pip python3-venv git curl wget
sudo apt install -y build-essential cmake pkg-config
sudo apt install -y clang llvm lld llvm-dev gcc
sudo apt install -y gnu-efi ovmf qemu-system-x86
sudo apt install -y nodejs npm
sudo apt install -y docker.io docker-compose

# Install Android development tools
sudo apt install -y openjdk-17-jdk gradle
sudo apt install -y android-sdk-platform-tools-common
```

**CentOS/RHEL/Fedora:**

```python
# Update system
sudo dnf update -y

# Install essential packages
sudo dnf install -y python3 python3-pip git curl wget
sudo dnf install -y gcc gcc-c++ cmake pkgconfig
sudo dnf install -y clang llvm lld llvm-devel
sudo dnf install -y nodejs npm
sudo dnf install -y docker docker-compose

# Install Java
sudo dnf install -y java-17-openjdk-devel
```

**macOS:**

```bash
# Install Homebrew if not present
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install dependencies
brew install python3 git curl wget
brew install llvm cmake pkg-config
brew install node npm
brew install docker docker-compose
brew install openjdk@17
```

#### **Step 2: Python Environment**

```bash
# Create virtual environment
python3 -m venv neosis_env
source neosis_env/bin/activate  # On Windows: neosis_env\Scripts\activate

# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install Python dependencies
pip install -r requirements.txt
```

#### **Step 3: LLVM/Clang Setup**

```bash
# Verify LLVM installation
clang --version
llvm-config --version

# Install additional LLVM tools if needed
sudo apt install -y llvm-14-tools clang-14-tools  # Ubuntu
# OR
sudo dnf install -y llvm-tools clang-tools-extra   # Fedora
```

#### **Step 4: Android SDK Setup**

```bash
# Set environment variables
export ANDROID_HOME=/opt/android-sdk
export PATH=$PATH:$ANDROID_HOME/cmdline-tools/latest/bin
export PATH=$PATH:$ANDROID_HOME/platform-tools

# Create Android SDK directory
sudo mkdir -p $ANDROID_HOME
sudo chown $USER:$USER $ANDROID_HOME

# Download and install Android SDK
cd /tmp
wget https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip
unzip commandlinetools-linux-11076708_latest.zip -d $ANDROID_HOME
mv $ANDROID_HOME/cmdline-tools $ANDROID_HOME/cmdline-tools-temp
mkdir -p $ANDROID_HOME/cmdline-tools/latest
mv $ANDROID_HOME/cmdline-tools-temp/* $ANDROID_HOME/cmdline-tools/latest/

# Accept licenses and install SDK components
yes | $ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager --licenses
$ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager "platform-tools" "platforms;android-29" "build-tools;29.0.3"
```

#### **Step 5: Node.js Dependencies**

```bash
# Install global Node.js packages
npm install -g cordova @ionic/cli react-native-cli

# Install project dependencies
cd frontend
npm install
cd ..
```

#### **Step 6: Docker Setup**

```bash
# Start Docker service
sudo systemctl start docker
sudo systemctl enable docker

# Add user to docker group
sudo usermod -aG docker $USER

# Logout and login again, then test
docker --version
docker-compose --version
```

## 🔧 Configuration

### **Environment Variables**

Create a `.env` file in the project root:

```bash
# Core Configuration
NEOSIS_ENV=production
NEOSIS_LOG_LEVEL=INFO
NEOSIS_DATA_DIR=/opt/neosis/data
NEOSIS_CACHE_DIR=/opt/neosis/cache

# API Keys (Optional - for enhanced features)
OPENAI_API_KEY=your_openai_key_here
ANTHROPIC_API_KEY=your_anthropic_key_here
GOOGLE_API_KEY=your_google_key_here

# Matrix Configuration (Optional)
MATRIX_HOMESERVER=https://matrix.org
MATRIX_USERNAME=@your_username:matrix.org
MATRIX_PASSWORD=your_matrix_password

# Database Configuration
DATABASE_URL=sqlite:///neosis.db
REDIS_URL=redis://localhost:6379

# UEFI Development
UEFI_BUILD_DIR=/tmp/uefi_builds
QEMU_PATH=/usr/bin/qemu-system-x86_64
OVMF_PATH=/usr/share/ovmf/OVMF.fd

# Android Development
ANDROID_HOME=/opt/android-sdk
JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64
```

### **System Configuration**

```bash
# Create data directories
sudo mkdir -p /opt/neosis/{data,cache,logs}
sudo chown -R $USER:$USER /opt/neosis

# Set up logging
sudo mkdir -p /var/log/neosis
sudo chown $USER:$USER /var/log/neosis

# Configure systemd service (optional)
sudo cp scripts/neosis.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable neosis
```

## 🚀 Quick Start

### **1. Initialize the System**

```bash
# Activate virtual environment
source neosis_env/bin/activate

# Initialize Neosis
python3 -c "
import asyncio
from core.neosis_ribit_unified import NeosisRibitUnified

async def init():
    system = NeosisRibitUnified()
    result = await system.initialize()
    print(f'Initialization: {result[\"success\"]}')
    print(f'Capabilities: {list(result[\"capabilities\"].keys())}')
    print(f'Success rate: {result.get(\"success_rate\", 0):.1f}%')

asyncio.run(init())
"
```

### **2. Test Core Functionality**

```bash
# Test Ribit 2.0
python3 -c "
import asyncio
from core.neosis_ribit_unified import NeosisRibitUnified

async def test():
    system = NeosisRibitUnified()
    await system.initialize()
    result = await system.process_request('Hello, how are you?', 'ribit')
    print(f'Ribit response: {result.get(\"response\", \"N/A\")[:100]}...')

asyncio.run(test())
"

# Test UEFI Engine
python3 -c "
import asyncio
from core.uefi.enhanced_uefi_engine import EnhancedUEFIEngine

async def test_uefi():
    engine = EnhancedUEFIEngine()
    result = await engine.create_uefi_application(
        app_type='hello_world',
        name='TestApp',
        description='Test UEFI application'
    )
    print(f'UEFI build: {result[\"success\"]}')

asyncio.run(test_uefi())
"

# Test Image Generation
python3 -c "
import asyncio
from core.brain.image_generator import ImageGenerator

async def test_image():
    generator = ImageGenerator()
    result = await generator.generate_image('a beautiful sunset', style='digital_art')
    print(f'Image generation: {result[\"success\"]}')

asyncio.run(test_image())
"
```

### **3. Start the Web Interface**

```bash
# Start the API server
python3 api/main.py &

# Start the frontend
cd frontend
npm start &

# Access the web interface at http://localhost:3000
```

### **4. Start Matrix Bot (Optional)**

```bash
# Configure Matrix credentials in .env file
# Then start the Matrix bot
python3 -c "
import asyncio
from core.matrix.matrix_client import MatrixClient

async def start_bot():
    client = MatrixClient()
    await client.start()

asyncio.run(start_bot())
"
```

## 🧪 Testing Installation

### **Comprehensive Test Suite**

```bash
# Run all tests
python3 -m pytest tests/ -v

# Run specific test categories
python3 -m pytest tests/test_ribit.py -v          # Ribit 2.0 tests
python3 -m pytest tests/test_uefi.py -v           # UEFI engine tests
python3 -m pytest tests/test_apk.py -v            # APK generation tests
python3 -m pytest tests/test_image.py -v          # Image generation tests

# Run integration tests
python3 -m pytest tests/integration/ -v

# Run performance tests
python3 -m pytest tests/performance/ -v
```

### **Manual Testing**

```bash
# Test unified system
python3 core/neosis_ribit_unified.py

# Test individual components
python3 core/brain/ribit_2_0.py
python3 core/uefi/enhanced_uefi_engine.py
python3 core/brain/image_generator.py
```

## 🔧 Troubleshooting

#### **Common Issues**

#### **1. Google Generative AI Version Conflict**
```bash
# Error: Could not find a version that satisfies the requirement google-generativeai>=0.3.0
# Solution: Use compatible version
pip install "google-generativeai>=0.1.0rc1"

# Or skip Google AI and use OpenAI only
pip install openai
```

#### **2. Numba Installation Issues**
```bash
# Error: numba installation failed
# Solution: Install dependencies first
sudo apt install -y gcc g++ python3-dev
pip install llvmlite numba

# Or skip numba-dependent features
# The system will work without image generation
```

#### **3. Matrix Dependencies Missing**
```bash
# Error: No module named 'matrix' or 'aiohttp'
# Solution: Install Matrix support
pip install matrix-nio aiohttp python-olm

# Or disable Matrix integration in config
```

#### **4. LLVM/Clang Not Found**
```bash
# Install LLVM
sudo apt install -y clang llvm lld llvm-dev

# Verify installation
which clang
clang --version
```

#### **2. Android SDK Issues**

```bash
# Check environment variables
echo $ANDROID_HOME
echo $JAVA_HOME

# Reinstall SDK components
$ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager --list
$ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager "platform-tools"
```

#### **3. Python Dependencies**

```bash
# Reinstall dependencies
pip install --force-reinstall -r requirements.txt

# Check for conflicts
pip check
```

#### **4. UEFI Compilation Errors**

```bash
# Install GNU EFI
sudo apt install -y gnu-efi

# Check EFI files
ls -la /usr/lib/*efi*
ls -la /usr/include/efi/
```

#### **5. Memory Issues**

```bash
# Increase swap space
sudo fallocate -l 8G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon /swapfile

# Make permanent
echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab
```

### **Log Analysis**

```bash
# Check system logs
tail -f /var/log/neosis/neosis.log

# Check specific component logs
tail -f /var/log/neosis/ribit.log
tail -f /var/log/neosis/uefi.log
tail -f /var/log/neosis/apk.log

# Debug mode
export NEOSIS_LOG_LEVEL=DEBUG
python3 core/neosis_ribit_unified.py
```

## 📚 Usage Examples

### **1. Create Android App**

```python
import asyncio
from core.neosis_ribit_unified import NeosisRibitUnified

async def create_app():
    system = NeosisRibitUnified()
    await system.initialize()
    
    result = await system.process_request(
        "Create a calculator app with basic arithmetic operations",
        "apk"
    )
    
    print(f"APK created: {result['success']}")
    if result['success']:
        print(f"APK location: {result['result']['apk_path']}")

asyncio.run(create_app())
```

### **2. Generate UEFI Application**

```python
import asyncio
from core.neosis_ribit_unified import NeosisRibitUnified

async def create_uefi():
    system = NeosisRibitUnified()
    await system.initialize()
    
    result = await system.process_request(
        "Create a UEFI graphics demo with color gradients",
        "uefi"
    )
    
    print(f"UEFI app created: {result['success']}")
    if result['success']:
        print(f"EFI executable: {result['result']['executable']}")

asyncio.run(create_uefi())
```

### **3. AI Conversation**

```python
import asyncio
from core.neosis_ribit_unified import NeosisRibitUnified

async def chat():
    system = NeosisRibitUnified()
    await system.initialize()
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['quit', 'exit']:
            break
            
        result = await system.process_request(user_input, "ribit")
        print(f"Neosis: {result['response']}")

asyncio.run(chat())
```

### **4. Generate Images**

```python
import asyncio
from core.neosis_ribit_unified import NeosisRibitUnified

async def generate_art():
    system = NeosisRibitUnified()
    await system.initialize()
    
    result = await system.process_request(
        "Generate a digital art image of a futuristic cityscape",
        "image"
    )
    
    print(f"Image generated: {result['success']}")
    if result['success']:
        print(f"Image path: {result['result']['image_path']}")

asyncio.run(generate_art())
```

## 🔄 Updates and Maintenance

### **Updating the System**

```bash
# Pull latest changes
git pull origin main

# Update Python dependencies
pip install --upgrade -r requirements.txt

# Update Node.js dependencies
cd frontend && npm update && cd ..

# Restart services
sudo systemctl restart neosis
```

### **Backup and Restore**

```bash
# Backup data
tar -czf neosis_backup_$(date +%Y%m%d).tar.gz /opt/neosis/data

# Restore data
tar -xzf neosis_backup_YYYYMMDD.tar.gz -C /
```

## 🆘 Support

### **Getting Help**

1. **Documentation**: Check the `/docs` directory for detailed guides

1. **Issues**: Report bugs on [GitHub Issues](https://github.com/rabit232/the-neosis-llm-system/issues)

1. **Discussions**: Join [GitHub Discussions](https://github.com/rabit232/the-neosis-llm-system/discussions)

1. **Matrix**: Join our Matrix room for real-time support

1. **Email**: Contact support at [help@neosis.ai](mailto:help@neosis.ai)

### **Contributing**

1. Fork the repository

1. Create a feature branch

1. Make your changes

1. Add tests

1. Submit a pull request

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **LLVM Project** for the excellent compiler infrastructure

- **GNU EFI** for UEFI development libraries

- **Android Open Source Project** for mobile development tools

- **Matrix.org** for decentralized communication

- **OpenAI** for AI model APIs

- **All contributors** who made this project possible

---

**🌟 Welcome to the future of AI-powered development with the Neosis LLM System! 🌟**

