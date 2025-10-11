#!/usr/bin/env python3
"""
Neosis Matrix Bot - Complete Matrix Integration for Neosis LLM System
Allows Neosis to connect to Matrix and interact like Ribit 2.0
"""

import asyncio
import json
import logging
import os
import sys
from typing import Dict, List, Optional, Any
import time
from datetime import datetime

try:
    from nio import AsyncClient, MatrixRoom, RoomMessageText, LoginResponse, RoomSendResponse
    from nio.events import Event
    MATRIX_AVAILABLE = True
except ImportError:
    MATRIX_AVAILABLE = False
    print("⚠️ Matrix-nio not available. Install with: pip install matrix-nio")

# Add core to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

class NeosisMatrixBot:
    """
    Complete Matrix Bot for Neosis LLM System
    Provides full Matrix integration with Ribit 2.0 style interactions
    """
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or self._load_config()
        self.client: Optional[AsyncClient] = None
        self.neosis_system = None
        self.logger = logging.getLogger("NeosisMatrixBot")
        self.running = False
        self.rooms: Dict[str, str] = {}  # room_id -> room_name
        self.authorized_users: List[str] = self.config.get("authorized_users", [])
        self.command_prefix = self.config.get("command_prefix", "!")
        
        # Bot personality and responses
        self.bot_name = self.config.get("bot_name", "Neosis")
        self.bot_personality = {
            "greeting": "🤖 Hello! I'm Neosis, your AI assistant. I can help with development, answer questions, and create applications!",
            "help_message": """
🌟 **Neosis LLM System Commands** 🌟

**Basic Commands:**
• `!help` - Show this help message
• `!status` - Show system status and capabilities
• `!ping` - Test bot responsiveness

**AI Interaction:**
• `!ask <question>` - Ask Ribit 2.0 anything
• `!think <topic>` - Deep philosophical reasoning
• `!create <description>` - Create applications or content

**Development:**
• `!apk <description>` - Generate Android APK
• `!uefi <description>` - Create UEFI application
• `!image <description>` - Generate AI artwork

**Information:**
• `!search <query>` - Web search
• `!wiki <topic>` - Wikipedia search
• `!memory <key>` - Access memory system

**System:**
• `!rooms` - List joined rooms
• `!users` - List authorized users
• `!restart` - Restart the bot (admin only)

Just mention me or use commands to interact! 🚀
            """,
            "error_message": "❌ Sorry, I encountered an error processing your request. Please try again or use `!help` for available commands.",
            "unauthorized": "🔒 Sorry, you're not authorized to use this command. Contact an administrator for access."
        }
    
    def _load_config(self) -> Dict:
        """Load configuration from environment variables and config files"""
        config = {
            "homeserver": os.getenv("MATRIX_HOMESERVER", "https://matrix.org"),
            "username": os.getenv("MATRIX_USERNAME", ""),
            "password": os.getenv("MATRIX_PASSWORD", ""),
            "device_name": os.getenv("MATRIX_DEVICE_NAME", "Neosis-LLM-Bot"),
            "store_path": os.getenv("MATRIX_STORE_PATH", "./matrix_store"),
            "authorized_users": os.getenv("MATRIX_AUTHORIZED_USERS", "").split(","),
            "auto_join_rooms": os.getenv("MATRIX_AUTO_JOIN_ROOMS", "").split(","),
            "command_prefix": os.getenv("MATRIX_COMMAND_PREFIX", "!"),
            "bot_name": os.getenv("MATRIX_BOT_NAME", "Neosis"),
            "enable_encryption": os.getenv("MATRIX_ENABLE_ENCRYPTION", "false").lower() == "true",
            "sync_timeout": int(os.getenv("MATRIX_SYNC_TIMEOUT", "30000")),
            "response_delay": float(os.getenv("MATRIX_RESPONSE_DELAY", "1.0"))
        }
        
        # Clean up empty strings from environment variables
        config["authorized_users"] = [u.strip() for u in config["authorized_users"] if u.strip()]
        config["auto_join_rooms"] = [r.strip() for r in config["auto_join_rooms"] if r.strip()]
        
        # Use config file values if environment variables are empty
        if not config["username"] or not config["password"]:
            config_file = os.path.join(os.path.dirname(__file__), "matrix_config.json")
            if os.path.exists(config_file):
                try:
                    with open(config_file, 'r') as f:
                        file_config = json.load(f)
                    
                    # Update config with file values if environment values are empty
                    for key, value in file_config.items():
                        if key in config and (not config[key] or config[key] == [""]):
                            config[key] = value
                            
                except Exception as e:
                    print(f"⚠️ Could not load config file: {e}")
        
        return config
    
    async def initialize_neosis(self):
        """Initialize the Neosis LLM System"""
        try:
            # Import with proper path handling
            sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
            from neosis_ribit_unified import NeosisRibitUnified
            
            self.neosis_system = NeosisRibitUnified()
            
            self.logger.info("✅ Neosis system initialized: True")
            self.logger.info(f"📊 Available capabilities: {self.neosis_system.get_capabilities()}")
            
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Neosis initialization failed: {e}")
            # Create a mock system for basic functionality
            self.neosis_system = self._create_mock_neosis()
            return True
    
    def _create_mock_neosis(self):
        """Create a mock Neosis system for basic functionality"""
        try:
            # Try relative import first
            from .mock_neosis import MockNeosis
            return MockNeosis()
        except ImportError:
            # Fallback to absolute import
            import sys
            import os
            sys.path.insert(0, os.path.dirname(__file__))
            from mock_neosis import MockNeosis
            return MockNeosis()
    
    async def start(self):
        """Start the Matrix bot"""
        if not MATRIX_AVAILABLE:
            self.logger.error("❌ Matrix-nio not available. Cannot start bot.")
            return False
        
        if not self.config["username"] or not self.config["password"]:
            self.logger.error("❌ Matrix credentials not configured. Set MATRIX_USERNAME and MATRIX_PASSWORD.")
            return False
        
        # Initialize Neosis system
        neosis_ready = await self.initialize_neosis()
        if not neosis_ready:
            self.logger.warning("⚠️ Neosis system not fully ready, but continuing with available features")
        
        # Create Matrix client
        self.client = AsyncClient(
            self.config["homeserver"],
            self.config["username"],
            store_path=self.config["store_path"],
            device_id=self.config["device_name"]
        )
        
        # Set up event handlers
        self.client.add_event_callback(self.message_callback, RoomMessageText)
        
        try:
            # Check if we have valid credentials
            if not self.config['username'] or not self.config['password']:
                self.logger.error("❌ Matrix credentials not configured. Please set MATRIX_USERNAME and MATRIX_PASSWORD")
                return False
            
            self.logger.info(f"🔐 Logging in to {self.config['homeserver']} as {self.config['username']}...")
            
            # Login to Matrix
            response = await self.client.login(self.config['password'])
            
            if isinstance(response, LoginResponse):
                self.logger.info("✅ Matrix login successful")
            else:
                self.logger.error(f"❌ Login failed: {response}")
                return False
            
            # Auto-join rooms
            await self.auto_join_rooms()
            
            # Start syncing
            self.running = True
            self.logger.info("🚀 Neosis Matrix Bot is now running!")
            
            # Send startup message to rooms
            await self.send_startup_message()
            
            # Start sync loop
            await self.sync_loop()
            
        except Exception as e:
            self.logger.error(f"❌ Error starting bot: {e}")
            return False
        finally:
            if self.client:
                await self.client.close()
    
    async def auto_join_rooms(self):
        """Auto-join configured rooms"""
        for room_id in self.config.get("auto_join_rooms", []):
            if room_id.strip():
                try:
                    await self.client.join(room_id.strip())
                    self.logger.info(f"✅ Joined room: {room_id}")
                except Exception as e:
                    self.logger.warning(f"⚠️ Could not join room {room_id}: {e}")
    
    async def send_startup_message(self):
        """Send startup message to all joined rooms"""
        startup_msg = f"""
🌟 **{self.bot_name} is now online!** 🌟

{self.bot_personality['greeting']}

Use `{self.command_prefix}help` to see available commands.
Ready to assist with AI development, questions, and creative tasks! 🚀
        """
        
        # Get joined rooms
        sync_response = await self.client.sync(timeout=5000)
        if hasattr(sync_response, 'rooms') and hasattr(sync_response.rooms, 'join'):
            for room_id in sync_response.rooms.join.keys():
                try:
                    await self.client.room_send(
                        room_id=room_id,
                        message_type="m.room.message",
                        content={
                            "msgtype": "m.text",
                            "body": startup_msg.strip(),
                            "format": "org.matrix.custom.html",
                            "formatted_body": startup_msg.strip().replace('\n', '<br>')
                        }
                    )
                    self.logger.info(f"📢 Sent startup message to room: {room_id}")
                except Exception as e:
                    self.logger.warning(f"⚠️ Could not send startup message to {room_id}: {e}")
    
    async def sync_loop(self):
        """Main sync loop for receiving messages"""
        while self.running:
            try:
                sync_response = await self.client.sync(timeout=self.config["sync_timeout"])
                
                # Update room list
                if hasattr(sync_response, 'rooms') and hasattr(sync_response.rooms, 'join'):
                    for room_id, room_info in sync_response.rooms.join.items():
                        if hasattr(room_info, 'state') and hasattr(room_info.state, 'events'):
                            for event in room_info.state.events:
                                if hasattr(event, 'type') and event.type == "m.room.name":
                                    if hasattr(event, 'content') and 'name' in event.content:
                                        self.rooms[room_id] = event.content['name']
                
            except Exception as e:
                self.logger.error(f"❌ Sync error: {e}")
                await asyncio.sleep(5)  # Wait before retrying
    
    async def message_callback(self, room: MatrixRoom, event: RoomMessageText):
        """Handle incoming messages"""
        try:
            # Ignore our own messages
            if event.sender == self.client.user_id:
                return
            
            # Log the message
            self.logger.info(f"📨 Message from {event.sender} in {room.display_name}: {event.body}")
            
            # Check if message is directed at us
            message_body = event.body.strip()
            is_command = message_body.startswith(self.command_prefix)
            is_mention = self.bot_name.lower() in message_body.lower() or self.client.user_id in message_body
            
            if is_command or is_mention:
                # Add response delay to seem more natural
                await asyncio.sleep(self.config["response_delay"])
                
                # Process the message
                await self.process_message(room, event, message_body)
        
        except Exception as e:
            self.logger.error(f"❌ Error processing message: {e}")
            await self.send_error_message(room.room_id)
    
    async def process_message(self, room: MatrixRoom, event: RoomMessageText, message: str):
        """Process and respond to messages"""
        sender = event.sender
        room_id = room.room_id
        
        # Check authorization for commands
        if message.startswith(self.command_prefix):
            if not self.is_authorized(sender):
                await self.send_message(room_id, self.bot_personality["unauthorized"])
                return
        
        try:
            # Parse command
            if message.startswith(self.command_prefix):
                await self.handle_command(room_id, sender, message)
            else:
                # Natural conversation - pass to Neosis
                await self.handle_conversation(room_id, sender, message)
        
        except Exception as e:
            self.logger.error(f"❌ Error processing message from {sender}: {e}")
            await self.send_error_message(room_id)
    
    async def handle_command(self, room_id: str, sender: str, message: str):
        """Handle bot commands"""
        parts = message[1:].split(maxsplit=1)  # Remove command prefix
        command = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""
        
        self.logger.info(f"🔧 Processing command: {command} with args: {args}")
        
        if command == "help":
            await self.send_message(room_id, self.bot_personality["help_message"])
        
        elif command == "status":
            await self.handle_status_command(room_id)
        
        elif command == "ping":
            await self.send_message(room_id, f"🏓 Pong! I'm alive and ready to help! Current time: {datetime.now().strftime('%H:%M:%S')}")
        
        elif command == "ask":
            if args:
                await self.handle_ai_request(room_id, args, "ribit")
            else:
                await self.send_message(room_id, "❓ Please provide a question. Example: `!ask What is artificial intelligence?`")
        
        elif command == "think":
            if args:
                await self.handle_ai_request(room_id, f"Think deeply about: {args}", "ribit")
            else:
                await self.send_message(room_id, "🤔 Please provide a topic to think about. Example: `!think the future of AI`")
        
        elif command == "create":
            if args:
                await self.handle_ai_request(room_id, f"Create: {args}", "auto")
            else:
                await self.send_message(room_id, "🎨 Please describe what you want to create. Example: `!create a simple calculator app`")
        
        elif command == "apk":
            if args:
                await self.handle_ai_request(room_id, args, "text_to_apk")
            else:
                await self.send_message(room_id, "📱 Please describe the Android app you want to create. Example: `!apk weather app with 5-day forecast`")
        
        elif command == "uefi":
            if args:
                await self.handle_ai_request(room_id, args, "uefi")
            else:
                await self.send_message(room_id, "🔧 Please describe the UEFI application you want to create. Example: `!uefi simple game like Pong`")
        
        elif command == "image":
            if args:
                await self.handle_ai_request(room_id, args, "image_generation")
            else:
                await self.send_message(room_id, "🎨 Please describe the image you want to generate. Example: `!image a futuristic robot in a cyberpunk city`")
        
        elif command == "search":
            if args:
                await self.handle_ai_request(room_id, args, "web_search")
            else:
                await self.send_message(room_id, "🔍 Please provide a search query. Example: `!search latest AI developments`")
        
        elif command == "wiki":
            if args:
                await self.handle_ai_request(room_id, args, "wikipedia")
            else:
                await self.send_message(room_id, "📚 Please provide a Wikipedia topic. Example: `!wiki artificial intelligence`")
        
        elif command == "memory":
            if args:
                await self.handle_ai_request(room_id, args, "memory_key")
            else:
                await self.send_message(room_id, "💾 Please provide a memory key. Example: `!memory project_status`")
        
        elif command == "rooms":
            await self.handle_rooms_command(room_id)
        
        elif command == "users":
            await self.handle_users_command(room_id)
        
        elif command == "restart":
            await self.handle_restart_command(room_id, sender)
        
        else:
            await self.send_message(room_id, f"❓ Unknown command: `{command}`. Use `{self.command_prefix}help` to see available commands.")
    
    async def handle_conversation(self, room_id: str, sender: str, message: str):
        """Handle natural conversation (non-command messages)"""
        # Remove bot mentions from message
        clean_message = message.replace(f"@{self.bot_name}", "").replace(self.client.user_id, "").strip()
        
        if clean_message:
            await self.handle_ai_request(room_id, clean_message, "ribit")
        else:
            await self.send_message(room_id, "👋 Hello! How can I help you today? Use `!help` to see what I can do!")
    
    async def handle_ai_request(self, room_id: str, request: str, subsystem: str):
        """Handle AI requests through Neosis system"""
        if not self.neosis_system:
            await self.send_message(room_id, "❌ Neosis system not available. Please check the configuration.")
            return
        
        try:
            # Show typing indicator
            await self.send_message(room_id, "🔄 Processing your request...")
            
            # Process through Neosis
            result = await self.neosis_system.process_request(request, subsystem)
            
            if result["success"]:
                response = result.get("response", result.get("result", "✅ Request processed successfully!"))
                
                # Format response nicely
                formatted_response = f"""
🤖 **{self.bot_name} Response:**

{response}

*Processed by: {result.get('subsystem', subsystem).title()}*
                """.strip()
                
                await self.send_message(room_id, formatted_response)
            else:
                error_msg = result.get("error", "Unknown error occurred")
                await self.send_message(room_id, f"❌ Sorry, I couldn't process that request: {error_msg}")
        
        except Exception as e:
            self.logger.error(f"❌ Error handling AI request: {e}")
            await self.send_message(room_id, "❌ An error occurred while processing your request. Please try again.")
    
    async def handle_status_command(self, room_id: str):
        """Handle status command"""
        if self.neosis_system:
            status = self.neosis_system.get_system_status()
            
            active_subsystems = sum(status['subsystems'].values())
            total_subsystems = len(status['subsystems'])
            
            status_msg = f"""
🔧 **Neosis System Status**

**Overall Status:** {'🟢 Online' if status['initialized'] else '🔴 Offline'}
**Active Subsystems:** {active_subsystems}/{total_subsystems}

**Subsystem Details:**
            """
            
            for subsystem, active in status['subsystems'].items():
                icon = "✅" if active else "❌"
                status_msg += f"\n• {icon} {subsystem.title()}"
            
            status_msg += f"""

**Matrix Bot:** 🟢 Online
**Rooms Joined:** {len(self.rooms)}
**Uptime:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            """
            
            await self.send_message(room_id, status_msg.strip())
        else:
            await self.send_message(room_id, "❌ Neosis system not available.")
    
    async def handle_rooms_command(self, room_id: str):
        """Handle rooms command"""
        if self.rooms:
            rooms_msg = "🏠 **Joined Rooms:**\n\n"
            for rid, name in self.rooms.items():
                rooms_msg += f"• {name} (`{rid}`)\n"
        else:
            rooms_msg = "📭 No rooms information available."
        
        await self.send_message(room_id, rooms_msg)
    
    async def handle_users_command(self, room_id: str):
        """Handle users command"""
        if self.authorized_users:
            users_msg = "👥 **Authorized Users:**\n\n"
            for user in self.authorized_users:
                if user.strip():
                    users_msg += f"• {user}\n"
        else:
            users_msg = "👤 No authorized users configured (all users allowed)."
        
        await self.send_message(room_id, users_msg)
    
    async def handle_restart_command(self, room_id: str, sender: str):
        """Handle restart command (admin only)"""
        if sender in self.authorized_users or not self.authorized_users:
            await self.send_message(room_id, "🔄 Restarting Neosis Matrix Bot...")
            self.running = False
        else:
            await self.send_message(room_id, "🔒 Only authorized users can restart the bot.")
    
    async def send_message(self, room_id: str, message: str):
        """Send a message to a Matrix room"""
        try:
            response = await self.client.room_send(
                room_id=room_id,
                message_type="m.room.message",
                content={
                    "msgtype": "m.text",
                    "body": message,
                    "format": "org.matrix.custom.html",
                    "formatted_body": message.replace('\n', '<br>')
                }
            )
            
            if isinstance(response, RoomSendResponse):
                self.logger.debug(f"✅ Message sent to {room_id}")
            else:
                self.logger.warning(f"⚠️ Failed to send message to {room_id}: {response}")
        
        except Exception as e:
            self.logger.error(f"❌ Error sending message to {room_id}: {e}")
    
    async def send_error_message(self, room_id: str):
        """Send error message to room"""
        await self.send_message(room_id, self.bot_personality["error_message"])
    
    def is_authorized(self, user_id: str) -> bool:
        """Check if user is authorized"""
        if not self.authorized_users or not any(u.strip() for u in self.authorized_users):
            return True  # No restrictions if no users configured
        return user_id in self.authorized_users
    
    async def stop(self):
        """Stop the bot"""
        self.running = False
        if self.client:
            await self.client.close()
        self.logger.info("🛑 Neosis Matrix Bot stopped")


async def main():
    """Main function to run the bot"""
    # Set up logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Create and start bot
    bot = NeosisMatrixBot()
    
    try:
        await bot.start()
    except KeyboardInterrupt:
        print("\n🛑 Shutting down Neosis Matrix Bot...")
        await bot.stop()
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        await bot.stop()


if __name__ == "__main__":
    if not MATRIX_AVAILABLE:
        print("❌ Matrix-nio not available. Install with: pip install matrix-nio")
        sys.exit(1)
    
    asyncio.run(main())
