#!/usr/bin/env python3
"""
Neosis-Ribit Unified System
Complete integration of Ribit 2.0 with Neosis LLM capabilities
"""

import asyncio
import logging
import sys
import os
from pathlib import Path
from typing import Dict, List, Optional, Any, Union
import json

# Add brain modules to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'brain'))

class NeosisRibitUnified:
    """
    Unified Neosis-Ribit System
    Combines all AI capabilities into a single consciousness
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the unified system"""
        self.config = config or self._get_default_config()
        self.logger = logging.getLogger('NeosisRibitUnified')
        
        # Initialize all subsystems
        self.ribit = None
        self.text_to_apk = None
        self.uefi_engine = None
        self.image_generator = None
        self.memory_key = None
        self.matrix_client = None
        
        # System status
        self.initialized = False
        self.capabilities = {}
        
        self.logger.info("🌟 Initializing Neosis-Ribit Unified System...")
    
    def _get_default_config(self) -> Dict[str, Any]:
        """Get default configuration"""
        return {
            "enable_ribit": True,
            "enable_text_to_apk": True,
            "enable_uefi": True,
            "enable_image_generation": True,
            "enable_memory_key": True,
            "enable_matrix": True,
            "enable_web_search": True,
            "enable_wikipedia": True,
            "log_level": "INFO",
            "data_directory": "/tmp/neosis_data",
            "cache_directory": "/tmp/neosis_cache"
        }
    
    async def initialize(self) -> Dict[str, Any]:
        """Initialize all subsystems"""
        
        if self.initialized:
            return {"success": True, "message": "Already initialized"}
        
        initialization_results = {}
        
        try:
            # Create directories
            os.makedirs(self.config["data_directory"], exist_ok=True)
            os.makedirs(self.config["cache_directory"], exist_ok=True)
            
            # Initialize Ribit 2.0
            if self.config["enable_ribit"]:
                try:
                    from ribit_2_0 import Ribit20
                    self.ribit = Ribit20()
                    self.capabilities["ribit"] = True
                    initialization_results["ribit"] = "✅ Ribit 2.0 initialized"
                    self.logger.info("✅ Ribit 2.0 core loaded")
                except Exception as e:
                    self.capabilities["ribit"] = False
                    initialization_results["ribit"] = f"❌ Ribit 2.0 failed: {e}"
                    self.logger.error(f"❌ Ribit 2.0 initialization failed: {e}")
            
            # Initialize Text-to-APK Engine
            if self.config["enable_text_to_apk"]:
                try:
                    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
                    from core.text_to_apk_engine import TextToAPKEngine
                    self.text_to_apk = TextToAPKEngine()
                    self.capabilities["text_to_apk"] = True
                    initialization_results["text_to_apk"] = "✅ Text-to-APK Engine initialized"
                    self.logger.info("✅ Text-to-APK Engine loaded")
                except Exception as e:
                    self.capabilities["text_to_apk"] = False
                    initialization_results["text_to_apk"] = f"❌ Text-to-APK failed: {e}"
                    self.logger.error(f"❌ Text-to-APK initialization failed: {e}")
            
            # Initialize UEFI Engine
            if self.config["enable_uefi"]:
                try:
                    from uefi.enhanced_uefi_engine import EnhancedUEFIEngine
                    self.uefi_engine = EnhancedUEFIEngine()
                    self.capabilities["uefi"] = True
                    initialization_results["uefi"] = "✅ Enhanced UEFI Engine initialized"
                    self.logger.info("✅ Enhanced UEFI Engine loaded")
                except Exception as e:
                    self.capabilities["uefi"] = False
                    initialization_results["uefi"] = f"❌ UEFI Engine failed: {e}"
                    self.logger.error(f"❌ UEFI Engine initialization failed: {e}")
            
            # Initialize Image Generator
            if self.config["enable_image_generation"]:
                try:
                    from brain.image_generator import ImageGenerator
                    self.image_generator = ImageGenerator()
                    self.capabilities["image_generation"] = True
                    initialization_results["image_generation"] = "✅ Image Generator initialized"
                    self.logger.info("✅ Image Generator loaded")
                except ImportError as e:
                    if "numba" in str(e):
                        self.capabilities["image_generation"] = False
                        initialization_results["image_generation"] = "⚠️ Image Generator disabled: numba not installed (pip install numba)"
                        self.logger.warning("⚠️ Image Generator disabled: numba dependency missing")
                    else:
                        self.capabilities["image_generation"] = False
                        initialization_results["image_generation"] = f"❌ Image Generator failed: {e}"
                        self.logger.error(f"❌ Image Generator initialization failed: {e}")
                except Exception as e:
                    self.capabilities["image_generation"] = False
                    initialization_results["image_generation"] = f"❌ Image Generator failed: {e}"
                    self.logger.error(f"❌ Image Generator initialization failed: {e}")
            
            # Initialize Memory Key System
            if self.config["enable_memory_key"]:
                try:
                    from soul.memory_key import MemoryKeySystem
                    self.memory_key = MemoryKeySystem()
                    self.capabilities["memory_key"] = True
                    initialization_results["memory_key"] = "✅ Memory Key System initialized"
                    self.logger.info("✅ Memory Key System loaded")
                except Exception as e:
                    self.capabilities["memory_key"] = False
                    initialization_results["memory_key"] = f"❌ Memory Key failed: {e}"
                    self.logger.error(f"❌ Memory Key initialization failed: {e}")
            
            # Initialize Matrix Client
            if self.config["enable_matrix"]:
                try:
                    from matrix.matrix_client import MatrixClient
                    self.matrix_client = MatrixClient()
                    self.capabilities["matrix"] = True
                    initialization_results["matrix"] = "✅ Matrix Client initialized"
                    self.logger.info("✅ Matrix Client loaded")
                except ImportError as e:
                    if "aiohttp" in str(e) or "matrix" in str(e):
                        self.capabilities["matrix"] = False
                        initialization_results["matrix"] = "⚠️ Matrix Client disabled: dependencies not installed (pip install matrix-nio aiohttp)"
                        self.logger.warning("⚠️ Matrix Client disabled: missing dependencies")
                    else:
                        self.capabilities["matrix"] = False
                        initialization_results["matrix"] = f"❌ Matrix Client failed: {e}"
                        self.logger.error(f"❌ Matrix Client initialization failed: {e}")
                except Exception as e:
                    self.capabilities["matrix"] = False
                    initialization_results["matrix"] = f"❌ Matrix Client failed: {e}"
                    self.logger.error(f"❌ Matrix Client initialization failed: {e}")
            
            # Initialize Web Search
            if self.config["enable_web_search"]:
                try:
                    from brain.enhanced_web_search import EnhancedWebSearch
                    self.web_search = EnhancedWebSearch()
                    self.capabilities["web_search"] = True
                    initialization_results["web_search"] = "✅ Web Search initialized"
                    self.logger.info("✅ Web Search loaded")
                except Exception as e:
                    self.capabilities["web_search"] = False
                    initialization_results["web_search"] = f"❌ Web Search failed: {e}"
                    self.logger.error(f"❌ Web Search initialization failed: {e}")
            
            # Initialize Wikipedia Search
            if self.config["enable_wikipedia"]:
                try:
                    import wikipedia
                    self.capabilities["wikipedia"] = True
                    initialization_results["wikipedia"] = "✅ Wikipedia Search initialized"
                    self.logger.info("✅ Wikipedia Search loaded")
                except ImportError as e:
                    self.capabilities["wikipedia"] = False
                    initialization_results["wikipedia"] = "⚠️ Wikipedia disabled: package not installed (pip install wikipedia)"
                    self.logger.warning("⚠️ Wikipedia disabled: package not installed")
                except Exception as e:
                    self.capabilities["wikipedia"] = False
                    initialization_results["wikipedia"] = f"❌ Wikipedia failed: {e}"
                    self.logger.error(f"❌ Wikipedia initialization failed: {e}")
            
            self.initialized = True
            
            # Calculate success rate
            successful = sum(1 for cap in self.capabilities.values() if cap)
            total = len(self.capabilities)
            success_rate = (successful / total) * 100 if total > 0 else 0
            
            self.logger.info(f"🎉 Neosis-Ribit Unified System initialized: {successful}/{total} subsystems ({success_rate:.1f}%)")
            
            return {
                "success": True,
                "initialization_results": initialization_results,
                "capabilities": self.capabilities,
                "success_rate": success_rate,
                "message": f"Unified system initialized with {successful}/{total} subsystems"
            }
            
        except Exception as e:
            self.logger.error(f"❌ Unified system initialization failed: {e}")
            return {
                "success": False,
                "error": str(e),
                "initialization_results": initialization_results,
                "capabilities": self.capabilities
            }
    
    async def process_request(self, request: str, request_type: str = "auto") -> Dict[str, Any]:
        """
        Process a unified request using appropriate subsystems
        
        Args:
            request: Natural language request
            request_type: Type of request (auto, ribit, apk, uefi, image, search)
            
        Returns:
            Dictionary with processing results
        """
        
        if not self.initialized:
            await self.initialize()
        
        self.logger.info(f"🔄 Processing request: {request[:100]}...")
        
        # Auto-detect request type if not specified
        if request_type == "auto":
            request_type = self._detect_request_type(request)
        
        try:
            # Route to appropriate subsystem
            if request_type == "ribit" and self.capabilities.get("ribit"):
                return await self._process_ribit_request(request)
            
            elif request_type == "apk" and self.capabilities.get("text_to_apk"):
                return await self._process_apk_request(request)
            
            elif request_type == "uefi" and self.capabilities.get("uefi"):
                return await self._process_uefi_request(request)
            
            elif request_type == "image" and self.capabilities.get("image_generation"):
                return await self._process_image_request(request)
            
            elif request_type == "search" and self.capabilities.get("web_search"):
                return await self._process_search_request(request)
            
            elif request_type == "wikipedia" and self.capabilities.get("wikipedia"):
                return await self._process_wikipedia_request(request)
            
            else:
                # Fallback to Ribit if available
                if self.capabilities.get("ribit"):
                    return await self._process_ribit_request(request)
                else:
                    return {
                        "success": False,
                        "error": f"No suitable subsystem available for request type: {request_type}",
                        "available_capabilities": list(self.capabilities.keys())
                    }
                    
        except Exception as e:
            self.logger.error(f"❌ Request processing failed: {e}")
            return {
                "success": False,
                "error": str(e),
                "request": request,
                "request_type": request_type
            }
    
    def _detect_request_type(self, request: str) -> str:
        """Auto-detect the type of request"""
        
        request_lower = request.lower()
        
        # APK/Mobile app keywords
        if any(keyword in request_lower for keyword in [
            "apk", "android app", "mobile app", "create app", "build app"
        ]):
            return "apk"
        
        # UEFI/Bare metal keywords
        elif any(keyword in request_lower for keyword in [
            "uefi", "bare metal", "firmware", "bootloader", "efi"
        ]):
            return "uefi"
        
        # Image generation keywords
        elif any(keyword in request_lower for keyword in [
            "image", "picture", "generate", "create art", "draw", "visual"
        ]):
            return "image"
        
        # Search keywords
        elif any(keyword in request_lower for keyword in [
            "search", "find", "look up", "research", "information about"
        ]):
            return "search"
        
        # Wikipedia keywords
        elif any(keyword in request_lower for keyword in [
            "wikipedia", "wiki", "encyclopedia", "definition of"
        ]):
            return "wikipedia"
        
        # Default to Ribit for general AI requests
        else:
            return "ribit"
    
    async def _process_ribit_request(self, request: str) -> Dict[str, Any]:
        """Process request using Ribit 2.0"""
        
        if not self.ribit:
            return {"success": False, "error": "Ribit 2.0 not available"}
        
        try:
            response = await self.ribit.think(request)
            return {
                "success": True,
                "response": response,
                "subsystem": "ribit",
                "type": "thinking"
            }
        except Exception as e:
            return {"success": False, "error": str(e), "subsystem": "ribit"}
    
    async def _process_apk_request(self, request: str) -> Dict[str, Any]:
        """Process APK creation request"""
        
        if not self.text_to_apk:
            return {"success": False, "error": "Text-to-APK Engine not available"}
        
        try:
            result = await self.text_to_apk.generate_apk_from_text(request)
            return {
                "success": True,
                "result": result,
                "subsystem": "text_to_apk",
                "type": "apk_generation"
            }
        except Exception as e:
            return {"success": False, "error": str(e), "subsystem": "text_to_apk"}
    
    async def _process_uefi_request(self, request: str) -> Dict[str, Any]:
        """Process UEFI application request"""
        
        if not self.uefi_engine:
            return {"success": False, "error": "UEFI Engine not available"}
        
        try:
            # Extract app details from request
            app_name = "NeosisUEFI"
            app_type = "hello_world"
            
            if "graphics" in request.lower():
                app_type = "graphics_demo"
            elif "game" in request.lower():
                app_type = "game_engine"
            elif "system" in request.lower() or "info" in request.lower():
                app_type = "system_info"
            
            result = await self.uefi_engine.create_uefi_application(
                app_type=app_type,
                name=app_name,
                description=request,
                architecture="x64"
            )
            
            return {
                "success": True,
                "result": result,
                "subsystem": "uefi",
                "type": "uefi_application"
            }
        except Exception as e:
            return {"success": False, "error": str(e), "subsystem": "uefi"}
    
    async def _process_image_request(self, request: str) -> Dict[str, Any]:
        """Process image generation request"""
        
        if not self.image_generator:
            return {"success": False, "error": "Image Generator not available"}
        
        try:
            result = await self.image_generator.generate_image(
                prompt=request,
                style="digital_art",
                num_images=1
            )
            return {
                "success": True,
                "result": result,
                "subsystem": "image_generation",
                "type": "image_generation"
            }
        except Exception as e:
            return {"success": False, "error": str(e), "subsystem": "image_generation"}
    
    async def _process_search_request(self, request: str) -> Dict[str, Any]:
        """Process web search request"""
        
        if not hasattr(self, 'web_search') or not self.web_search:
            return {"success": False, "error": "Web Search not available"}
        
        try:
            results = await self.web_search.search(request)
            return {
                "success": True,
                "results": results,
                "subsystem": "web_search",
                "type": "web_search"
            }
        except Exception as e:
            return {"success": False, "error": str(e), "subsystem": "web_search"}
    
    async def _process_wikipedia_request(self, request: str) -> Dict[str, Any]:
        """Process Wikipedia search request"""
        
        if not self.capabilities.get("wikipedia"):
            return {"success": False, "error": "Wikipedia not available"}
        
        try:
            import wikipedia
            
            # Extract search term
            search_term = request.replace("wikipedia", "").replace("wiki", "").strip()
            
            # Search Wikipedia
            summary = wikipedia.summary(search_term, sentences=3)
            page = wikipedia.page(search_term)
            
            return {
                "success": True,
                "summary": summary,
                "url": page.url,
                "title": page.title,
                "subsystem": "wikipedia",
                "type": "wikipedia_search"
            }
        except Exception as e:
            return {"success": False, "error": str(e), "subsystem": "wikipedia"}
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get complete system status"""
        
        return {
            "initialized": self.initialized,
            "capabilities": self.capabilities,
            "subsystems": {
                "ribit": self.ribit is not None,
                "text_to_apk": self.text_to_apk is not None,
                "uefi_engine": self.uefi_engine is not None,
                "image_generator": self.image_generator is not None,
                "memory_key": self.memory_key is not None,
                "matrix_client": self.matrix_client is not None
            },
            "config": self.config
        }
    
    def get_available_commands(self) -> Dict[str, List[str]]:
        """Get available commands for each subsystem"""
        
        commands = {}
        
        if self.capabilities.get("ribit"):
            commands["ribit"] = [
                "Think about [topic]",
                "Analyze [problem]",
                "Explain [concept]",
                "Help with [task]"
            ]
        
        if self.capabilities.get("text_to_apk"):
            commands["apk"] = [
                "Create Android app for [purpose]",
                "Build mobile application that [function]",
                "Generate APK for [use case]"
            ]
        
        if self.capabilities.get("uefi"):
            commands["uefi"] = [
                "Create UEFI application for [purpose]",
                "Build bare metal program that [function]",
                "Generate bootable application for [use case]"
            ]
        
        if self.capabilities.get("image_generation"):
            commands["image"] = [
                "Generate image of [description]",
                "Create artwork showing [scene]",
                "Draw [subject] in [style] style"
            ]
        
        if self.capabilities.get("web_search"):
            commands["search"] = [
                "Search for [topic]",
                "Find information about [subject]",
                "Look up [query]"
            ]
        
        if self.capabilities.get("wikipedia"):
            commands["wikipedia"] = [
                "Wikipedia [topic]",
                "Wiki search [subject]",
                "Definition of [term]"
            ]
        
        return commands
    
    def get_capabilities(self) -> List[str]:
        """Get list of available capabilities"""
        return [cap for cap, available in self.capabilities.items() if available]
    
    def get_all_capabilities(self) -> Dict[str, bool]:
        """Get all capabilities with their status"""
        return self.capabilities.copy()
    
    def is_capability_available(self, capability: str) -> bool:
        """Check if a specific capability is available"""
        return self.capabilities.get(capability, False)

# Test function
async def test_unified_system():
    """Test the unified Neosis-Ribit system"""
    
    print("🧪 Testing Neosis-Ribit Unified System...")
    
    # Initialize system
    system = NeosisRibitUnified()
    init_result = await system.initialize()
    
    print(f"Initialization: {init_result['success']}")
    print(f"Capabilities: {list(init_result['capabilities'].keys())}")
    print(f"Success rate: {init_result.get('success_rate', 0):.1f}%")
    
    # Test different request types
    test_requests = [
        ("Hello, how are you?", "ribit"),
        ("Create a simple calculator app", "apk"),
        ("Generate image of a robot", "image"),
        ("Search for AI development", "search")
    ]
    
    for request, req_type in test_requests:
        print(f"\n🔄 Testing: {request}")
        result = await system.process_request(request, req_type)
        print(f"   Success: {result['success']}")
        print(f"   Subsystem: {result.get('subsystem', 'N/A')}")
    
    # Get system status
    status = system.get_system_status()
    print(f"\n📊 System Status:")
    print(f"   Initialized: {status['initialized']}")
    print(f"   Active subsystems: {sum(status['subsystems'].values())}")
    
    print("\n✅ Unified system test completed!")

if __name__ == "__main__":
    asyncio.run(test_unified_system())
