"""
Simple MemoryKeySystem wrapper for Neosis compatibility
"""

import logging
from typing import Dict, Any, List
from .memory_key import MemoryKey, MemoryKeyManager, ProjectInfo

class MemoryKeySystem:
    """
    Simple wrapper around the ASEEL-MANUS Memory Key system for Neosis compatibility
    """
    
    def __init__(self, storage_path: str = "./memory_keys"):
        self.logger = logging.getLogger("MemoryKeySystem")
        self.storage_path = storage_path
        self.initialized = True
        self.logger.info("✅ Memory Key System initialized")
    
    def create_key(self, name: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """Create a new memory key"""
        try:
            # Extract basic information from data
            relationship = data.get("relationship", "user")
            interaction_style = data.get("interaction_style", "collaborative")
            
            # Create projects list
            projects = []
            if "projects" in data:
                for proj_data in data["projects"]:
                    if isinstance(proj_data, dict):
                        project = ProjectInfo(
                            name=proj_data.get("name", "Unknown"),
                            type=proj_data.get("type", "development"),
                            status=proj_data.get("status", "active"),
                            description=proj_data.get("description", ""),
                            features=proj_data.get("features", []),
                            repository_url=proj_data.get("repository_url")
                        )
                        projects.append(project)
            
            # Create memory key
            memory_key = MemoryKey.create_new(
                name=name,
                relationship=relationship,
                interaction_style=interaction_style,
                projects=projects,
                achievements=data.get("achievements", []),
                technical_focus=data.get("technical_focus", []),
                collaboration_context=data.get("collaboration_context", {})
            )
            
            # Save to file
            file_path = f"{self.storage_path}/{name}.key"
            MemoryKeyManager.save_to_file(memory_key, file_path)
            
            return {
                "success": True,
                "key": name,
                "checksum": memory_key.content.metadata.checksum
            }
            
        except Exception as e:
            self.logger.error(f"❌ Failed to create key {name}: {e}")
            return {"success": False, "error": str(e)}
    
    def get_key(self, name: str) -> Dict[str, Any]:
        """Retrieve a memory key"""
        try:
            file_path = f"{self.storage_path}/{name}.key"
            memory_key = MemoryKeyManager.load_from_file(file_path)
            
            return {
                "success": True,
                "key": name,
                "data": {
                    "name": memory_key.content.metadata.name,
                    "relationship": memory_key.content.metadata.relationship,
                    "interaction_style": memory_key.content.metadata.interaction_style,
                    "projects": [
                        {
                            "name": p.name,
                            "type": p.type,
                            "status": p.status,
                            "description": p.description,
                            "features": p.features,
                            "repository_url": p.repository_url
                        } for p in memory_key.content.projects
                    ],
                    "achievements": memory_key.content.achievements,
                    "technical_focus": memory_key.content.technical_focus,
                    "collaboration_context": memory_key.content.collaboration_context
                },
                "metadata": {
                    "generation_date": memory_key.content.metadata.generation_date,
                    "session_id": memory_key.content.metadata.session_id,
                    "checksum": memory_key.content.metadata.checksum
                }
            }
            
        except FileNotFoundError:
            return {"success": False, "error": f"Key '{name}' not found"}
        except Exception as e:
            self.logger.error(f"❌ Failed to retrieve key {name}: {e}")
            return {"success": False, "error": str(e)}
    
    def list_keys(self) -> List[str]:
        """List all available memory keys"""
        import os
        try:
            if not os.path.exists(self.storage_path):
                return []
            
            keys = []
            for filename in os.listdir(self.storage_path):
                if filename.endswith('.key'):
                    keys.append(filename[:-4])  # Remove .key extension
            
            return keys
            
        except Exception as e:
            self.logger.error(f"❌ Failed to list keys: {e}")
            return []
    
    def export_key(self, name: str) -> str:
        """Export a memory key in ASEEL-MANUS format"""
        try:
            file_path = f"{self.storage_path}/{name}.key"
            memory_key = MemoryKeyManager.load_from_file(file_path)
            return memory_key.to_string()
            
        except Exception as e:
            self.logger.error(f"❌ Failed to export key {name}: {e}")
            return ""
    
    def get_status(self) -> Dict[str, Any]:
        """Get system status"""
        return {
            "initialized": self.initialized,
            "total_keys": len(self.list_keys()),
            "storage_path": self.storage_path,
            "capabilities": ["create", "read", "export", "list"]
        }
