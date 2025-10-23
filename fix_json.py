import json
import re

# Read the file as text
with open('/data/work/echo/stories01.json', 'r', encoding='utf-8') as file:
    content = file.read()

# Find all JSON objects with "stories" arrays
pattern = r'\{[^}]*"stories"[^}]*\[(?:[^[\]]*|\[(?:[^[\]]*|\[[^[\]]*\])*])*?\]\}'
matches = re.findall(pattern, content)

all_stories = []
id_counter = 1

# Extract stories from each matched object
for match in matches:
    try:
        json_obj = json.loads(match)
        stories = json_obj.get('stories', [])
        
        # Update IDs to make them unique
        for story in stories:
            story['id'] = id_counter
            id_counter += 1
        
        all_stories.extend(stories)
    except json.JSONDecodeError:
        print(f"Failed to parse JSON object: {match[:100]}...")
        continue

# Create the fixed JSON structure
fixed_data = {"stories": all_stories}

# Write the fixed JSON to a new file
with open('/data/work/echo/stories01_fixed.json', 'w', encoding='utf-8') as file:
    json.dump(fixed_data, file, ensure_ascii=False, indent=2)

print(f"Fixed JSON file created with {len(all_stories)} stories")