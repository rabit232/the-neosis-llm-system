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
