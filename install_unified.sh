#!/bin/bash

# Neosis LLM System - Unified Installation Script
# Automated installation of Ribit 2.0 + Neosis LLM System

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# ASCII Art Banner
echo -e "${PURPLE}"
cat << "EOF"
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║    ███╗   ██╗███████╗ ██████╗ ███████╗██╗███████╗            ║
║    ████╗  ██║██╔════╝██╔═══██╗██╔════╝██║██╔════╝            ║
║    ██╔██╗ ██║█████╗  ██║   ██║███████╗██║███████╗            ║
║    ██║╚██╗██║██╔══╝  ██║   ██║╚════██║██║╚════██║            ║
║    ██║ ╚████║███████╗╚██████╔╝███████║██║███████║            ║
║    ╚═╝  ╚═══╝╚══════╝ ╚═════╝ ╚══════╝╚═╝╚══════╝            ║
║                                                               ║
║              🤖 + 🧠 RIBIT 2.0 UNIFIED SYSTEM 🧠 + 🤖        ║
║                                                               ║
║    Revolutionary AI Platform with UEFI + LLVM + APK          ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
EOF
echo -e "${NC}"

echo -e "${CYAN}🚀 Starting Neosis-Ribit Unified System Installation...${NC}\n"

# Global variables
INSTALL_DIR="/opt/neosis"
USER_HOME="$HOME"
PYTHON_ENV="$USER_HOME/neosis_env"
LOG_FILE="/tmp/neosis_install.log"

# Functions
log() {
    echo -e "$1" | tee -a "$LOG_FILE"
}

error_exit() {
    log "${RED}❌ ERROR: $1${NC}"
    exit 1
}

success() {
    log "${GREEN}✅ $1${NC}"
}

info() {
    log "${BLUE}ℹ️  $1${NC}"
}

warning() {
    log "${YELLOW}⚠️  $1${NC}"
}

# Check if running as root
check_root() {
    if [[ $EUID -eq 0 ]]; then
        error_exit "This script should not be run as root. Please run as a regular user."
    fi
}

# Detect OS
detect_os() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        if [ -f /etc/debian_version ]; then
            OS="debian"
            DISTRO=$(lsb_release -si 2>/dev/null || echo "Debian")
        elif [ -f /etc/redhat-release ]; then
            OS="redhat"
            DISTRO=$(cat /etc/redhat-release | awk '{print $1}')
        else
            OS="linux"
            DISTRO="Unknown"
        fi
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        OS="macos"
        DISTRO="macOS"
    else
        error_exit "Unsupported operating system: $OSTYPE"
    fi
    
    info "Detected OS: $DISTRO ($OS)"
}

# Check system requirements
check_requirements() {
    info "Checking system requirements..."
    
    # Check RAM
    if [[ "$OS" == "linux" || "$OS" == "debian" || "$OS" == "redhat" ]]; then
        RAM_GB=$(free -g | awk '/^Mem:/{print $2}')
        if [ "$RAM_GB" -lt 8 ]; then
            warning "RAM: ${RAM_GB}GB (8GB+ recommended)"
        else
            success "RAM: ${RAM_GB}GB"
        fi
        
        # Check disk space
        DISK_GB=$(df -BG . | awk 'NR==2 {print $4}' | sed 's/G//')
        if [ "$DISK_GB" -lt 20 ]; then
            warning "Disk space: ${DISK_GB}GB (20GB+ required)"
        else
            success "Disk space: ${DISK_GB}GB"
        fi
    fi
    
    # Check CPU cores
    CPU_CORES=$(nproc 2>/dev/null || sysctl -n hw.ncpu 2>/dev/null || echo "unknown")
    if [ "$CPU_CORES" != "unknown" ] && [ "$CPU_CORES" -lt 4 ]; then
        warning "CPU cores: $CPU_CORES (4+ recommended)"
    else
        success "CPU cores: $CPU_CORES"
    fi
}

# Install system dependencies
install_system_deps() {
    info "Installing system dependencies..."
    
    if [[ "$OS" == "debian" ]]; then
        sudo apt update
        sudo apt install -y \
            python3 python3-pip python3-venv python3-dev \
            git curl wget unzip \
            build-essential cmake pkg-config \
            clang llvm lld llvm-dev gcc g++ \
            gnu-efi ovmf qemu-system-x86 \
            nodejs npm \
            openjdk-17-jdk gradle \
            docker.io docker-compose \
            sqlite3 redis-server \
            nginx \
            htop tree vim
            
    elif [[ "$OS" == "redhat" ]]; then
        sudo dnf update -y
        sudo dnf install -y \
            python3 python3-pip python3-devel \
            git curl wget unzip \
            gcc gcc-c++ cmake pkgconfig \
            clang llvm lld llvm-devel \
            nodejs npm \
            java-17-openjdk-devel \
            docker docker-compose \
            sqlite redis \
            nginx \
            htop tree vim
            
    elif [[ "$OS" == "macos" ]]; then
        # Check if Homebrew is installed
        if ! command -v brew &> /dev/null; then
            info "Installing Homebrew..."
            /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
        fi
        
        brew install \
            python3 git curl wget \
            llvm cmake pkg-config \
            node npm \
            openjdk@17 \
            docker docker-compose \
            sqlite redis \
            nginx \
            htop tree vim
    fi
    
    success "System dependencies installed"
}

# Setup Python environment
setup_python() {
    info "Setting up Python environment..."
    
    # Create virtual environment
    python3 -m venv "$PYTHON_ENV"
    source "$PYTHON_ENV/bin/activate"
    
    # Upgrade pip
    pip install --upgrade pip setuptools wheel
    
    # Install Python dependencies with error handling
    info "Installing Python dependencies..."
    
    # Try minimal requirements first
    if [ -f "requirements_minimal.txt" ]; then
        info "Installing minimal requirements..."
        pip install -r requirements_minimal.txt || warning "Some minimal packages failed to install"
    fi
    
    # Try to install additional packages individually
    info "Installing additional packages..."
    
    # Core AI packages
    pip install openai || warning "OpenAI package failed"
    pip install anthropic || warning "Anthropic package failed"
    
    # Try Google Generative AI with fallback
    pip install "google-generativeai>=0.1.0rc1" || \
    pip install "google-generativeai==0.1.0rc1" || \
    warning "Google Generative AI package failed - will use OpenAI only"
    
    # Matrix support
    pip install matrix-nio || warning "Matrix support failed - will be disabled"
    
    # Image generation support
    pip install numba || warning "Numba failed - image generation may be limited"
    
    # Wikipedia support
    pip install wikipedia || warning "Wikipedia support failed"
    
    # Web scraping
    pip install beautifulsoup4 || warning "BeautifulSoup failed"
    
    # Android development (optional)
    pip install buildozer kivy || warning "Android development packages failed - APK generation may be limited"
    
    success "Python environment setup complete"
}

# Setup Android SDK
setup_android_sdk() {
    info "Setting up Android SDK..."
    
    # Set environment variables
    export ANDROID_HOME="/opt/android-sdk"
    export PATH="$PATH:$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools"
    
    # Create Android SDK directory
    sudo mkdir -p "$ANDROID_HOME"
    sudo chown "$USER:$USER" "$ANDROID_HOME"
    
    # Download Android SDK
    cd /tmp
    if [ ! -f "commandlinetools-linux-11076708_latest.zip" ]; then
        wget -q https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip
    fi
    
    # Extract and setup
    unzip -q commandlinetools-linux-11076708_latest.zip -d "$ANDROID_HOME"
    mv "$ANDROID_HOME/cmdline-tools" "$ANDROID_HOME/cmdline-tools-temp"
    mkdir -p "$ANDROID_HOME/cmdline-tools/latest"
    mv "$ANDROID_HOME/cmdline-tools-temp"/* "$ANDROID_HOME/cmdline-tools/latest/"
    rm -rf "$ANDROID_HOME/cmdline-tools-temp"
    
    # Accept licenses and install components
    yes | "$ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager" --licenses > /dev/null 2>&1
    "$ANDROID_HOME/cmdline-tools/latest/bin/sdkmanager" \
        "platform-tools" \
        "platforms;android-29" \
        "platforms;android-33" \
        "build-tools;29.0.3" \
        "build-tools;33.0.0" > /dev/null 2>&1
    
    success "Android SDK setup complete"
}

# Setup Node.js dependencies
setup_nodejs() {
    info "Setting up Node.js dependencies..."
    
    # Install global packages
    sudo npm install -g \
        cordova \
        @ionic/cli \
        react-native-cli \
        @angular/cli \
        typescript
    
    # Install project dependencies if package.json exists
    if [ -f "frontend/package.json" ]; then
        cd frontend
        npm install
        cd ..
    fi
    
    success "Node.js dependencies installed"
}

# Setup Docker
setup_docker() {
    info "Setting up Docker..."
    
    # Start Docker service
    if [[ "$OS" == "debian" || "$OS" == "redhat" ]]; then
        sudo systemctl start docker
        sudo systemctl enable docker
        
        # Add user to docker group
        sudo usermod -aG docker "$USER"
    fi
    
    success "Docker setup complete"
}

# Create directories and configuration
setup_directories() {
    info "Creating directories and configuration..."
    
    # Create data directories
    sudo mkdir -p "$INSTALL_DIR"/{data,cache,logs,builds}
    sudo chown -R "$USER:$USER" "$INSTALL_DIR"
    
    # Create user directories
    mkdir -p "$USER_HOME/.neosis"/{config,cache,logs}
    
    # Create environment file
    cat > "$USER_HOME/.neosis/config/neosis.env" << EOF
# Neosis LLM System Configuration
NEOSIS_ENV=production
NEOSIS_LOG_LEVEL=INFO
NEOSIS_DATA_DIR=$INSTALL_DIR/data
NEOSIS_CACHE_DIR=$INSTALL_DIR/cache
NEOSIS_LOG_DIR=$INSTALL_DIR/logs

# Android Development
ANDROID_HOME=/opt/android-sdk
JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64

# UEFI Development
UEFI_BUILD_DIR=$INSTALL_DIR/builds/uefi
QEMU_PATH=/usr/bin/qemu-system-x86_64
OVMF_PATH=/usr/share/ovmf/OVMF.fd

# Database
DATABASE_URL=sqlite:///$INSTALL_DIR/data/neosis.db
REDIS_URL=redis://localhost:6379

# API Keys (Add your keys here)
# OPENAI_API_KEY=your_key_here
# ANTHROPIC_API_KEY=your_key_here
# GOOGLE_API_KEY=your_key_here

# Matrix Configuration (Optional)
# MATRIX_HOMESERVER=https://matrix.org
# MATRIX_USERNAME=@your_username:matrix.org
# MATRIX_PASSWORD=your_password
EOF
    
    success "Directories and configuration created"
}

# Test installation
test_installation() {
    info "Testing installation..."
    
    # Activate Python environment
    source "$PYTHON_ENV/bin/activate"
    
    # Test Python imports
    python3 -c "
import sys
import asyncio
sys.path.insert(0, 'core')

try:
    from neosis_ribit_unified import NeosisRibitUnified
    print('✅ Neosis-Ribit unified system import successful')
except Exception as e:
    print(f'❌ Import failed: {e}')
    sys.exit(1)

async def test():
    try:
        system = NeosisRibitUnified()
        result = await system.initialize()
        
        successful = sum(1 for cap in result['capabilities'].values() if cap)
        total = len(result['capabilities'])
        success_rate = (successful / total) * 100 if total > 0 else 0
        
        print(f'✅ System initialized: {successful}/{total} subsystems ({success_rate:.1f}%)')
        
        if successful == 0:
            print('❌ No subsystems initialized successfully')
            sys.exit(1)
        elif successful < total:
            print(f'⚠️  Some subsystems failed to initialize')
        else:
            print('🎉 All subsystems initialized successfully!')
            
    except Exception as e:
        print(f'❌ Initialization test failed: {e}')
        sys.exit(1)

asyncio.run(test())
" || error_exit "Installation test failed"
    
    success "Installation test passed"
}

# Create startup scripts
create_startup_scripts() {
    info "Creating startup scripts..."
    
    # Create activation script
    cat > "$USER_HOME/.neosis/activate.sh" << EOF
#!/bin/bash
# Neosis LLM System Activation Script

# Load environment
source "$USER_HOME/.neosis/config/neosis.env"

# Activate Python environment
source "$PYTHON_ENV/bin/activate"

# Set Android environment
export ANDROID_HOME=/opt/android-sdk
export PATH=\$PATH:\$ANDROID_HOME/cmdline-tools/latest/bin:\$ANDROID_HOME/platform-tools

# Set Java environment
export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64

echo "🌟 Neosis LLM System environment activated!"
echo "📁 Data directory: \$NEOSIS_DATA_DIR"
echo "🐍 Python environment: $PYTHON_ENV"
echo "📱 Android SDK: \$ANDROID_HOME"
echo "☕ Java: \$JAVA_HOME"
echo ""
echo "Usage examples:"
echo "  python3 core/neosis_ribit_unified.py    # Test unified system"
echo "  python3 api/main.py                     # Start API server"
echo "  cd frontend && npm start                # Start web interface"
echo ""
EOF
    
    chmod +x "$USER_HOME/.neosis/activate.sh"
    
    # Create quick start script
    cat > "$USER_HOME/.neosis/quickstart.py" << '#!/usr/bin/env python3'
"""
Neosis LLM System - Quick Start Script
Interactive demonstration of all capabilities
"""

import asyncio
import sys
import os

# Add core to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'core'))

from neosis_ribit_unified import NeosisRibitUnified

async def main():
    print("🌟 Welcome to the Neosis LLM System!")
    print("🤖 Initializing unified AI consciousness...")
    
    # Initialize system
    system = NeosisRibitUnified()
    result = await system.initialize()
    
    print(f"\n📊 Initialization Results:")
    print(f"   Success: {result['success']}")
    print(f"   Capabilities: {list(result['capabilities'].keys())}")
    print(f"   Success rate: {result.get('success_rate', 0):.1f}%")
    
    if not result['success']:
        print("❌ System initialization failed")
        return
    
    print("\n🎯 Available Commands:")
    commands = system.get_available_commands()
    for subsystem, cmd_list in commands.items():
        print(f"\n{subsystem.upper()}:")
        for cmd in cmd_list:
            print(f"  • {cmd}")
    
    print("\n💬 Interactive Mode (type 'quit' to exit):")
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            
            if not user_input:
                continue
            
            print("🔄 Processing...")
            result = await system.process_request(user_input)
            
            if result['success']:
                if 'response' in result:
                    print(f"🤖 Neosis: {result['response']}")
                elif 'result' in result:
                    print(f"✅ Result: {result['result']}")
                else:
                    print(f"✅ Success: {result}")
            else:
                print(f"❌ Error: {result.get('error', 'Unknown error')}")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
#!/usr/bin/env python3
    
    chmod +x "$USER_HOME/.neosis/quickstart.py"
    
    success "Startup scripts created"
}

# Main installation function
main() {
    log "${CYAN}🚀 Neosis-Ribit Unified System Installation${NC}"
    log "${CYAN}============================================${NC}\n"
    
    # Pre-installation checks
    check_root
    detect_os
    check_requirements
    
    # Installation steps
    install_system_deps
    setup_python
    setup_android_sdk
    setup_nodejs
    setup_docker
    setup_directories
    create_startup_scripts
    
    # Post-installation
    test_installation
    
    # Final message
    echo -e "\n${GREEN}🎉 INSTALLATION COMPLETE! 🎉${NC}\n"
    
    echo -e "${CYAN}📋 Next Steps:${NC}"
    echo -e "1. ${YELLOW}Activate the environment:${NC}"
    echo -e "   source ~/.neosis/activate.sh"
    echo -e ""
    echo -e "2. ${YELLOW}Quick start demo:${NC}"
    echo -e "   python3 ~/.neosis/quickstart.py"
    echo -e ""
    echo -e "3. ${YELLOW}Start the web interface:${NC}"
    echo -e "   python3 api/main.py &"
    echo -e "   cd frontend && npm start"
    echo -e ""
    echo -e "4. ${YELLOW}Read the documentation:${NC}"
    echo -e "   cat INSTALLATION_GUIDE.md"
    echo -e ""
    
    echo -e "${PURPLE}🌟 Welcome to the future of AI development! 🌟${NC}"
    echo -e "${PURPLE}The Neosis-Ribit Unified System is ready to transform your ideas into reality.${NC}\n"
    
    # Log completion
    log "${GREEN}Installation completed successfully at $(date)${NC}"
    log "Log file: $LOG_FILE"
}

# Run main function
main "$@"
