"""
Mock Neosis system for Matrix bot fallback
"""

class MockNeosis:
    """Mock Neosis system when full system is not available"""
    
    def __init__(self):
        self.capabilities = ["basic_chat", "help", "status"]
        self.initialized = True
    
    async def process_request(self, request: str, request_type: str = "auto"):
        """Process a request with mock responses"""
        request_lower = request.lower()
        
        if "hello" in request_lower or "hi" in request_lower:
            return {
                "success": True,
                "response": "🤖 Hello! I'm running in limited mode. Some features may not be available.",
                "subsystem": "mock"
            }
        elif "help" in request_lower:
            return {
                "success": True,
                "response": "🤖 I'm running in limited mode. Try installing missing dependencies for full functionality.",
                "subsystem": "mock"
            }
        elif "status" in request_lower:
            return {
                "success": True,
                "response": "🤖 Status: Limited mode - some subsystems unavailable",
                "subsystem": "mock"
            }
        else:
            return {
                "success": True,
                "response": f"🤖 I received your message: '{request}' but I'm running in limited mode. Please install missing dependencies for full AI capabilities.",
                "subsystem": "mock"
            }
    
    def get_capabilities(self):
        """Get available capabilities"""
        return self.capabilities
    
    def get_status(self):
        """Get system status"""
        return {
            "initialized": True,
            "mode": "mock",
            "message": "Running in limited mode"
        }
