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
