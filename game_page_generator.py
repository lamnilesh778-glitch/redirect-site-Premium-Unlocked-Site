#!/usr/bin/env python3
"""
HTML Game Page Generator
Generates professional game download pages like the provided example
"""

import os
import json
from datetime import datetime
from typing import Dict, List, Optional

class GamePageGenerator:
    """Generates HTML game download pages"""
    
    DEFAULT_STYLES = {
        "primary_color": "#1a1a2e",
        "secondary_color": "#16213e",
        "accent1": "#ff6b6b",
        "accent2": "#4ecdc4",
        "accent3": "#ffd166",
        "accent4": "#06d6a0"
    }
    
    def __init__(self, output_dir: str = "generated_pages"):
        """Initialize the generator with output directory"""
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def generate_html(self, game_data: Dict) -> str:
        """Generate complete HTML page from game data"""
        
        # Process image URLs - ensure they're valid
        screenshots = game_data.get('screenshots', [])
        if len(screenshots) < 4:
            # Duplicate last image if we don't have enough
            while len(screenshots) < 4:
                screenshots.append(screenshots[-1] if screenshots else "")
        
        # Build features list HTML
        features_html = ""
        for feature in game_data.get('features', []):
            features_html += f'<li>{feature}</li>\n'
        
        # Build specs HTML
        specs_html = ""
        for spec in game_data.get('specifications', []):
            for key, value in spec.items():
                specs_html += f'''
                    <div class="spec-item">
                        <span class="spec-label">{key}:</span>
                        <span class="spec-value">{value}</span>
                    </div>
                '''
        
        # Build screenshots HTML
        screenshots_html = ""
        for i, screenshot in enumerate(screenshots[:4]):
            alt_text = f"{game_data['title']} Screenshot {i+1}"
            screenshots_html += f'<img src="{screenshot}" alt="{alt_text}" class="screenshot">\n'
        
        html_template = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{game_data['title']} - Download</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, {self.DEFAULT_STYLES['primary_color']} 0%, {self.DEFAULT_STYLES['secondary_color']} 100%);
            color: #e6e6e6;
            line-height: 1.6;
            min-height: 100vh;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }}
        
        header {{
            text-align: center;
            margin-bottom: 40px;
            padding: 30px;
            background: rgba(0, 0, 0, 0.3);
            border-radius: 15px;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}
        
        .game-title {{
            font-size: 3.5rem;
            background: linear-gradient(to right, {self.DEFAULT_STYLES['accent1']}, {self.DEFAULT_STYLES['accent2']});
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 10px;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.3);
        }}
        
        .game-subtitle {{
            font-size: 1.5rem;
            color: #a5b4cb;
            margin-bottom: 20px;
        }}
        
        .version-badge {{
            display: inline-block;
            background: linear-gradient(to right, #00b4db, #0083b0);
            color: white;
            padding: 8px 20px;
            border-radius: 30px;
            font-weight: bold;
            margin: 10px 0;
        }}
        
        .main-content {{
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 30px;
            margin-bottom: 40px;
        }}
        
        @media (max-width: 900px) {{
            .main-content {{
                grid-template-columns: 1fr;
            }}
        }}
        
        .game-info {{
            background: rgba(15, 23, 42, 0.8);
            border-radius: 15px;
            padding: 30px;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}
        
        .game-image {{
            width: 100%;
            border-radius: 10px;
            margin-bottom: 25px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
        }}
        
        .description {{
            margin-bottom: 30px;
        }}
        
        .description h2 {{
            color: {self.DEFAULT_STYLES['accent2']};
            margin-bottom: 15px;
            padding-bottom: 10px;
            border-bottom: 2px solid {self.DEFAULT_STYLES['accent2']}30;
        }}
        
        .description p {{
            color: #cbd5e1;
            font-size: 1.1rem;
            white-space: pre-line;
            margin-bottom: 15px;
        }}
        
        .features {{
            margin-bottom: 30px;
        }}
        
        .features h2 {{
            color: {self.DEFAULT_STYLES['accent1']};
            margin-bottom: 15px;
        }}
        
        .features ul {{
            list-style: none;
            padding-left: 0;
        }}
        
        .features li {{
            padding: 10px 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            color: #cbd5e1;
        }}
        
        .features li:before {{
            content: "✓";
            color: {self.DEFAULT_STYLES['accent2']};
            font-weight: bold;
            margin-right: 10px;
        }}
        
        .download-box {{
            background: rgba(15, 23, 42, 0.8);
            border-radius: 15px;
            padding: 30px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            text-align: center;
        }}
        
        .download-box h2 {{
            color: {self.DEFAULT_STYLES['accent3']};
            margin-bottom: 25px;
            font-size: 1.8rem;
        }}
        
        .download-btn {{
            display: block;
            background: linear-gradient(to right, {self.DEFAULT_STYLES['accent4']}, #118ab2);
            color: white;
            text-decoration: none;
            padding: 20px;
            border-radius: 10px;
            font-size: 1.5rem;
            font-weight: bold;
            margin-bottom: 25px;
            transition: transform 0.3s, box-shadow 0.3s;
            box-shadow: 0 5px 15px {self.DEFAULT_STYLES['accent4']}30;
        }}
        
        .download-btn:hover {{
            transform: translateY(-5px);
            box-shadow: 0 10px 25px {self.DEFAULT_STYLES['accent4']}50;
        }}
        
        .download-btn i {{
            margin-right: 10px;
        }}
        
        .file-size {{
            background: rgba(0, 0, 0, 0.3);
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 20px;
            color: #a5b4cb;
        }}
        
        .file-size span {{
            color: {self.DEFAULT_STYLES['accent3']};
            font-weight: bold;
        }}
        
        .specs {{
            margin-top: 30px;
            text-align: left;
        }}
        
        .specs h3 {{
            color: {self.DEFAULT_STYLES['accent1']};
            margin-bottom: 15px;
        }}
        
        .spec-item {{
            display: flex;
            justify-content: space-between;
            padding: 10px 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }}
        
        .spec-label {{
            color: #a5b4cb;
        }}
        
        .spec-value {{
            color: {self.DEFAULT_STYLES['accent2']};
            font-weight: bold;
        }}
        
        .screenshots {{
            margin-top: 40px;
        }}
        
        .screenshots h2 {{
            color: {self.DEFAULT_STYLES['accent3']};
            margin-bottom: 20px;
            text-align: center;
        }}
        
        .screenshot-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
            gap: 20px;
        }}
        
        .screenshot {{
            width: 100%;
            height: 180px;
            object-fit: cover;
            border-radius: 10px;
            transition: transform 0.3s;
            cursor: pointer;
        }}
        
        .screenshot:hover {{
            transform: scale(1.05);
        }}
        
        footer {{
            text-align: center;
            margin-top: 50px;
            padding: 20px;
            color: #a5b4cb;
            border-top: 1px solid rgba(255, 255, 255, 0.1);
        }}
        
        .warning {{
            background: rgba(255, 107, 107, 0.1);
            border: 1px solid rgba(255, 107, 107, 0.3);
            border-radius: 10px;
            padding: 15px;
            margin: 20px 0;
            color: #ffb4b4;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1 class="game-title">{game_data['title']}</h1>
            <h2 class="game-subtitle">{game_data['developer']}</h2>
            <div class="version-badge">{game_data['version']}</div>
            <p style="color: #a5b4cb; margin-top: 15px;">{game_data.get('tagline', 'HD Enhanced Graphics')}</p>
        </header>
        
        <div class="main-content">
            <div class="game-info">
                <img src="{game_data['main_image']}" alt="{game_data['title']}" class="game-image" onerror="this.src='https://via.placeholder.com/800x400?text=Game+Image'">
                
                <div class="description">
                    <h2>Game Description</h2>
                    <p>{game_data['description']}</p>
                </div>
                
                <div class="features">
                    <h2>Enhanced Features</h2>
                    <ul>
                        {features_html}
                    </ul>
                </div>
            </div>
            
            <div class="download-box">
                <h2>Download</h2>
                
                <div class="file-size">
                    <i class="fas fa-download"></i> File Size: <span>{game_data['file_size']}</span>
                </div>
                
                <a href="{game_data['download_link']}" class="download-btn" target="_blank">
                    <i class="fas fa-download"></i> DOWNLOAD
                </a>
                
                <div class="warning">
                    <i class="fas fa-exclamation-triangle"></i> Share With Your Friends! If the download link is broken, please inform us.
                </div>
                
                <div class="specs">
                    <h3>Game Specifications</h3>
                    {specs_html}
                </div>
            </div>
        </div>
        
        <div class="screenshots">
            <h2>Game Screenshots</h2>
            <div class="screenshot-grid">
                {screenshots_html}
            </div>
        </div>
        
        <footer>
            <p>This Web Site Made By {game_data.get('author', 'KNOX_XS')}</p>
            <p style="margin-top: 10px; font-size: 0.9rem; color: #8a9bb2;">All Rights Reserved • Generated on {datetime.now().strftime('%Y-%m-%d')}</p>
        </footer>
    </div>
</body>
</html>'''
        
        return html_template
    
    def save_page(self, game_data: Dict, filename: Optional[str] = None) -> str:
        """Generate and save HTML page"""
        
        if filename is None:
            # Create filename from game title
            safe_title = "".join(c for c in game_data['title'] if c.isalnum() or c in (' ', '-', '_')).rstrip()
            filename = f"{safe_title.replace(' ', '_').lower()}.html"
        
        filepath = os.path.join(self.output_dir, filename)
        
        html_content = self.generate_html(game_data)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return filepath
    
    def create_from_template(self, template_name: str = "call_of_duty") -> str:
        """Create a page from predefined templates"""
        
        templates = {
            "call_of_duty": {
                "title": "Call of Duty: Mobile",
                "developer": "Activision",
                "version": "v2.0.0",
                "tagline": "Ultimate Mobile FPS Experience",
                "description": "Experience the world's most iconic first-person shooter on your mobile device. Call of Duty: Mobile brings together classic multiplayer modes, battle royale, and iconic characters in one epic game.\n\nFeatures include:\n• Classic Multiplayer: Team Deathmatch, Domination, and more\n• Battle Royale: 100-player last-man-standing gameplay\n• Zombies Mode: Fight against hordes of undead\n• Regular updates with new maps, weapons, and events",
                "main_image": "https://www.callofduty.com/content/dam/atvi/callofduty/cod-touchui/mobile/home/hero-mobile.jpg",
                "file_size": "2.5GB",
                "download_link": "#",
                "author": "KNOX_XS",
                "features": [
                    "Completely remastered graphics with HD textures",
                    "60 FPS gameplay enabled",
                    "All weapons and characters unlocked",
                    "No ads experience",
                    "Optimized for mobile devices",
                    "Regular content updates"
                ],
                "specifications": [
                    {"Version": "v2.0.0"},
                    {"Genre": "First-Person Shooter"},
                    {"Developer": "Activision"},
                    {"Mod Info": "Premium Features Unlocked"},
                    {"Platform": "Android 7.0+ / iOS 11.0+"},
                    {"Release Date": "Updated Jan 2024"}
                ],
                "screenshots": [
                    "https://www.callofduty.com/content/dam/atvi/callofduty/cod-touchui/mobile/common/screenshots/mw3-screenshot-001.jpg",
                    "https://www.callofduty.com/content/dam/atvi/callofduty/cod-touchui/mobile/common/screenshots/mw3-screenshot-002.jpg",
                    "https://www.callofduty.com/content/dam/atvi/callofduty/cod-touchui/mobile/common/screenshots/mw3-screenshot-003.jpg",
                    "https://www.callofduty.com/content/dam/atvi/callofduty/cod-touchui/mobile/common/screenshots/mw3-screenshot-004.jpg"
                ]
            },
            "where_winds_meet": {
                "title": "Where Winds Meet",
                "developer": "NetEase Games",
                "version": "v1.9.0",
                "tagline": "Ancient China Martial Arts Adventure",
                "description": "Where Winds Meet is an action RPG set in the open world of 10th-century Ancient China during the Five Dynasties and Ten Kingdoms period. Players assume the role of a young swordsman exploring a war-torn land, mastering Eastern martial arts and various combat styles, including polearms, longswords, dual blades, sabers, and fans.\n\nThey will learn legendary techniques such as 'Acupuncture Strike', 'Lion's Roar', 'Merciful Harvest', and 'Tai Chi', while employing stealth for silent infiltrations and quiet assassinations.\n\nThe developers promise an authentic and immersive atmosphere that captures the essence of Ancient China, showcasing its nature, culture, and traditions. Players will also experience the impact of climate on the protagonist's health and the real consequences of their choices throughout the game.",
                "main_image": "https://shared.fastly.steamstatic.com/store_item_assets/steam/apps/3564740/6d94b048393d5358690a04a7db99f2c9739c703c/header_alt_assets_0.jpg?t=1768270140",
                "file_size": "3.05GB",
                "download_link": "#",
                "author": "KNOX_XS",
                "features": [
                    "Open-world Ancient China setting",
                    "Deep martial arts combat system",
                    "Multiple weapon styles to master",
                    "Dynamic weather and climate system",
                    "Choices with real consequences",
                    "Stealth and assassination mechanics"
                ],
                "specifications": [
                    {"Version": "v1.9.0"},
                    {"Genre": "Action RPG"},
                    {"Developer": "NetEase"},
                    {"Mod Info": "60 FPS Enabled"},
                    {"Platform": "Android 5.0+"},
                    {"Release Date": "Updated Dec 14, 2023"}
                ],
                "screenshots": [
                    "https://img.apkvision.org/where-winds-meet/where-winds-meet-1.webp",
                    "https://img.apkvision.org/where-winds-meet/where-winds-meet-2.webp",
                    "https://img.apkvision.org/where-winds-meet/where-winds-meet-3.webp",
                    "https://img.apkvision.org/where-winds-meet/where-winds-meet-5.webp"
                ]
            }
        }
        
        if template_name not in templates:
            print(f"Template '{template_name}' not found. Available templates: {list(templates.keys())}")
            return ""
        
        return self.save_page(templates[template_name])
    
    def create_custom_page(self) -> str:
        """Interactive function to create a custom game page"""
        try:
            print("=== Custom Game Page Generator ===\n")
            
            game_data = {}
            
            game_data['title'] = input("Game Title: ").strip()
            game_data['developer'] = input("Developer: ").strip() or "Unknown Developer"
            game_data['version'] = input("Version (e.g., v1.0.0): ").strip() or "v1.0.0"
            game_data['tagline'] = input("Tagline/Slogan: ").strip() or "HD Enhanced Graphics"
            
            print("\nGame Description (press Enter twice when done):")
            lines = []
            while True:
                line = input()
                if line == "" and (not lines or lines[-1] == ""):
                    break
                lines.append(line)
            game_data['description'] = "\n".join(lines).strip() or "No description provided."
            
            game_data['main_image'] = input("\nMain Image URL: ").strip() or "https://via.placeholder.com/800x400?text=Game+Image"
            game_data['file_size'] = input("File Size (e.g., 1.5GB): ").strip() or "Unknown"
            game_data['download_link'] = input("Download Link: ").strip() or "#"
            game_data['author'] = input("Page Author: ").strip() or "KNOX_XS"
            
            print("\nEnter features (one per line, leave empty to finish):")
            features = []
            while True:
                feature = input("Feature: ").strip()
                if not feature:
                    break
                features.append(feature)
            game_data['features'] = features or ["Enhanced graphics and performance"]
            
            print("\nEnter specifications (format: 'Key: Value', leave empty to finish):")
            specs = []
            while True:
                spec_input = input("Spec: ").strip()
                if not spec_input:
                    break
                if ":" in spec_input:
                    key, value = spec_input.split(":", 1)
                    specs.append({key.strip(): value.strip()})
                else:
                    print("  Invalid format. Please use 'Key: Value'")
            
            # Add default specs if none provided
            if not specs:
                specs = [
                    {"Version": game_data['version']},
                    {"Genre": "Action/Adventure"},
                    {"Developer": game_data['developer']},
                    {"Platform": "Android 5.0+"},
                    {"Release Date": datetime.now().strftime("Updated %b %Y")}
                ]
            game_data['specifications'] = specs
            
            print("\nEnter screenshot URLs (leave empty to finish):")
            screenshots = []
            while True:
                url = input("Screenshot URL: ").strip()
                if not url:
                    break
                screenshots.append(url)
            
            # Add placeholder if no screenshots
            if not screenshots:
                screenshots = ["https://via.placeholder.com/400x225?text=Screenshot+1"] * 4
            game_data['screenshots'] = screenshots
            
            filename = input("\nOutput filename (leave empty for auto-generated): ").strip()
            
            return self.save_page(game_data, filename if filename else None)
        except (KeyboardInterrupt, EOFError):
            print("\n\nOperation cancelled by user.")
            return ""

def main():
    """Main function to run the generator"""
    try:
        generator = GamePageGenerator()
        
        print("=== HTML Game Page Generator ===\n")
        print("Choose an option:")
        print("1. Create Call of Duty page (template)")
        print("2. Create Where Winds Meet page (template)")
        print("3. Create custom game page")
        print("4. Generate all templates")
        
        choice = input("\nEnter choice (1-4): ").strip()
        
        if choice == "1":
            filepath = generator.create_from_template("call_of_duty")
            print(f"\n✓ Generated: {filepath}")
        elif choice == "2":
            filepath = generator.create_from_template("where_winds_meet")
            print(f"\n✓ Generated: {filepath}")
        elif choice == "3":
            filepath = generator.create_custom_page()
            if filepath:
                print(f"\n✓ Generated: {filepath}")
        elif choice == "4":
            for template in ["call_of_duty", "where_winds_meet"]:
                filepath = generator.create_from_template(template)
                if filepath:
                    print(f"✓ Generated: {filepath}")
        else:
            print("Invalid choice!")
        
        print(f"\nAll files saved in: {os.path.abspath(generator.output_dir)}")
        print("\nTo view the pages, open the HTML files in any web browser.")
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram interrupted by user.")

if __name__ == "__main__":
    main()