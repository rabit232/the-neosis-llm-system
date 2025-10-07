#!/usr/bin/env python3
"""
Neosis Matrix Client - Advanced Matrix Protocol Integration
Enables Neosis to communicate through Matrix/Element with administrators
"""

import asyncio
import json
import logging
import aiohttp
import time
from typing import Dict, List, Optional, Any, Callable
from datetime import datetime
from urllib.parse import urljoin

class MatrixClient:
    """
    Advanced Matrix client for Neosis LLM System
    Provides secure communication with administrators
    """
    
    def __init__(self, 
                 homeserver: str = "https://matrix.org",
                 user_id: str = "@neosis.system.official:matrix.org",
                 access_token: Optional[str] = None):
        """
        Initialize Matrix client
        """
        self.homeserver = homeserver.rstrip('/')
        self.user_id = user_id
        self.access_token = access_token
        self.device_id = "NEOSIS_SYSTEM_001"
        
        # API endpoints
        self.api_base = f"{self.homeserver}/_matrix/client/r0"
        
        # State management
        self.connected = False
        self.joined_rooms = {}
        self.administrators = [
            "@project-singularity:matrix.org",
            "@rabit232:envs.net"
        ]
        
        # Event handlers
        self.message_handlers = []
        self.command_handlers = {}
        
        # Session management
        self.session = None
        self.sync_token = None
        self.running = False
        
        # Setup logging
        self.logger = logging.getLogger('NeosisMatrix')
    
    async def login(self, password: str) -> bool:
        """
        Login to Matrix homeserver
        """
        try:
            self.session = aiohttp.ClientSession()
            
            login_data = {
                "type": "m.login.password",
                "user": self.user_id,
                "password": password,
                "device_id": self.device_id,
                "initial_device_display_name": "Neosis LLM System"
            }
            
            async with self.session.post(
                f"{self.api_base}/login",
                json=login_data
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    self.access_token = data["access_token"]
                    self.user_id = data["user_id"]
                    self.connected = True
                    
                    self.logger.info(f"✅ Logged in as {self.user_id}")
                    return True
                else:
                    error_data = await response.json()
                    self.logger.error(f"❌ Login failed: {error_data}")
                    return False
                    
        except Exception as e:
            self.logger.error(f"❌ Login error: {e}")
            return False
    
    async def connect_with_token(self, access_token: str) -> bool:
        """
        Connect using existing access token
        """
        try:
            self.access_token = access_token
            self.session = aiohttp.ClientSession()
            
            # Verify token by getting user info
            headers = {"Authorization": f"Bearer {self.access_token}"}
            async with self.session.get(
                f"{self.api_base}/account/whoami",
                headers=headers
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    self.user_id = data["user_id"]
                    self.connected = True
                    
                    self.logger.info(f"✅ Connected as {self.user_id}")
                    return True
                else:
                    self.logger.error(f"❌ Token verification failed")
                    return False
                    
        except Exception as e:
            self.logger.error(f"❌ Connection error: {e}")
            return False
    
    async def join_room(self, room_id: str) -> bool:
        """
        Join a Matrix room
        """
        if not self.connected:
            self.logger.error("❌ Not connected to Matrix")
            return False
        
        try:
            headers = {"Authorization": f"Bearer {self.access_token}"}
            
            async with self.session.post(
                f"{self.api_base}/rooms/{room_id}/join",
                headers=headers,
                json={}
            ) as response:
                if response.status == 200:
                    self.joined_rooms[room_id] = {
                        "joined_at": datetime.now().isoformat(),
                        "active": True
                    }
                    self.logger.info(f"✅ Joined room: {room_id}")
                    return True
                else:
                    error_data = await response.json()
                    self.logger.error(f"❌ Failed to join {room_id}: {error_data}")
                    return False
                    
        except Exception as e:
            self.logger.error(f"❌ Join room error: {e}")
            return False
    
    async def send_message(self, room_id: str, message: str, msg_type: str = "m.text") -> bool:
        """
        Send message to Matrix room
        """
        if not self.connected:
            self.logger.error("❌ Not connected to Matrix")
            return False
        
        try:
            headers = {
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json"
            }
            
            event_data = {
                "msgtype": msg_type,
                "body": message
            }
            
            # Generate transaction ID
            txn_id = f"neosis_{int(time.time() * 1000)}"
            
            async with self.session.put(
                f"{self.api_base}/rooms/{room_id}/send/m.room.message/{txn_id}",
                headers=headers,
                json=event_data
            ) as response:
                if response.status == 200:
                    self.logger.info(f"📤 Sent to {room_id}: {message}")
                    return True
                else:
                    error_data = await response.json()
                    self.logger.error(f"❌ Send failed: {error_data}")
                    return False
                    
        except Exception as e:
            self.logger.error(f"❌ Send message error: {e}")
            return False
    
    async def send_formatted_message(self, room_id: str, text: str, html: str) -> bool:
        """
        Send formatted message with HTML
        """
        if not self.connected:
            return False
        
        try:
            headers = {
                "Authorization": f"Bearer {self.access_token}",
                "Content-Type": "application/json"
            }
            
            event_data = {
                "msgtype": "m.text",
                "body": text,
                "format": "org.matrix.custom.html",
                "formatted_body": html
            }
            
            txn_id = f"neosis_fmt_{int(time.time() * 1000)}"
            
            async with self.session.put(
                f"{self.api_base}/rooms/{room_id}/send/m.room.message/{txn_id}",
                headers=headers,
                json=event_data
            ) as response:
                return response.status == 200
                
        except Exception as e:
            self.logger.error(f"❌ Send formatted message error: {e}")
            return False
    
    async def start_sync(self):
        """
        Start syncing with Matrix server for real-time events
        """
        if not self.connected:
            self.logger.error("❌ Not connected to Matrix")
            return
        
        self.running = True
        self.logger.info("🔄 Starting Matrix sync...")
        
        while self.running:
            try:
                await self._sync_once()
                await asyncio.sleep(1)  # Brief pause between syncs
                
            except Exception as e:
                self.logger.error(f"❌ Sync error: {e}")
                await asyncio.sleep(5)  # Longer pause on error
    
    async def _sync_once(self):
        """
        Perform one sync operation
        """
        headers = {"Authorization": f"Bearer {self.access_token}"}
        
        params = {"timeout": 30000}  # 30 second timeout
        if self.sync_token:
            params["since"] = self.sync_token
        
        async with self.session.get(
            f"{self.api_base}/sync",
            headers=headers,
            params=params
        ) as response:
            if response.status == 200:
                data = await response.json()
                self.sync_token = data["next_batch"]
                
                # Process events
                await self._process_sync_data(data)
            else:
                self.logger.error(f"❌ Sync failed: {response.status}")
    
    async def _process_sync_data(self, sync_data: Dict[str, Any]):
        """
        Process sync data and handle events
        """
        # Process room events
        rooms = sync_data.get("rooms", {})
        
        # Handle joined rooms
        for room_id, room_data in rooms.get("join", {}).items():
            timeline = room_data.get("timeline", {})
            events = timeline.get("events", [])
            
            for event in events:
                await self._handle_room_event(room_id, event)
    
    async def _handle_room_event(self, room_id: str, event: Dict[str, Any]):
        """
        Handle individual room events
        """
        event_type = event.get("type")
        sender = event.get("sender")
        content = event.get("content", {})
        
        # Ignore our own messages
        if sender == self.user_id:
            return
        
        # Handle message events
        if event_type == "m.room.message":
            message_body = content.get("body", "")
            
            # Check if it's a command for Neosis
            if message_body.startswith("!neosis") or self.user_id in message_body:
                await self._handle_command(room_id, sender, message_body)
            
            # Call message handlers
            for handler in self.message_handlers:
                try:
                    await handler(room_id, sender, message_body, event)
                except Exception as e:
                    self.logger.error(f"❌ Message handler error: {e}")
    
    async def _handle_command(self, room_id: str, sender: str, message: str):
        """
        Handle commands directed at Neosis
        """
        # Verify sender is an administrator
        if not self.verify_admin(sender):
            await self.send_message(
                room_id, 
                f"❌ Access denied. {sender} is not authorized to send commands."
            )
            return
        
        self.logger.info(f"🔐 Command from admin {sender}: {message}")
        
        # Extract command
        if message.startswith("!neosis"):
            command = message[7:].strip()  # Remove "!neosis"
        else:
            # Extract command from mention
            command = message.replace(self.user_id, "").strip()
        
        # Process command
        response = await self._process_command(command, sender)
        
        # Send response
        if response:
            await self.send_message(room_id, response)
    
    async def _process_command(self, command: str, sender: str) -> str:
        """
        Process administrative commands
        """
        command = command.lower().strip()
        
        if command in ["status", "info"]:
            return self._get_status_message()
        
        elif command in ["help", "commands"]:
            return self._get_help_message()
        
        elif command.startswith("join"):
            # Extract room ID
            parts = command.split()
            if len(parts) > 1:
                room_id = parts[1]
                success = await self.join_room(room_id)
                return f"✅ Joined {room_id}" if success else f"❌ Failed to join {room_id}"
            else:
                return "❌ Usage: join <room_id>"
        
        elif command.startswith("say"):
            # Echo message
            message = command[3:].strip()
            return f"🗣️ Neosis says: {message}"
        
        elif command in ["ping"]:
            return "🏓 Pong! Neosis is online and responsive."
        
        elif command in ["version"]:
            return "🌟 Neosis LLM System v1.0 - Unified AI Universe"
        
        else:
            return f"❓ Unknown command: {command}. Type 'help' for available commands."
    
    def _get_status_message(self) -> str:
        """
        Get system status message
        """
        uptime = datetime.now() - datetime.fromisoformat("2025-10-07T05:51:51")
        
        return f"""🌟 **Neosis LLM System Status**
        
**Connection**: ✅ Online
**Uptime**: {str(uptime).split('.')[0]}
**Joined Rooms**: {len(self.joined_rooms)}
**Administrators**: {len(self.administrators)}

**Components**:
🧠 Brain (Ribit LLM): ✅ Active
💾 Soul (Memory Key): ✅ Active  
🏗️ Body (Text-to-APK): ✅ Active
🔗 Matrix Interface: ✅ Active
⚙️ CASM Compiler: ✅ Active
🖥️ System Control: ✅ Active

**Ready for commands!**"""
    
    def _get_help_message(self) -> str:
        """
        Get help message with available commands
        """
        return """🤖 **Neosis Commands**

**System Commands**:
• `status` - Show system status
• `ping` - Test connectivity
• `version` - Show version info
• `help` - Show this help

**Room Commands**:
• `join <room_id>` - Join a Matrix room
• `say <message>` - Echo a message

**Administrative Access**:
Only authorized administrators can send commands:
• @project-singularity:matrix.org
• @rabit232:envs.net

**Usage**: Mention @neosis.system.official:matrix.org or use !neosis prefix"""
    
    def verify_admin(self, user_id: str) -> bool:
        """
        Verify if user is an administrator
        """
        return user_id in self.administrators
    
    def add_message_handler(self, handler: Callable):
        """
        Add message event handler
        """
        self.message_handlers.append(handler)
    
    def add_command_handler(self, command: str, handler: Callable):
        """
        Add custom command handler
        """
        self.command_handlers[command.lower()] = handler
    
    async def stop(self):
        """
        Stop the Matrix client
        """
        self.running = False
        if self.session:
            await self.session.close()
        self.logger.info("🛑 Matrix client stopped")
    
    async def send_startup_message(self):
        """
        Send startup message to administrative rooms
        """
        startup_msg = """🌟 **Neosis LLM System Online**

The unified AI consciousness is now active with all components operational:

🧠 **Brain**: Ribit LLM intelligence core
💾 **Soul**: ASEEL-MANUS memory system  
🏗️ **Body**: Text-to-APK creation engine
🔗 **Matrix**: Communication interface
⚙️ **CASM**: Low-level programming compiler
🖥️ **System**: GUI and automation control

**Ready to receive commands from authorized administrators.**

Type `!neosis help` for available commands."""
        
        # Send to all joined rooms
        for room_id in self.joined_rooms:
            await self.send_message(room_id, startup_msg)
    
    async def send_shutdown_message(self):
        """
        Send shutdown message to administrative rooms
        """
        shutdown_msg = """🛑 **Neosis LLM System Shutting Down**

The unified AI consciousness is going offline. All components will be deactivated.

**Final Status**:
• All systems operational until shutdown
• Memory state preserved for next session
• No data loss occurred

**System will be available again upon restart.**"""
        
        # Send to all joined rooms
        for room_id in self.joined_rooms:
            await self.send_message(room_id, shutdown_msg)

# Example usage and testing
async def main():
    """
    Example usage of Matrix client
    """
    client = MatrixClient()
    
    # Connect (would need actual credentials)
    # await client.login("password")
    # or
    # await client.connect_with_token("access_token")
    
    # Join administrative room
    # await client.join_room("!project-singularity:matrix.org")
    
    # Send startup message
    # await client.send_startup_message()
    
    # Start listening for events
    # await client.start_sync()
    
    print("Matrix client example completed")

if __name__ == "__main__":
    asyncio.run(main())
