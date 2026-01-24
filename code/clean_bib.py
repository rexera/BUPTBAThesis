import re
import sys

def has_chinese(text):
    """Check if the text contains Chinese characters."""
    return any(u'\u4e00' <= char <= u'\u9fff' for char in text)

def get_field_content(lines, field_name):
    """
    Extract the content of a specific field from a list of lines.
    Returns the content string (without braces/quotes if possible) or None.
    """
    content = ""
    capturing = False
    brace_balance = 0
    
    for line in lines:
        stripped = line.strip()
        
        # Start capturing
        if not capturing:
            if re.match(rf'^\s*{field_name}\s*=', stripped, re.IGNORECASE):
                capturing = True
                # Remove the key part
                line_content = re.sub(rf'^\s*{field_name}\s*=\s*', '', line, flags=re.IGNORECASE)
                content += line_content
                brace_balance += line.count('{') - line.count('}')
                if brace_balance == 0 and ('{' in line or '"' in line):
                    # Single line field potentially
                    return clean_bib_value(content)
        elif capturing:
            content += line
            brace_balance += line.count('{') - line.count('}')
            if brace_balance == 0:
                return clean_bib_value(content)
                
    return None

def clean_bib_value(value):
    """Remove braces, quotes, commas from the end of a bib value."""
    # Remove trailing comma
    value = value.strip()
    if value.endswith(','):
        value = value[:-1]
    
    # Remove surrounding braces or quotes
    # This is a simplistic cleanup
    value = value.strip()
    if (value.startswith('{') and value.endswith('}')) or \
       (value.startswith('"') and value.endswith('"')):
        value = value[1:-1]
        
    return value

def clean_bib(input_file, output_file_en, output_file_zh):
    fields_to_remove = [
        'abstract', 
        'file', 
        'note', 
        'urldate', 
        'language', 
        'copyright', 
        'keywords', 
        'issn', 
        'isbn',
        'url'
    ]
    
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found.")
        return

    # Group lines into entries
    entries = []
    current_entry = []
    for line in lines:
        if line.strip().startswith('@') and current_entry:
            entries.append(current_entry)
            current_entry = []
        current_entry.append(line)
    if current_entry:
        entries.append(current_entry)

    cleaned_en_entries = []
    cleaned_zh_entries = []

    for entry_lines in entries:
        # Skip empty blocks
        if not "".join(entry_lines).strip():
            continue
            
        # 1. Filter unwanted fields
        filtered_lines = []
        skip_mode = False
        brace_balance = 0
        
        for line in entry_lines:
            stripped = line.strip()
            
            if not skip_mode:
                is_target_field = False
                for field in fields_to_remove:
                    if re.match(rf'^\s*{field}\s*=', stripped, re.IGNORECASE):
                        is_target_field = True
                        break
                
                if is_target_field:
                    skip_mode = True
                    brace_balance = line.count('{') - line.count('}')
                    # If self-contained on one line
                    if brace_balance == 0:
                        skip_mode = False
                else:
                    filtered_lines.append(line)
            else:
                brace_balance += line.count('{') - line.count('}')
                if brace_balance == 0:
                    skip_mode = False

        # 2. Analyze entry (ID and Title)
        entry_text = "".join(filtered_lines)
        
        # Extract ID
        # First line usually: @type{ID,
        first_line = filtered_lines[0] if filtered_lines else ""
        id_match = re.match(r'@[^{]+{([^,]+),', first_line)
        
        if not id_match:
            # Not a standard entry (maybe comment or preamble), just keep it in EN
            cleaned_en_entries.extend(filtered_lines)
            continue
            
        current_id = id_match.group(1).strip()
        
        # Extract Title to check for Chinese
        title = get_field_content(filtered_lines, 'title')
        is_zh = False
        if title:
            is_zh = has_chinese(title)
        
        if is_zh:
            # 3. Modify ID for Chinese entries
            # "zh-" + current_id + "-" + first 5 chars of title
            
            # Clean title for identifier usage (remove braces, spaces, etc)
            # title variable already has outer braces removed by get_field_content
            # We need to remove internal braces if any, e.g. {Analysis}
            clean_t = re.sub(r'[\{\}\"\']', '', title)
            clean_t = clean_t.strip()
            suffix = clean_t[:5]
            
            new_id = f"zh-{current_id}-{suffix}"
            
            # Replace ID in the first line
            # Use replacement only on the first occurrence to avoid replacing other text
            filtered_lines[0] = filtered_lines[0].replace(current_id, new_id, 1)
            
            cleaned_zh_entries.extend(filtered_lines)
        else:
            cleaned_en_entries.extend(filtered_lines)

    # Write outputs
    with open(output_file_en, 'w', encoding='utf-8') as f:
        f.writelines(cleaned_en_entries)
        
    with open(output_file_zh, 'w', encoding='utf-8') as f:
        f.writelines(cleaned_zh_entries)
        
    print(f"Processed {len(entries)} entries.")
    print(f"English entries written to: {output_file_en}")
    print(f"Chinese entries written to: {output_file_zh}")

if __name__ == "__main__":
    # Hardcoded parameters as per user preference
    clean_bib('word_order.bib', 'ref.bib', 'ref_zh.bib')
