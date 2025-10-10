#!/usr/bin/env python3
"""
Enhanced Image Generator for Ribit 2.0
Integrated AI image generation capabilities with advanced features
Based on the provided image generator configuration
"""

import asyncio
import logging
import json
import os
import sys
import base64
import requests
import time
from datetime import datetime
from typing import Dict, List, Optional, Any, Union, Tuple
from pathlib import Path
import random
import hashlib

class ImageGenerator:
    """
    Advanced AI Image Generator for Ribit 2.0
    Supports multiple AI models and generation styles
    """
    
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the image generator with configuration"""
        self.config = config or self._get_default_config()
        self.logger = logging.getLogger('ImageGenerator')
        
        # Art styles from the original generator
        self.art_styles = {
            "photorealistic": {
                "name": "📸 Photorealistic",
                "prompt": "photorealistic, high quality, detailed, 8k resolution, professional photography",
                "negative": "cartoon, anime, painting, drawing, sketch, low quality, blurry",
                "modifiers": ["realistic lighting", "sharp focus", "professional composition"]
            },
            "digital_art": {
                "name": "🎨 Digital Art",
                "prompt": "digital art, concept art, detailed, vibrant colors, professional artwork",
                "negative": "photograph, realistic, low quality, blurry, pixelated",
                "modifiers": ["digital painting", "concept art style", "vibrant colors"]
            },
            "anime": {
                "name": "🌸 Anime Style",
                "prompt": "anime style, manga, detailed, high quality, beautiful art",
                "negative": "realistic, photograph, western cartoon, low quality",
                "modifiers": ["anime art style", "manga illustration", "detailed character design"]
            },
            "cartoon": {
                "name": "🎭 Cartoon",
                "prompt": "cartoon style, colorful, fun, expressive, high quality illustration",
                "negative": "realistic, photograph, dark, gritty, low quality",
                "modifiers": ["cartoon illustration", "colorful style", "expressive characters"]
            },
            "fantasy": {
                "name": "🧙 Fantasy Art",
                "prompt": "fantasy art, magical, mystical, detailed, epic, high quality",
                "negative": "modern, realistic, mundane, low quality, simple",
                "modifiers": ["fantasy theme", "magical elements", "epic composition"]
            },
            "sci_fi": {
                "name": "🚀 Sci-Fi",
                "prompt": "sci-fi, futuristic, technology, detailed, high quality, cyberpunk",
                "negative": "medieval, fantasy, low tech, low quality, simple",
                "modifiers": ["futuristic technology", "sci-fi elements", "cyberpunk aesthetic"]
            },
            "minimalist": {
                "name": "⚪ Minimalist",
                "prompt": "minimalist, clean, simple, elegant, high quality, modern design",
                "negative": "cluttered, complex, busy, low quality, chaotic",
                "modifiers": ["clean design", "minimal elements", "elegant composition"]
            },
            "vintage": {
                "name": "📻 Vintage",
                "prompt": "vintage style, retro, classic, nostalgic, high quality, aged",
                "negative": "modern, futuristic, digital, low quality, contemporary",
                "modifiers": ["vintage aesthetic", "retro style", "classic design"]
            },
            "abstract": {
                "name": "🌀 Abstract",
                "prompt": "abstract art, creative, unique, artistic, high quality, expressive",
                "negative": "realistic, literal, simple, low quality, boring",
                "modifiers": ["abstract composition", "creative design", "artistic expression"]
            },
            "uefi_themed": {
                "name": "🔧 UEFI/Tech",
                "prompt": "technology, computer hardware, circuit boards, futuristic tech, detailed, high quality",
                "negative": "organic, natural, low tech, low quality, simple",
                "modifiers": ["technology theme", "hardware elements", "futuristic design"]
            }
        }
        
        # Image resolutions/shapes
        self.resolutions = {
            "square": "1024x1024",
            "portrait": "768x1024", 
            "landscape": "1024x768",
            "wide": "1152x768",
            "tall": "768x1152"
        }
        
        # Random description prompts
        self.random_descriptions = [
            "a majestic dragon soaring through cloudy skies",
            "a futuristic cityscape at sunset",
            "a magical forest with glowing mushrooms",
            "a steampunk airship floating above mountains",
            "a cyberpunk street scene with neon lights",
            "a peaceful zen garden with cherry blossoms",
            "a space station orbiting a distant planet",
            "a medieval castle on a hilltop",
            "a underwater city with bioluminescent creatures",
            "a robot working in a high-tech laboratory",
            "a phoenix rising from flames",
            "a crystal cave with rainbow reflections",
            "a floating island in the clouds",
            "a time traveler's workshop",
            "a alien marketplace on another world"
        ]
        
        # Random append modifiers
        self.random_appends = [
            "with dramatic lighting",
            "in golden hour lighting",
            "with vibrant colors",
            "with soft shadows",
            "with epic composition",
            "with fine details",
            "with atmospheric perspective",
            "with cinematic quality",
            "with professional lighting",
            "with artistic flair"
        ]
        
        # Generation history
        self.generation_history = []
        self.generation_count = 0
        
        self.logger.info("🎨 Image Generator initialized with advanced capabilities")
    
    def _get_default_config(self) -> Dict[str, Any]:
        """Get default image generator configuration"""
        return {
            "default_model": "stable-diffusion",
            "default_style": "digital_art",
            "default_resolution": "square",
            "default_num_images": 1,
            "max_images_per_batch": 4,
            "quality": "high",
            "safety_filter": True,
            "save_history": True,
            "auto_enhance_prompts": True,
            "use_negative_prompts": True,
            "generation_timeout": 60,
            "output_directory": "/tmp/generated_images"
        }
    
    async def generate_image(
        self,
        description: str,
        style: str = "digital_art",
        resolution: str = "square",
        num_images: int = 1,
        negative_prompt: Optional[str] = None,
        enhance_prompt: bool = True,
        save_locally: bool = True
    ) -> Dict[str, Any]:
        """
        Generate images based on description and parameters
        
        Args:
            description: Text description of the image to generate
            style: Art style from available styles
            resolution: Image resolution/shape
            num_images: Number of images to generate (1-4)
            negative_prompt: Optional negative prompt
            enhance_prompt: Whether to enhance the prompt automatically
            save_locally: Whether to save images locally
            
        Returns:
            Dictionary with generation results
        """
        self.logger.info(f"🎨 Generating {num_images} image(s): {description[:50]}...")
        
        # Validate inputs
        if not description.strip():
            raise ValueError("Description cannot be empty")
        
        if style not in self.art_styles:
            style = self.config["default_style"]
            self.logger.warning(f"Invalid style, using default: {style}")
        
        if resolution not in self.resolutions:
            resolution = self.config["default_resolution"]
            self.logger.warning(f"Invalid resolution, using default: {resolution}")
        
        num_images = max(1, min(num_images, self.config["max_images_per_batch"]))
        
        # Build the enhanced prompt
        enhanced_prompt = await self._build_enhanced_prompt(
            description, style, enhance_prompt
        )
        
        # Build negative prompt
        final_negative_prompt = await self._build_negative_prompt(
            negative_prompt, style
        )
        
        # Generate images
        generation_start = time.time()
        
        try:
            # Create generation request
            generation_request = {
                "prompt": enhanced_prompt,
                "negative_prompt": final_negative_prompt,
                "resolution": self.resolutions[resolution],
                "num_images": num_images,
                "style": style,
                "quality": self.config["quality"],
                "safety_filter": self.config["safety_filter"]
            }
            
            # Generate images (placeholder for actual AI model integration)
            images = await self._generate_with_ai_model(generation_request)
            
            # Save images if requested
            saved_paths = []
            if save_locally:
                saved_paths = await self._save_images(images, description, style)
            
            # Record generation
            generation_time = time.time() - generation_start
            generation_record = {
                "id": self._generate_id(),
                "timestamp": datetime.now().isoformat(),
                "description": description,
                "enhanced_prompt": enhanced_prompt,
                "negative_prompt": final_negative_prompt,
                "style": style,
                "resolution": resolution,
                "num_images": num_images,
                "generation_time": generation_time,
                "saved_paths": saved_paths,
                "success": True
            }
            
            self.generation_history.append(generation_record)
            self.generation_count += num_images
            
            self.logger.info(f"✅ Generated {num_images} images in {generation_time:.2f}s")
            
            return {
                "success": True,
                "images": images,
                "saved_paths": saved_paths,
                "generation_record": generation_record,
                "enhanced_prompt": enhanced_prompt,
                "style_info": self.art_styles[style]
            }
            
        except Exception as e:
            self.logger.error(f"❌ Image generation failed: {e}")
            
            # Record failed generation
            generation_record = {
                "id": self._generate_id(),
                "timestamp": datetime.now().isoformat(),
                "description": description,
                "style": style,
                "resolution": resolution,
                "num_images": num_images,
                "error": str(e),
                "success": False
            }
            
            self.generation_history.append(generation_record)
            
            return {
                "success": False,
                "error": str(e),
                "generation_record": generation_record
            }
    
    async def _build_enhanced_prompt(
        self, 
        description: str, 
        style: str, 
        enhance: bool = True
    ) -> str:
        """Build enhanced prompt with style and quality modifiers"""
        
        # Start with base description
        prompt_parts = [description.strip()]
        
        # Add style-specific prompt
        style_info = self.art_styles[style]
        prompt_parts.append(style_info["prompt"])
        
        # Add style modifiers if enhancing
        if enhance and "modifiers" in style_info:
            prompt_parts.extend(style_info["modifiers"])
        
        # Add random enhancement if enabled
        if enhance and self.config["auto_enhance_prompts"]:
            if random.random() < 0.3:  # 30% chance
                prompt_parts.append(random.choice(self.random_appends))
        
        # Join with commas
        enhanced_prompt = ", ".join(prompt_parts)
        
        self.logger.debug(f"Enhanced prompt: {enhanced_prompt}")
        return enhanced_prompt
    
    async def _build_negative_prompt(
        self, 
        user_negative: Optional[str], 
        style: str
    ) -> str:
        """Build comprehensive negative prompt"""
        
        negative_parts = []
        
        # Add user negative prompt
        if user_negative and user_negative.strip():
            negative_parts.append(user_negative.strip())
        
        # Add style-specific negative prompt
        if self.config["use_negative_prompts"]:
            style_info = self.art_styles[style]
            if "negative" in style_info:
                negative_parts.append(style_info["negative"])
        
        # Add general quality negative prompts
        general_negative = [
            "low quality", "blurry", "pixelated", "distorted",
            "ugly", "deformed", "bad anatomy", "worst quality"
        ]
        negative_parts.extend(general_negative)
        
        return ", ".join(negative_parts)
    
    async def _generate_with_ai_model(
        self, 
        request: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """
        Generate images using AI model
        This is a placeholder for actual AI model integration
        """
        
        # Simulate generation time
        await asyncio.sleep(2.0)
        
        # Create placeholder image data
        images = []
        for i in range(request["num_images"]):
            # In a real implementation, this would call an actual AI model
            # For now, we create placeholder data
            image_data = {
                "id": f"img_{self._generate_id()}_{i}",
                "format": "PNG",
                "resolution": request["resolution"],
                "prompt": request["prompt"],
                "style": request["style"],
                "data": self._create_placeholder_image_data(),
                "metadata": {
                    "model": self.config["default_model"],
                    "steps": 50,
                    "guidance_scale": 7.5,
                    "seed": random.randint(1, 1000000)
                }
            }
            images.append(image_data)
        
        return images
    
    def _create_placeholder_image_data(self) -> str:
        """Create placeholder image data (base64 encoded)"""
        # This would be replaced with actual image data from AI model
        # For now, return a small placeholder
        placeholder = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=="
        return placeholder
    
    async def _save_images(
        self, 
        images: List[Dict[str, Any]], 
        description: str, 
        style: str
    ) -> List[str]:
        """Save generated images to local storage"""
        
        # Create output directory
        output_dir = Path(self.config["output_directory"])
        output_dir.mkdir(parents=True, exist_ok=True)
        
        saved_paths = []
        
        for i, image in enumerate(images):
            # Create filename
            safe_description = "".join(c for c in description[:30] if c.isalnum() or c in (' ', '-', '_')).rstrip()
            safe_description = safe_description.replace(' ', '_')
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{timestamp}_{style}_{safe_description}_{i+1}.png"
            filepath = output_dir / filename
            
            try:
                # Decode and save image data
                image_data = base64.b64decode(image["data"])
                with open(filepath, "wb") as f:
                    f.write(image_data)
                
                saved_paths.append(str(filepath))
                self.logger.debug(f"Saved image: {filepath}")
                
            except Exception as e:
                self.logger.error(f"Failed to save image {i+1}: {e}")
        
        return saved_paths
    
    def _generate_id(self) -> str:
        """Generate unique ID for images and records"""
        timestamp = str(time.time())
        random_str = str(random.randint(1000, 9999))
        return hashlib.md5(f"{timestamp}_{random_str}".encode()).hexdigest()[:8]
    
    def get_random_description(self) -> str:
        """Get a random description for inspiration"""
        return random.choice(self.random_descriptions)
    
    def get_available_styles(self) -> Dict[str, Dict[str, str]]:
        """Get all available art styles"""
        return {
            style_id: {
                "name": style_info["name"],
                "description": style_info["prompt"]
            }
            for style_id, style_info in self.art_styles.items()
        }
    
    def get_available_resolutions(self) -> Dict[str, str]:
        """Get all available resolutions"""
        return self.resolutions.copy()
    
    def get_generation_history(self, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """Get generation history"""
        if limit:
            return self.generation_history[-limit:]
        return self.generation_history.copy()
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get generation statistics"""
        successful_generations = [g for g in self.generation_history if g.get("success", False)]
        
        if not successful_generations:
            return {
                "total_generations": 0,
                "total_images": 0,
                "success_rate": 0.0,
                "average_generation_time": 0.0,
                "most_used_style": None
            }
        
        # Calculate statistics
        total_generations = len(self.generation_history)
        total_images = self.generation_count
        success_rate = len(successful_generations) / total_generations if total_generations > 0 else 0
        
        avg_time = sum(g.get("generation_time", 0) for g in successful_generations) / len(successful_generations)
        
        # Most used style
        style_counts = {}
        for g in successful_generations:
            style = g.get("style", "unknown")
            style_counts[style] = style_counts.get(style, 0) + 1
        
        most_used_style = max(style_counts.items(), key=lambda x: x[1])[0] if style_counts else None
        
        return {
            "total_generations": total_generations,
            "total_images": total_images,
            "success_rate": success_rate,
            "average_generation_time": avg_time,
            "most_used_style": most_used_style,
            "style_usage": style_counts
        }
    
    async def enhance_description_with_ai(self, description: str) -> str:
        """
        Use AI to enhance the description for better image generation
        This would integrate with Ribit 2.0's AI capabilities
        """
        
        # This is a placeholder for AI enhancement
        # In the full implementation, this would use Ribit 2.0's thinking capabilities
        
        enhancement_prompts = [
            "more detailed and vivid",
            "with better composition",
            "with professional quality",
            "with artistic flair",
            "with enhanced lighting"
        ]
        
        if len(description.split()) < 5:
            enhancement = random.choice(enhancement_prompts)
            return f"{description}, {enhancement}"
        
        return description
    
    def create_batch_request(
        self,
        descriptions: List[str],
        style: str = "digital_art",
        resolution: str = "square"
    ) -> Dict[str, Any]:
        """Create a batch generation request"""
        
        return {
            "type": "batch",
            "descriptions": descriptions,
            "style": style,
            "resolution": resolution,
            "total_images": len(descriptions),
            "created_at": datetime.now().isoformat()
        }
    
    async def generate_batch(
        self,
        batch_request: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate multiple images in batch"""
        
        results = []
        total_time = 0
        
        for i, description in enumerate(batch_request["descriptions"]):
            self.logger.info(f"Generating batch image {i+1}/{len(batch_request['descriptions'])}")
            
            result = await self.generate_image(
                description=description,
                style=batch_request["style"],
                resolution=batch_request["resolution"],
                num_images=1
            )
            
            results.append(result)
            if result["success"]:
                total_time += result["generation_record"]["generation_time"]
        
        successful_results = [r for r in results if r["success"]]
        
        return {
            "batch_id": self._generate_id(),
            "total_requested": len(batch_request["descriptions"]),
            "successful": len(successful_results),
            "failed": len(results) - len(successful_results),
            "total_time": total_time,
            "results": results,
            "success_rate": len(successful_results) / len(results) if results else 0
        }

# Integration function for Ribit 2.0
def integrate_image_generator_with_ribit(ribit_instance):
    """
    Integrate the image generator with a Ribit 2.0 instance
    """
    
    # Add image generation capability
    ribit_instance.image_generator = ImageGenerator()
    
    # Add image generation to capabilities
    ribit_instance.capabilities["image_generation"] = True
    ribit_instance.capabilities["ai_art_creation"] = True
    ribit_instance.capabilities["visual_content_creation"] = True
    
    # Add image generation knowledge domain
    ribit_instance.knowledge_domains["image_generation"] = 0.92
    ribit_instance.knowledge_domains["digital_art"] = 0.88
    ribit_instance.knowledge_domains["visual_design"] = 0.85
    
    # Add image generation response patterns
    ribit_instance.response_patterns["image_generation"] = [
        "I'd love to help you create that image! 🎨",
        "Let me generate that visual for you! ✨",
        "Creating beautiful AI art is one of my favorite capabilities! 🖼️"
    ]
    
    return ribit_instance

# Test function
async def test_image_generator():
    """Test the image generator functionality"""
    print("🧪 Testing Image Generator...")
    
    generator = ImageGenerator()
    
    # Test basic generation
    result = await generator.generate_image(
        description="a futuristic robot in a cyberpunk city",
        style="sci_fi",
        resolution="landscape",
        num_images=2
    )
    
    print(f"Generation result: {result['success']}")
    if result["success"]:
        print(f"Generated {len(result['images'])} images")
        print(f"Enhanced prompt: {result['enhanced_prompt'][:100]}...")
    
    # Test statistics
    stats = generator.get_statistics()
    print(f"Statistics: {stats}")
    
    # Test available styles
    styles = generator.get_available_styles()
    print(f"Available styles: {len(styles)}")
    
    print("✅ Image Generator test completed!")

if __name__ == "__main__":
    asyncio.run(test_image_generator())
