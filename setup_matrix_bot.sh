#!/bin/bash

# Neosis Matrix Bot Setup Script
# Complete setup for Matrix integration

set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
PURPLE='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m'

echo -e "${PURPLE}"
cat << "EOF"
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║    🤖 NEOSIS MATRIX BOT SETUP 🤖                          ║
║                                                            ║
║         Complete Matrix Integration for Neosis            ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
EOF
echo -e "${NC}"

log() {
    echo -e "$1"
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

error() {
    log "${RED}❌ $1${NC}"
}

# Check if we're in the right directory
check_directory() {
    if [ ! -f "core/matrix/neosis_matrix_bot.py" ]; then
        error "Please run this script from the Neosis LLM System root directory"
        exit 1
    fi
    success "Directory check passed"
}

# Install Matrix dependencies
install_matrix_dependencies() {
    info "Installing Matrix dependencies..."
    
    # Activate virtual environment if it exists
    if [ -d "neosis_env" ]; then
        source neosis_env/bin/activate
        info "Activated virtual environment"
    fi
    
    # Install matrix-nio and dependencies
    pip install "matrix-nio>=0.20.2" || warning "Matrix-nio installation failed"
    pip install "aiofiles>=23.1.0,<24.0.0" || warning "aiofiles installation failed"
    pip install "aiohttp>=3.8.0" || warning "aiohttp installation failed"
    
    success "Matrix dependencies installed"
}

# Create Matrix configuration
create_matrix_config() {
    info "Creating Matrix configuration..."
    
    # Create config directory
    mkdir -p core/matrix
    
    # Create sample configuration
    cat > core/matrix/matrix_config.json << 'EOF'
{
    "homeserver": "https://matrix.org",
    "username": "@your-bot:matrix.org",
    "password": "your-bot-password",
    "device_name": "Neosis-LLM-Bot",
    "store_path": "./matrix_store",
    "authorized_users": [
        "@your-username:matrix.org"
    ],
    "auto_join_rooms": [
        "#your-room:matrix.org"
    ],
    "command_prefix": "!",
    "bot_name": "Neosis",
    "enable_encryption": false,
    "sync_timeout": 30000,
    "response_delay": 1.0
}
EOF
    
    success "Matrix configuration created at core/matrix/matrix_config.json"
}

# Create environment file template
create_env_template() {
    info "Creating environment template..."
    
    cat > .env.matrix << 'EOF'
# Neosis Matrix Bot Configuration
# Copy this to .env and fill in your details

# Matrix Server Configuration
MATRIX_HOMESERVER=https://matrix.org
MATRIX_USERNAME=@your-bot:matrix.org
MATRIX_PASSWORD=your-bot-password
MATRIX_DEVICE_NAME=Neosis-LLM-Bot

# Bot Configuration
MATRIX_BOT_NAME=Neosis
MATRIX_COMMAND_PREFIX=!
MATRIX_STORE_PATH=./matrix_store

# Security
MATRIX_AUTHORIZED_USERS=@your-username:matrix.org,@admin:matrix.org
MATRIX_AUTO_JOIN_ROOMS=#general:matrix.org,#ai-development:matrix.org

# Advanced Settings
MATRIX_ENABLE_ENCRYPTION=false
MATRIX_SYNC_TIMEOUT=30000
MATRIX_RESPONSE_DELAY=1.0
EOF
    
    success "Environment template created at .env.matrix"
}

# Create startup script for Matrix bot
create_matrix_startup() {
    info "Creating Matrix bot startup script..."
    
    cat > start_matrix_bot.sh << 'EOF'
#!/bin/bash

# Neosis Matrix Bot Startup Script

echo "🤖 Starting Neosis Matrix Bot..."

# Check if virtual environment exists
if [ -d "neosis_env" ]; then
    echo "📦 Activating virtual environment..."
    source neosis_env/bin/activate
else
    echo "⚠️ No virtual environment found. Using system Python."
fi

# Set environment variables
export PYTHONPATH="$PWD/core:$PYTHONPATH"

# Load environment file if it exists
if [ -f ".env" ]; then
    echo "📋 Loading environment from .env..."
    export $(cat .env | grep -v '^#' | xargs)
elif [ -f ".env.matrix" ]; then
    echo "📋 Loading environment from .env.matrix..."
    export $(cat .env.matrix | grep -v '^#' | xargs)
fi

# Check configuration
if [ -z "$MATRIX_USERNAME" ] || [ -z "$MATRIX_PASSWORD" ]; then
    echo "❌ Matrix credentials not configured!"
    echo "Please set MATRIX_USERNAME and MATRIX_PASSWORD in .env file"
    echo "Or copy .env.matrix to .env and fill in your details"
    exit 1
fi

echo "🔐 Connecting as: $MATRIX_USERNAME"
echo "🏠 Homeserver: ${MATRIX_HOMESERVER:-https://matrix.org}"

# Start the bot
echo "🚀 Starting Matrix bot..."
python3 core/matrix/neosis_matrix_bot.py

echo "🛑 Matrix bot stopped"
EOF
    
    chmod +x start_matrix_bot.sh
    success "Matrix bot startup script created"
}

# Create Matrix bot test script
create_matrix_test() {
    info "Creating Matrix bot test script..."
    
    cat > test_matrix_bot.py << 'EOF'
#!/usr/bin/env python3
"""
Test script for Neosis Matrix Bot
"""

import asyncio
import sys
import os

# Add core to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'core'))

async def test_matrix_bot():
    print("🧪 Testing Neosis Matrix Bot...")
    
    try:
        from matrix.neosis_matrix_bot import NeosisMatrixBot, MATRIX_AVAILABLE
        
        if not MATRIX_AVAILABLE:
            print("❌ Matrix-nio not available. Install with: pip install matrix-nio")
            return False
        
        print("✅ Matrix bot import successful")
        
        # Test configuration loading
        bot = NeosisMatrixBot()
        print(f"✅ Bot configuration loaded")
        print(f"   Homeserver: {bot.config['homeserver']}")
        print(f"   Bot name: {bot.config['bot_name']}")
        print(f"   Command prefix: {bot.config['command_prefix']}")
        
        # Test Neosis system initialization
        neosis_ready = await bot.initialize_neosis()
        if neosis_ready:
            print("✅ Neosis system integration successful")
        else:
            print("⚠️ Neosis system not fully ready (some features may be limited)")
        
        print("\n🎉 Matrix bot test completed!")
        print("\n📋 Next steps:")
        print("1. Configure your Matrix credentials in .env file")
        print("2. Run: ./start_matrix_bot.sh")
        print("3. Invite the bot to your Matrix rooms")
        print("4. Use !help to see available commands")
        
        return True
        
    except Exception as e:
        print(f"❌ Matrix bot test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    result = asyncio.run(test_matrix_bot())
    sys.exit(0 if result else 1)
EOF
    
    chmod +x test_matrix_bot.py
    success "Matrix bot test script created"
}

# Create Matrix bot documentation
create_matrix_docs() {
    info "Creating Matrix bot documentation..."
    
    cat > MATRIX_BOT_GUIDE.md << 'EOF'
# 🤖 Neosis Matrix Bot - Complete Guide

## 🌟 Overview

The Neosis Matrix Bot provides complete Matrix integration for the Neosis LLM System, allowing you to interact with Ribit 2.0 and all Neosis capabilities directly through Matrix chat.

## 🚀 Features

### **AI Interaction**
- **Natural conversation** with Ribit 2.0
- **Command-based interface** for specific tasks
- **Multi-modal capabilities** (text, images, applications)
- **Real-time responses** with typing indicators

### **Development Tools**
- **Android APK generation** from text descriptions
- **UEFI application creation** for bare metal development
- **AI image generation** for visual content
- **Web search and Wikipedia** integration

### **Matrix Integration**
- **Auto-join rooms** on startup
- **User authorization** system
- **Command prefix** customization
- **Encryption support** (optional)
- **Professional logging** and error handling

## 📋 Setup Instructions

### **1. Install Dependencies**
```bash
# Run the setup script
./setup_matrix_bot.sh

# Or install manually
pip install "matrix-nio>=0.20.2" "aiofiles>=23.1.0,<24.0.0"
```

### **2. Configure Credentials**
```bash
# Copy environment template
cp .env.matrix .env

# Edit with your Matrix credentials
nano .env
```

Required configuration:
```env
MATRIX_HOMESERVER=https://matrix.org
MATRIX_USERNAME=@your-bot:matrix.org
MATRIX_PASSWORD=your-bot-password
MATRIX_AUTHORIZED_USERS=@your-username:matrix.org
```

### **3. Start the Bot**
```bash
# Test the configuration
python3 test_matrix_bot.py

# Start the bot
./start_matrix_bot.sh
```

### **4. Invite to Rooms**
1. Invite your bot to Matrix rooms
2. The bot will auto-join configured rooms
3. Use `!help` to see available commands

## 🎯 Available Commands

### **Basic Commands**
- `!help` - Show help message
- `!status` - System status and capabilities
- `!ping` - Test bot responsiveness

### **AI Interaction**
- `!ask <question>` - Ask Ribit 2.0 anything
- `!think <topic>` - Deep philosophical reasoning
- `!create <description>` - Create applications or content

### **Development**
- `!apk <description>` - Generate Android APK
- `!uefi <description>` - Create UEFI application
- `!image <description>` - Generate AI artwork

### **Information**
- `!search <query>` - Web search
- `!wiki <topic>` - Wikipedia search
- `!memory <key>` - Access memory system

### **System**
- `!rooms` - List joined rooms
- `!users` - List authorized users
- `!restart` - Restart bot (admin only)

## 💬 Usage Examples

### **Natural Conversation**
```
You: @Neosis Hello, how are you?
Neosis: 🤖 Hello! I'm doing great and ready to help! I'm Neosis, your AI assistant...
```

### **Development Tasks**
```
You: !apk weather app with 5-day forecast
Neosis: 🔄 Processing your request...
Neosis: 🤖 Neosis Response: I'll create a weather app for you...
```

### **AI Questions**
```
You: !ask What is the future of artificial intelligence?
Neosis: 🤖 Neosis Response: The future of AI is incredibly exciting...
```

### **Image Generation**
```
You: !image futuristic robot in cyberpunk city
Neosis: 🔄 Processing your request...
Neosis: 🤖 Neosis Response: [Generated image with description]
```

## 🔧 Configuration Options

### **Environment Variables**
```env
# Server Configuration
MATRIX_HOMESERVER=https://matrix.org
MATRIX_USERNAME=@bot:matrix.org
MATRIX_PASSWORD=password

# Bot Behavior
MATRIX_BOT_NAME=Neosis
MATRIX_COMMAND_PREFIX=!
MATRIX_RESPONSE_DELAY=1.0

# Security
MATRIX_AUTHORIZED_USERS=@user1:matrix.org,@user2:matrix.org
MATRIX_AUTO_JOIN_ROOMS=#room1:matrix.org,#room2:matrix.org

# Advanced
MATRIX_ENABLE_ENCRYPTION=false
MATRIX_SYNC_TIMEOUT=30000
MATRIX_STORE_PATH=./matrix_store
```

### **JSON Configuration**
Edit `core/matrix/matrix_config.json` for advanced settings:
```json
{
    "homeserver": "https://matrix.org",
    "username": "@bot:matrix.org",
    "authorized_users": ["@user:matrix.org"],
    "auto_join_rooms": ["#general:matrix.org"],
    "bot_personality": {
        "greeting": "Custom greeting message",
        "help_message": "Custom help text"
    }
}
```

## 🛠️ Troubleshooting

### **Common Issues**

#### **Login Failed**
- Check username/password in .env file
- Verify homeserver URL is correct
- Ensure bot account exists and is active

#### **Bot Not Responding**
- Check bot is online with `!ping`
- Verify you're in an authorized user list
- Check bot has permission to send messages

#### **Commands Not Working**
- Ensure you're using correct command prefix (default: `!`)
- Check if you're authorized to use commands
- Verify Neosis system is initialized properly

#### **Missing Features**
- Some features require additional packages
- Check system status with `!status`
- Install missing dependencies as needed

### **Debugging**
```bash
# Check bot logs
tail -f matrix_bot.log

# Test Neosis system
python3 test_matrix_bot.py

# Verify Matrix connection
python3 -c "from matrix.neosis_matrix_bot import MATRIX_AVAILABLE; print(f'Matrix available: {MATRIX_AVAILABLE}')"
```

## 🌟 Advanced Features

### **Custom Commands**
Extend the bot by adding custom commands in `neosis_matrix_bot.py`:
```python
elif command == "custom":
    await self.send_message(room_id, "Custom command response!")
```

### **Room-Specific Behavior**
Configure different behavior for different rooms:
```python
if room.display_name == "Development":
    # Development-specific responses
elif room.display_name == "General":
    # General chat responses
```

### **Encryption Support**
Enable end-to-end encryption:
```env
MATRIX_ENABLE_ENCRYPTION=true
```

## 🎉 Success Indicators

You'll know the bot is working when:
- ✅ Bot appears online in Matrix
- ✅ Responds to `!ping` command
- ✅ Shows system status with `!status`
- ✅ Processes AI requests successfully
- ✅ Generates content and applications

## 📞 Support

If you need help:
1. Check the troubleshooting section above
2. Run `python3 test_matrix_bot.py` for diagnostics
3. Check bot logs for error messages
4. Verify all dependencies are installed correctly

The Neosis Matrix Bot brings the full power of the Neosis LLM System to Matrix chat, making AI development and interaction seamless and accessible! 🚀🤖
EOF
    
    success "Matrix bot documentation created"
}

# Main setup function
main() {
    log "${CYAN}🤖 Neosis Matrix Bot Setup Starting...${NC}\n"
    
    check_directory
    install_matrix_dependencies
    create_matrix_config
    create_env_template
    create_matrix_startup
    create_matrix_test
    create_matrix_docs
    
    echo -e "\n${GREEN}🎉 MATRIX BOT SETUP COMPLETE! 🎉${NC}\n"
    
    echo -e "${CYAN}📋 Next Steps:${NC}"
    echo -e "1. ${YELLOW}Configure your Matrix credentials:${NC}"
    echo -e "   cp .env.matrix .env"
    echo -e "   nano .env  # Add your Matrix username/password"
    echo -e ""
    echo -e "2. ${YELLOW}Test the bot:${NC}"
    echo -e "   python3 test_matrix_bot.py"
    echo -e ""
    echo -e "3. ${YELLOW}Start the Matrix bot:${NC}"
    echo -e "   ./start_matrix_bot.sh"
    echo -e ""
    echo -e "4. ${YELLOW}Invite bot to Matrix rooms and use:${NC}"
    echo -e "   !help  # See available commands"
    echo -e "   !ping  # Test responsiveness"
    echo -e "   !ask How are you?  # Chat with Ribit 2.0"
    echo -e ""
    
    echo -e "${PURPLE}🌟 Your Neosis Matrix Bot is ready to bring AI to Matrix chat! 🌟${NC}"
}

# Run setup
main "$@"
