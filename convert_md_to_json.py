#!/usr/bin/env python3
"""
convert_md_to_json.py

Convert all markdown files in the stories/ directory to a single JSON file 
compatible with the Echoes of Gaza frontend.
"""

import os
import json
import re
from pathlib import Path
import yaml
from datetime import datetime

def extract_frontmatter_and_content(file_path):
    """Extract YAML frontmatter and content from a markdown file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Look for YAML frontmatter between --- delimiters
    frontmatter_match = re.match(r'---\n(.*?)\n---\n(.*)', content, re.DOTALL)
    
    if frontmatter_match:
        frontmatter_str = frontmatter_match.group(1)
        content_str = frontmatter_match.group(2)
        
        # Parse YAML frontmatter
        frontmatter = yaml.safe_load(frontmatter_str)
        
        return frontmatter, content_str.strip()
    else:
        # If no frontmatter found, return empty frontmatter and full content
        print(f"Warning: No YAML frontmatter found in {file_path}")
        return {}, content

def convert_markdown_to_json():
    """Convert all markdown files in stories/ to JSON format."""
    
    # Directory paths
    stories_dir = Path('stories')
    data_dir = Path('data')
    data_dir.mkdir(exist_ok=True)
    
    # Get all markdown files
    md_files = list(stories_dir.glob('*.md'))
    md_files = [f for f in md_files if f.name != 'template.md']  # Exclude template
    
    print(f"Found {len(md_files)} markdown files to process...")
    
    stories = []
    for i, md_file in enumerate(md_files, 1):
        print(f"Processing {md_file.name}...")
        
        # Extract frontmatter and content
        frontmatter, content = extract_frontmatter_and_content(md_file)
        
        # Create story object with defaults
        story = {
            "id": i,
            "title": frontmatter.get('title', 'Untitled Story'),
            "location": frontmatter.get('location', 'Gaza Strip'),
            "date": frontmatter.get('date', datetime.now().strftime('%Y-%m-%d')),
            "summary": content[:200] + "..." if len(content) > 200 else content,
            "body_html": f"<p>{content.replace(chr(10), '</p><p>')}</p>" if content else "<p>No content available.</p>",
            "theme": frontmatter.get('tags', ['uncategorized'])[0] if frontmatter.get('tags') else 'Uncategorized',
            "source": frontmatter.get('source', ''),
            "sources": [{"name": "Source", "url": frontmatter.get('source', '')}] if frontmatter.get('source') else [],
            "verified": frontmatter.get('verified', False),
            "tags": frontmatter.get('tags', ['uncategorized']),
            "thumbnail": f"https://placehold.co/400x225/3a86ff/white?text={i}",
            "image": f"https://placehold.co/800x450/3a86ff/white?text={i}"
        }
        
        stories.append(story)
    
    # Write to data/stories.json
    output_file = data_dir / 'stories.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump({"stories": stories}, f, ensure_ascii=False, indent=2)
    
    print(f"\nSuccessfully converted {len(stories)} stories to {output_file}")
    print(f"Stories saved with IDs from 1 to {len(stories)}")

if __name__ == '__main__':
    # Make sure pyyaml is available
    try:
        import yaml
    except ImportError:
        print("Error: PyYAML is not installed.")
        print("Please install it with: pip install pyyaml")
        exit(1)
    
    convert_markdown_to_json()