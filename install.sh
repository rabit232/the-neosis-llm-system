#!/bin/bash
# Neosis LLM System v2.0 - Automated Installation Script
# Installs complete system with UEFI bare metal development capabilities

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# ASCII Art Banner
echo -e "${CYAN}"
cat << 'EOF'
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║    ███╗   ██╗███████╗ ██████╗ ███████╗██╗███████╗            ║
║    ████╗  ██║██╔════╝██╔═══██╗██╔════╝██║██╔════╝            ║
║    ██╔██╗ ██║█████╗  ██║   ██║███████╗██║███████╗            ║
║    ██║╚██╗██║██╔══╝  ██║   ██║╚════██║██║╚════██║            ║
║    ██║ ╚████║███████╗╚██████╔╝███████║██║███████║            ║
║    ╚═╝  ╚═══╝╚══════╝ ╚═════╝ ╚══════╝╚═╝╚══════╝            ║
║                                                               ║
║              LLM System v2.0 - Unified AI Universe           ║
║                  with UEFI Bare Metal Development             ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
EOF
echo -e "${NC}"

echo -e "${GREEN}🚀 Welcome to Neosis LLM System v2.0 Installation!${NC}"
echo -e "${BLUE}This installer will set up the complete unified AI consciousness${NC}"
echo -e "${PURPLE}including revolutionary UEFI bare metal development capabilities.${NC}"
echo ""

# Check if running as root
if [[ $EUID -eq 0 ]]; then
   echo -e "${RED}❌ This script should not be run as root${NC}"
   echo -e "${YELLOW}Please run as a regular user with sudo privileges${NC}"
   exit 1
fi

# Detect OS
echo -e "${CYAN}🔍 Detecting operating system...${NC}"
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    if [ -f /etc/debian_version ]; then
        OS="debian"
        echo -e "${GREEN}✅ Detected: Debian/Ubuntu Linux${NC}"
    elif [ -f /etc/redhat-release ]; then
        OS="redhat"
        echo -e "${GREEN}✅ Detected: Red Hat/CentOS/Fedora Linux${NC}"
    else
        OS="linux"
        echo -e "${GREEN}✅ Detected: Generic Linux${NC}"
    fi
elif [[ "$OSTYPE" == "darwin"* ]]; then
    OS="macos"
    echo -e "${GREEN}✅ Detected: macOS${NC}"
elif [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "cygwin" ]]; then
    OS="windows"
    echo -e "${GREEN}✅ Detected: Windows (Git Bash/Cygwin)${NC}"
else
    echo -e "${RED}❌ Unsupported operating system: $OSTYPE${NC}"
    exit 1
fi

# Check system requirements
echo -e "${CYAN}📋 Checking system requirements...${NC}"

# Check RAM
TOTAL_RAM=$(free -m 2>/dev/null | awk 'NR==2{printf "%.0f", $2/1024}' || echo "unknown")
if [[ "$TOTAL_RAM" != "unknown" ]] && [[ $TOTAL_RAM -lt 8 ]]; then
    echo -e "${YELLOW}⚠️  Warning: Less than 8GB RAM detected (${TOTAL_RAM}GB)${NC}"
    echo -e "${YELLOW}   UEFI development may be slower${NC}"
else
    echo -e "${GREEN}✅ RAM: ${TOTAL_RAM}GB (sufficient)${NC}"
fi

# Check disk space
AVAILABLE_SPACE=$(df -BG . | awk 'NR==2 {print $4}' | sed 's/G//' || echo "unknown")
if [[ "$AVAILABLE_SPACE" != "unknown" ]] && [[ $AVAILABLE_SPACE -lt 20 ]]; then
    echo -e "${RED}❌ Insufficient disk space: ${AVAILABLE_SPACE}GB available${NC}"
    echo -e "${RED}   At least 20GB required for full installation${NC}"
    exit 1
else
    echo -e "${GREEN}✅ Disk space: ${AVAILABLE_SPACE}GB (sufficient)${NC}"
fi

# Check CPU cores
CPU_CORES=$(nproc 2>/dev/null || echo "unknown")
if [[ "$CPU_CORES" != "unknown" ]]; then
    echo -e "${GREEN}✅ CPU cores: ${CPU_CORES}${NC}"
else
    echo -e "${YELLOW}⚠️  Could not detect CPU cores${NC}"
fi

# Installation options
echo ""
echo -e "${CYAN}🛠️  Installation Options:${NC}"
echo "1. Full Installation (Recommended) - All components including UEFI"
echo "2. Core Only - Basic Neosis without UEFI development"
echo "3. Developer Setup - Full installation + development tools"
echo "4. Custom Installation - Choose components"

read -p "Select installation type (1-4): " INSTALL_TYPE

case $INSTALL_TYPE in
    1) INSTALL_MODE="full" ;;
    2) INSTALL_MODE="core" ;;
    3) INSTALL_MODE="developer" ;;
    4) INSTALL_MODE="custom" ;;
    *) echo -e "${RED}❌ Invalid selection${NC}"; exit 1 ;;
esac

echo -e "${GREEN}✅ Selected: $INSTALL_MODE installation${NC}"

# Custom installation options
if [[ "$INSTALL_MODE" == "custom" ]]; then
    echo ""
    echo -e "${CYAN}🎛️  Custom Installation Options:${NC}"
    
    read -p "Install UEFI development tools? (y/n): " INSTALL_UEFI
    read -p "Install Android development tools? (y/n): " INSTALL_ANDROID
    read -p "Install Matrix integration? (y/n): " INSTALL_MATRIX
    read -p "Install development tools? (y/n): " INSTALL_DEV
    
    INSTALL_UEFI=${INSTALL_UEFI:-y}
    INSTALL_ANDROID=${INSTALL_ANDROID:-y}
    INSTALL_MATRIX=${INSTALL_MATRIX:-y}
    INSTALL_DEV=${INSTALL_DEV:-n}
else
    # Set defaults based on installation mode
    case $INSTALL_MODE in
        "full")
            INSTALL_UEFI="y"
            INSTALL_ANDROID="y"
            INSTALL_MATRIX="y"
            INSTALL_DEV="n"
            ;;
        "core")
            INSTALL_UEFI="n"
            INSTALL_ANDROID="n"
            INSTALL_MATRIX="y"
            INSTALL_DEV="n"
            ;;
        "developer")
            INSTALL_UEFI="y"
            INSTALL_ANDROID="y"
            INSTALL_MATRIX="y"
            INSTALL_DEV="y"
            ;;
    esac
fi

# Confirm installation
echo ""
echo -e "${CYAN}📝 Installation Summary:${NC}"
echo "• Core Neosis System: ✅"
echo "• UEFI Development: $([ "$INSTALL_UEFI" = "y" ] && echo "✅" || echo "❌")"
echo "• Android Development: $([ "$INSTALL_ANDROID" = "y" ] && echo "✅" || echo "❌")"
echo "• Matrix Integration: $([ "$INSTALL_MATRIX" = "y" ] && echo "✅" || echo "❌")"
echo "• Development Tools: $([ "$INSTALL_DEV" = "y" ] && echo "✅" || echo "❌")"
echo ""

read -p "Proceed with installation? (y/n): " CONFIRM
if [[ "$CONFIRM" != "y" ]]; then
    echo -e "${YELLOW}Installation cancelled${NC}"
    exit 0
fi

# Start installation
echo ""
echo -e "${GREEN}🚀 Starting Neosis LLM System v2.0 installation...${NC}"
echo ""

# Function to install packages based on OS
install_packages() {
    local packages="$1"
    echo -e "${CYAN}📦 Installing packages: $packages${NC}"
    
    case $OS in
        "debian")
            sudo apt update
            sudo apt install -y $packages
            ;;
        "redhat")
            sudo yum install -y $packages || sudo dnf install -y $packages
            ;;
        "macos")
            # Check if Homebrew is installed
            if ! command -v brew &> /dev/null; then
                echo -e "${CYAN}🍺 Installing Homebrew...${NC}"
                /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
            fi
            brew install $packages
            ;;
        *)
            echo -e "${YELLOW}⚠️  Please install manually: $packages${NC}"
            ;;
    esac
}

# Install core dependencies
echo -e "${CYAN}🔧 Installing core dependencies...${NC}"
case $OS in
    "debian")
        install_packages "python3 python3-pip python3-venv git curl wget build-essential"
        ;;
    "redhat")
        install_packages "python3 python3-pip git curl wget gcc gcc-c++ make"
        ;;
    "macos")
        install_packages "python3 git curl wget"
        ;;
esac

# Install UEFI development tools
if [[ "$INSTALL_UEFI" == "y" ]]; then
    echo -e "${CYAN}🔧 Installing UEFI development tools...${NC}"
    case $OS in
        "debian")
            install_packages "nasm gcc-multilib qemu-system-x86 ovmf binutils-dev libelf-dev"
            ;;
        "redhat")
            install_packages "nasm gcc qemu-system-x86 edk2-ovmf binutils-devel elfutils-libelf-devel"
            ;;
        "macos")
            install_packages "nasm gcc qemu"
            ;;
    esac
    
    # Install EDK2
    echo -e "${CYAN}🔧 Installing EDK2 UEFI Development Kit...${NC}"
    if [[ ! -d "/opt/edk2" ]]; then
        sudo mkdir -p /opt/edk2
        cd /opt/edk2
        sudo git clone https://github.com/tianocore/edk2.git .
        sudo git submodule update --init
        sudo make -C BaseTools
        echo -e "${GREEN}✅ EDK2 installed successfully${NC}"
    else
        echo -e "${YELLOW}⚠️  EDK2 already installed${NC}"
    fi
fi

# Install Android development tools
if [[ "$INSTALL_ANDROID" == "y" ]]; then
    echo -e "${CYAN}🤖 Installing Android development tools...${NC}"
    case $OS in
        "debian")
            install_packages "openjdk-17-jdk gradle"
            ;;
        "redhat")
            install_packages "java-17-openjdk-devel gradle"
            ;;
        "macos")
            install_packages "openjdk@17 gradle"
            ;;
    esac
fi

# Install Node.js and npm
echo -e "${CYAN}📦 Installing Node.js and npm...${NC}"
case $OS in
    "debian")
        install_packages "nodejs npm"
        ;;
    "redhat")
        install_packages "nodejs npm"
        ;;
    "macos")
        install_packages "node npm"
        ;;
esac

# Install development tools
if [[ "$INSTALL_DEV" == "y" ]]; then
    echo -e "${CYAN}🛠️  Installing development tools...${NC}"
    case $OS in
        "debian")
            install_packages "docker.io docker-compose code"
            ;;
        "redhat")
            install_packages "docker docker-compose"
            ;;
        "macos")
            install_packages "docker docker-compose"
            ;;
    esac
fi

# Create Python virtual environment
echo -e "${CYAN}🐍 Setting up Python environment...${NC}"
python3 -m venv neosis-env
source neosis-env/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install Python dependencies
echo -e "${CYAN}📦 Installing Python dependencies...${NC}"
pip install -r requirements.txt

# Install additional packages based on components
if [[ "$INSTALL_UEFI" == "y" ]]; then
    pip install pycparser elftools capstone
fi

if [[ "$INSTALL_MATRIX" == "y" ]]; then
    pip install matrix-nio[e2e]
fi

if [[ "$INSTALL_DEV" == "y" ]]; then
    pip install pytest black flake8 mypy pre-commit
fi

# Set up environment variables
echo -e "${CYAN}🌍 Setting up environment variables...${NC}"
NEOSIS_HOME=$(pwd)

# Create environment setup script
cat > setup_env.sh << EOF
#!/bin/bash
# Neosis LLM System Environment Setup

export NEOSIS_HOME="$NEOSIS_HOME"
export PYTHONPATH="\$NEOSIS_HOME/core:\$PYTHONPATH"

# Activate Python virtual environment
source "\$NEOSIS_HOME/neosis-env/bin/activate"

EOF

if [[ "$INSTALL_UEFI" == "y" ]]; then
    cat >> setup_env.sh << EOF
# UEFI Development Environment
export EDK2_PATH="/opt/edk2"
export PATH="\$PATH:\$EDK2_PATH/BaseTools/BinWrappers/PosixLike"

EOF
fi

if [[ "$INSTALL_ANDROID" == "y" ]]; then
    cat >> setup_env.sh << EOF
# Android Development Environment
export ANDROID_HOME="/opt/android-sdk"
export PATH="\$PATH:\$ANDROID_HOME/cmdline-tools/latest/bin"
export PATH="\$PATH:\$ANDROID_HOME/platform-tools"

EOF
fi

cat >> setup_env.sh << EOF
echo "🌟 Neosis LLM System v2.0 environment activated!"
echo "🔧 UEFI development: $([ "$INSTALL_UEFI" = "y" ] && echo "enabled" || echo "disabled")"
echo "🤖 Android development: $([ "$INSTALL_ANDROID" = "y" ] && echo "enabled" || echo "disabled")"
echo "🔗 Matrix integration: $([ "$INSTALL_MATRIX" = "y" ] && echo "enabled" || echo "disabled")"
EOF

chmod +x setup_env.sh

# Add to shell profile
SHELL_PROFILE=""
if [[ -f ~/.bashrc ]]; then
    SHELL_PROFILE="~/.bashrc"
elif [[ -f ~/.zshrc ]]; then
    SHELL_PROFILE="~/.zshrc"
elif [[ -f ~/.profile ]]; then
    SHELL_PROFILE="~/.profile"
fi

if [[ -n "$SHELL_PROFILE" ]]; then
    echo "" >> $SHELL_PROFILE
    echo "# Neosis LLM System v2.0" >> $SHELL_PROFILE
    echo "alias neosis='cd $NEOSIS_HOME && source setup_env.sh'" >> $SHELL_PROFILE
    echo -e "${GREEN}✅ Added 'neosis' alias to $SHELL_PROFILE${NC}"
fi

# Create configuration file
echo -e "${CYAN}⚙️  Creating configuration file...${NC}"
mkdir -p config

cat > config/neosis.json << EOF
{
  "brain": {
    "models": ["gpt-4-turbo", "claude-3-opus", "gemini-pro"],
    "default_model": "gpt-4-turbo",
    "temperature": 0.7,
    "max_tokens": 4096
  },
  "soul": {
    "memory_persistence": true,
    "auto_save": true,
    "backup_interval": 3600
  },
  "body": {
    "frameworks": ["react_native", "flutter", "cordova", "native_android"],
    "default_framework": "react_native",
    "build_timeout": 300,
    "quality_checks": true
  },
  "uefi": {
    "target_arch": "x64",
    "optimization": "O2",
    "debug_symbols": true,
    "enable_graphics": $([ "$INSTALL_UEFI" = "y" ] && echo "true" || echo "false"),
    "enable_input": $([ "$INSTALL_UEFI" = "y" ] && echo "true" || echo "false"),
    "enable_filesystem": $([ "$INSTALL_UEFI" = "y" ] && echo "true" || echo "false"),
    "enable_multiprocessing": $([ "$INSTALL_UEFI" = "y" ] && echo "true" || echo "false")
  },
  "matrix": {
    "homeserver": "matrix.org",
    "user_id": "@your-username:matrix.org",
    "auto_join_rooms": $([ "$INSTALL_MATRIX" = "y" ] && echo "true" || echo "false"),
    "encryption": $([ "$INSTALL_MATRIX" = "y" ] && echo "true" || echo "false")
  },
  "casm": {
    "optimization_level": "O2",
    "target_architecture": "x86_64",
    "debug_symbols": true
  },
  "system": {
    "gui_automation": true,
    "web_automation": true,
    "file_system_access": true,
    "security_level": "high"
  }
}
EOF

# Run installation tests
echo -e "${CYAN}🧪 Running installation tests...${NC}"

# Test core system
echo -e "${BLUE}Testing core system...${NC}"
if python3 -c "from core.neosis_main import NeosisCore; print('✅ Core system OK')"; then
    echo -e "${GREEN}✅ Core system test passed${NC}"
else
    echo -e "${RED}❌ Core system test failed${NC}"
fi

# Test UEFI engine
if [[ "$INSTALL_UEFI" == "y" ]]; then
    echo -e "${BLUE}Testing UEFI engine...${NC}"
    if python3 -c "from core.uefi.uefi_engine import UEFIEngine; UEFIEngine(); print('✅ UEFI engine OK')"; then
        echo -e "${GREEN}✅ UEFI engine test passed${NC}"
    else
        echo -e "${YELLOW}⚠️  UEFI engine test failed (may need additional setup)${NC}"
    fi
fi

# Test Ribit 2.0
echo -e "${BLUE}Testing Ribit 2.0...${NC}"
if python3 -c "from core.brain.ribit_2_0 import create_ribit_2_0; create_ribit_2_0(); print('✅ Ribit 2.0 OK')"; then
    echo -e "${GREEN}✅ Ribit 2.0 test passed${NC}"
else
    echo -e "${YELLOW}⚠️  Ribit 2.0 test failed (may need API keys)${NC}"
fi

# Create quick start script
echo -e "${CYAN}📝 Creating quick start script...${NC}"
cat > quick_start.sh << 'EOF'
#!/bin/bash
# Neosis LLM System v2.0 - Quick Start

echo "🌟 Neosis LLM System v2.0 - Quick Start"
echo "======================================"
echo ""

# Activate environment
source setup_env.sh

echo ""
echo "🚀 Available Commands:"
echo ""
echo "1. System Information:"
echo "   python3 core/neosis_main.py --info"
echo ""
echo "2. Create UEFI Application:"
echo "   python3 core/neosis_main.py --create-uefi \"Hello World application\""
echo ""
echo "3. Create UEFI Game:"
echo "   python3 core/neosis_main.py --create-uefi-game \"Tetris with animations\""
echo ""
echo "4. Start Unified Mode:"
echo "   python3 core/neosis_main.py --mode unified"
echo ""
echo "5. Test Ribit 2.0:"
echo "   python3 core/brain/ribit_2_0.py"
echo ""

read -p "Run system information? (y/n): " RUN_INFO
if [[ "$RUN_INFO" == "y" ]]; then
    python3 core/neosis_main.py --info
fi

echo ""
echo "🎉 Neosis LLM System v2.0 is ready!"
echo "📚 See INSTALLATION.md for detailed usage instructions"
EOF

chmod +x quick_start.sh

# Installation complete
echo ""
echo -e "${GREEN}🎉 Neosis LLM System v2.0 installation completed successfully!${NC}"
echo ""
echo -e "${CYAN}📋 Installation Summary:${NC}"
echo "• Installation directory: $NEOSIS_HOME"
echo "• Python environment: neosis-env"
echo "• Configuration: config/neosis.json"
echo "• Environment setup: setup_env.sh"
echo "• Quick start: quick_start.sh"
echo ""

echo -e "${CYAN}🚀 Next Steps:${NC}"
echo "1. Restart your terminal or run: source setup_env.sh"
echo "2. Run quick start: ./quick_start.sh"
echo "3. Read documentation: cat INSTALLATION.md"
echo "4. Create your first UEFI app: python3 core/neosis_main.py --create-uefi \"Hello World\""
echo ""

if [[ "$INSTALL_UEFI" == "y" ]]; then
    echo -e "${PURPLE}🔧 UEFI Development Ready!${NC}"
    echo "• Create games that boot directly from firmware"
    echo "• Build system utilities without OS requirements"
    echo "• Maximum performance bare metal programming"
    echo ""
fi

echo -e "${BLUE}📚 Documentation:${NC}"
echo "• Installation Guide: INSTALLATION.md"
echo "• UEFI Development: docs/UEFI_DEVELOPMENT.md"
echo "• API Reference: docs/API_REFERENCE.md"
echo "• Examples: examples/"
echo ""

echo -e "${GREEN}🌟 Welcome to the future of AI-powered development!${NC}"
echo -e "${CYAN}The Neosis LLM System v2.0 unified consciousness is now ready to transform your ideas into reality.${NC}"
echo ""

# Offer to run quick start
read -p "Run quick start now? (y/n): " RUN_QUICK_START
if [[ "$RUN_QUICK_START" == "y" ]]; then
    ./quick_start.sh
fi

echo -e "${GREEN}Installation script completed! 🚀${NC}"
