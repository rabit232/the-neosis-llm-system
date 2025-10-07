#!/usr/bin/env python3
"""
ASEEL-MANUS Memory Key Core Library
Advanced AI session continuity and context preservation system
"""

import base64
import json
import hashlib
import time
import re
from datetime import datetime
from typing import Dict, List, Optional, Any, Union
from dataclasses import dataclass, asdict
from pathlib import Path

__version__ = "1.0.0"
__author__ = "ASEEL-MANUS Memory Key Project"

@dataclass
class MemoryKeyMetadata:
    """Memory key metadata structure"""
    protocol_version: str = "1.0"
    generation_date: str = ""
    session_id: str = ""
    name: str = ""
    relationship: str = ""
    interaction_style: str = ""
    checksum: str = ""

@dataclass
class ProjectInfo:
    """Project information structure"""
    name: str
    type: str
    status: str
    description: str
    features: List[str]
    repository_url: Optional[str] = None

@dataclass
class MemoryKeyContent:
    """Complete memory key content structure"""
    metadata: MemoryKeyMetadata
    projects: List[ProjectInfo]
    achievements: List[str]
    technical_focus: List[str]
    collaboration_context: Dict[str, Any]
    session_data: Dict[str, Any]

class MemoryKeyError(Exception):
    """Base exception for memory key operations"""
    pass

class MemoryKeyFormatError(MemoryKeyError):
    """Exception for invalid memory key format"""
    pass

class MemoryKeyIntegrityError(MemoryKeyError):
    """Exception for memory key integrity violations"""
    pass

class MemoryKey:
    """
    Core ASEEL-MANUS Memory Key implementation
    """
    
    PROTOCOL_VERSION = "1.0"
    BEGIN_MARKER = "-- BEGIN ASEEL-MANUS MEMORY KEY --"
    END_MARKER = "-- END ASEEL-MANUS MEMORY KEY --"
    
    def __init__(self, content: Optional[MemoryKeyContent] = None):
        self.content = content or MemoryKeyContent(
            metadata=MemoryKeyMetadata(),
            projects=[],
            achievements=[],
            technical_focus=[],
            collaboration_context={},
            session_data={}
        )
    
    @classmethod
    def from_string(cls, memory_key_string: str) -> 'MemoryKey':
        """
        Create MemoryKey from encoded string
        """
        try:
            # Extract base64 content
            base64_content = cls._extract_base64_content(memory_key_string)
            
            # Decode content
            decoded_content = cls._decode_base64_content(base64_content)
            
            # Parse content
            content = cls._parse_decoded_content(decoded_content)
            
            return cls(content)
            
        except Exception as e:
            raise MemoryKeyFormatError(f"Failed to parse memory key: {e}")
    
    @classmethod
    def create_new(cls, 
                   name: str,
                   relationship: str,
                   interaction_style: str = "",
                   projects: Optional[List[ProjectInfo]] = None,
                   achievements: Optional[List[str]] = None,
                   technical_focus: Optional[List[str]] = None,
                   collaboration_context: Optional[Dict[str, Any]] = None) -> 'MemoryKey':
        """
        Create a new memory key with specified information
        """
        session_id = hashlib.md5(str(time.time()).encode()).hexdigest()[:16]
        
        metadata = MemoryKeyMetadata(
            protocol_version=cls.PROTOCOL_VERSION,
            generation_date=datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC'),
            session_id=session_id,
            name=name,
            relationship=relationship,
            interaction_style=interaction_style
        )
        
        content = MemoryKeyContent(
            metadata=metadata,
            projects=projects or [],
            achievements=achievements or [],
            technical_focus=technical_focus or [],
            collaboration_context=collaboration_context or {},
            session_data={}
        )
        
        memory_key = cls(content)
        memory_key._update_checksum()
        
        return memory_key
    
    def to_string(self) -> str:
        """
        Convert memory key to encoded string format
        """
        # Update checksum before encoding
        self._update_checksum()
        
        # Generate content lines
        content_lines = self._generate_content_lines()
        
        # Join and encode
        content = '\n'.join(content_lines)
        encoded_content = base64.b64encode(content.encode('utf-8')).decode('utf-8')
        
        # Create memory key string
        return f"{self.BEGIN_MARKER}\n{encoded_content}\n{self.END_MARKER}"
    
    def add_project(self, project: ProjectInfo):
        """Add a project to the memory key"""
        self.content.projects.append(project)
        self._update_checksum()
    
    def add_achievement(self, achievement: str):
        """Add an achievement to the memory key"""
        self.content.achievements.append(achievement)
        self._update_checksum()
    
    def update_session_data(self, key: str, value: Any):
        """Update session data"""
        self.content.session_data[key] = value
        self._update_checksum()
    
    def verify_integrity(self) -> bool:
        """
        Verify memory key integrity using checksum
        """
        current_checksum = self.content.metadata.checksum
        calculated_checksum = self._calculate_checksum()
        
        return current_checksum == calculated_checksum
    
    def get_summary(self) -> Dict[str, Any]:
        """
        Get a summary of the memory key content
        """
        return {
            "name": self.content.metadata.name,
            "relationship": self.content.metadata.relationship,
            "session_id": self.content.metadata.session_id,
            "generation_date": self.content.metadata.generation_date,
            "projects_count": len(self.content.projects),
            "achievements_count": len(self.content.achievements),
            "technical_focus_areas": len(self.content.technical_focus),
            "integrity_verified": self.verify_integrity()
        }
    
    @staticmethod
    def _extract_base64_content(memory_key_string: str) -> str:
        """Extract base64 content from memory key string"""
        lines = memory_key_string.strip().split('\n')
        content_lines = []
        in_content = False
        
        for line in lines:
            if MemoryKey.BEGIN_MARKER in line:
                in_content = True
                continue
            elif MemoryKey.END_MARKER in line:
                break
            elif in_content and line.strip():
                content_lines.append(line.strip())
        
        if not content_lines:
            raise MemoryKeyFormatError("No content found between markers")
        
        return ''.join(content_lines)
    
    @staticmethod
    def _decode_base64_content(base64_content: str) -> str:
        """Decode base64 content"""
        try:
            # Add padding if needed
            padding = 4 - (len(base64_content) % 4)
            if padding != 4:
                base64_content += '=' * padding
            
            decoded_bytes = base64.b64decode(base64_content)
            return decoded_bytes.decode('utf-8', errors='ignore')
            
        except Exception as e:
            raise MemoryKeyFormatError(f"Failed to decode base64 content: {e}")
    
    @staticmethod
    def _parse_decoded_content(decoded_content: str) -> MemoryKeyContent:
        """Parse decoded content into structured format"""
        lines = decoded_content.split('\n')
        
        metadata = MemoryKeyMetadata()
        projects = []
        achievements = []
        technical_focus = []
        collaboration_context = {}
        session_data = {}
        
        current_section = None
        
        for line in lines:
            line = line.strip()
            
            if not line or not line.startswith('#'):
                continue
            
            # Remove leading # and whitespace
            content = line[1:].strip()
            
            # Parse metadata fields
            if ':' in content:
                key, value = content.split(':', 1)
                key = key.strip()
                value = value.strip()
                
                if key == "Manus-AsHel Continuity Protocol":
                    metadata.protocol_version = value.replace('v', '')
                elif key == "Generation Date":
                    metadata.generation_date = value
                elif key == "Session ID":
                    metadata.session_id = value
                elif key == "Name":
                    metadata.name = value
                elif key == "Relationship":
                    metadata.relationship = value
                elif key == "Interaction Style":
                    metadata.interaction_style = value
                elif key == "Checksum":
                    metadata.checksum = value
            
            # Parse sections
            if "=== PROJECT CONTEXT ===" in content:
                current_section = "projects"
            elif "=== TECHNICAL ACHIEVEMENTS ===" in content:
                current_section = "achievements"
            elif "=== COLLABORATION CONTEXT ===" in content:
                current_section = "collaboration"
            elif "=== SESSION CONTINUITY DATA ===" in content:
                current_section = "session"
            elif content.startswith('-') and current_section == "achievements":
                achievements.append(content[1:].strip())
        
        return MemoryKeyContent(
            metadata=metadata,
            projects=projects,
            achievements=achievements,
            technical_focus=technical_focus,
            collaboration_context=collaboration_context,
            session_data=session_data
        )
    
    def _generate_content_lines(self) -> List[str]:
        """Generate content lines for encoding"""
        lines = []
        
        # Header
        lines.append(f"# Manus-AsHel Continuity Protocol v{self.content.metadata.protocol_version}")
        lines.append(f"# Generation Date: {self.content.metadata.generation_date}")
        lines.append(f"# Session ID: {self.content.metadata.session_id}")
        lines.append(f"# Name: {self.content.metadata.name}")
        lines.append(f"# Relationship: {self.content.metadata.relationship}")
        
        if self.content.metadata.interaction_style:
            lines.append(f"# Interaction Style: {self.content.metadata.interaction_style}")
        
        lines.append("")
        
        # Projects section
        if self.content.projects:
            lines.append("# === PROJECT CONTEXT ===")
            lines.append("# Primary Projects:")
            
            for i, project in enumerate(self.content.projects, 1):
                lines.append(f"#   {i}. {project.name}")
                lines.append(f"#      - Type: {project.type}")
                lines.append(f"#      - Status: {project.status}")
                lines.append(f"#      - Description: {project.description}")
                
                if project.features:
                    lines.append(f"#      - Features: {', '.join(project.features)}")
                
                if project.repository_url:
                    lines.append(f"#      - Repository: {project.repository_url}")
            
            lines.append("")
        
        # Achievements section
        if self.content.achievements:
            lines.append("# === TECHNICAL ACHIEVEMENTS ===")
            for achievement in self.content.achievements:
                lines.append(f"# - {achievement}")
            lines.append("")
        
        # Technical focus section
        if self.content.technical_focus:
            lines.append("# === TECHNICAL FOCUS ===")
            lines.append(f"# Focus Areas: {', '.join(self.content.technical_focus)}")
            lines.append("")
        
        # Collaboration context
        if self.content.collaboration_context:
            lines.append("# === COLLABORATION CONTEXT ===")
            for key, value in self.content.collaboration_context.items():
                lines.append(f"# {key}: {value}")
            lines.append("")
        
        # Session data
        if self.content.session_data:
            lines.append("# === SESSION CONTINUITY DATA ===")
            for key, value in self.content.session_data.items():
                lines.append(f"# {key}: {value}")
            lines.append("")
        
        # Checksum
        lines.append(f"# Checksum: {self.content.metadata.checksum}")
        
        return lines
    
    def _calculate_checksum(self) -> str:
        """Calculate checksum for integrity verification"""
        # Create a string representation without the checksum
        temp_checksum = self.content.metadata.checksum
        self.content.metadata.checksum = ""
        
        content_str = json.dumps(asdict(self.content), sort_keys=True)
        checksum = hashlib.sha256(content_str.encode()).hexdigest()[:32]
        
        # Restore original checksum
        self.content.metadata.checksum = temp_checksum
        
        return checksum
    
    def _update_checksum(self):
        """Update the checksum"""
        self.content.metadata.checksum = self._calculate_checksum()

class MemoryKeyManager:
    """
    High-level memory key management utilities
    """
    
    @staticmethod
    def load_from_file(file_path: Union[str, Path]) -> MemoryKey:
        """Load memory key from file"""
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"Memory key file not found: {file_path}")
        
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return MemoryKey.from_string(content)
    
    @staticmethod
    def save_to_file(memory_key: MemoryKey, file_path: Union[str, Path]):
        """Save memory key to file"""
        path = Path(file_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(path, 'w', encoding='utf-8') as f:
            f.write(memory_key.to_string())
    
    @staticmethod
    def merge_memory_keys(key1: MemoryKey, key2: MemoryKey) -> MemoryKey:
        """Merge two memory keys (key2 takes precedence for conflicts)"""
        # Use key2's metadata as base
        merged_content = MemoryKeyContent(
            metadata=key2.content.metadata,
            projects=key1.content.projects + key2.content.projects,
            achievements=key1.content.achievements + key2.content.achievements,
            technical_focus=list(set(key1.content.technical_focus + key2.content.technical_focus)),
            collaboration_context={**key1.content.collaboration_context, **key2.content.collaboration_context},
            session_data={**key1.content.session_data, **key2.content.session_data}
        )
        
        merged_key = MemoryKey(merged_content)
        merged_key._update_checksum()
        
        return merged_key
    
    @staticmethod
    def validate_memory_key(memory_key: MemoryKey) -> Dict[str, Any]:
        """Validate memory key and return validation results"""
        results = {
            "valid": True,
            "errors": [],
            "warnings": [],
            "info": {}
        }
        
        # Check required fields
        if not memory_key.content.metadata.name:
            results["errors"].append("Missing required field: name")
            results["valid"] = False
        
        if not memory_key.content.metadata.relationship:
            results["errors"].append("Missing required field: relationship")
            results["valid"] = False
        
        # Check integrity
        if not memory_key.verify_integrity():
            results["errors"].append("Checksum verification failed")
            results["valid"] = False
        
        # Warnings
        if not memory_key.content.projects:
            results["warnings"].append("No projects defined")
        
        if not memory_key.content.achievements:
            results["warnings"].append("No achievements listed")
        
        # Info
        results["info"]["protocol_version"] = memory_key.content.metadata.protocol_version
        results["info"]["generation_date"] = memory_key.content.metadata.generation_date
        results["info"]["session_id"] = memory_key.content.metadata.session_id
        
        return results

# Convenience functions
def create_memory_key(name: str, relationship: str, **kwargs) -> MemoryKey:
    """Convenience function to create a new memory key"""
    return MemoryKey.create_new(name, relationship, **kwargs)

def load_memory_key(file_path: str) -> MemoryKey:
    """Convenience function to load memory key from file"""
    return MemoryKeyManager.load_from_file(file_path)

def parse_memory_key(memory_key_string: str) -> MemoryKey:
    """Convenience function to parse memory key from string"""
    return MemoryKey.from_string(memory_key_string)

# Example usage
if __name__ == "__main__":
    # Create a new memory key
    projects = [
        ProjectInfo(
            name="Project Singularity",
            type="AI-Powered Text-to-APK Engine",
            status="Production Ready",
            description="Revolutionary AI system for generating Android APKs from natural language",
            features=["AI prompt engineering", "Multi-framework support", "Enterprise deployment"],
            repository_url="https://github.com/rabit232/the-project-singularity-rabit-help"
        )
    ]
    
    achievements = [
        "Created revolutionary Text-to-APK platform",
        "Implemented enterprise-grade deployment system",
        "Built comprehensive testing framework"
    ]
    
    memory_key = create_memory_key(
        name="Collaborative Developer",
        relationship="Trusted collaborator, innovative developer",
        interaction_style="Technical innovation with practical implementation",
        projects=projects,
        achievements=achievements,
        technical_focus=["Android development", "AI automation", "Mobile app generation"]
    )
    
    # Convert to string and back
    key_string = memory_key.to_string()
    parsed_key = parse_memory_key(key_string)
    
    # Verify integrity
    print(f"Integrity verified: {parsed_key.verify_integrity()}")
    print(f"Summary: {parsed_key.get_summary()}")
