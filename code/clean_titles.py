import re
import sys

def clean_titles(file_path):
    protected_words = {"Chinese", "English"}
    # Use markers that are unlikely to appear in the text
    MARKER_OPEN = "__BRACE_OPEN__"
    MARKER_CLOSE = "__BRACE_CLOSE__"

    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    new_lines = []
    iterator = iter(lines)
    
    try:
        while True:
            line = next(iterator)
            
            # Check for title field start: title = { ...
            # We assume the standard format where 'title' is at the start of the line (after whitespace)
            match = re.search(r'^(\s*title\s*=\s*\{)(.*)', line, re.IGNORECASE)
            if match:
                prefix = match.group(1)
                rest = match.group(2)
                
                # We need to capture the full title content which might span multiple lines
                full_field = line
                
                # Count braces to find the end of the field
                open_braces = full_field.count('{')
                close_braces = full_field.count('}')
                
                # Continue reading lines until braces balance (or we suspect we're done)
                # Note: BibTeX fields usually end with "}," or "}"
                # We stop when close_braces >= open_braces, but strictly it should be balanced relative to the start
                # Since 'title = {' adds 1 open brace, we need to balance that.
                
                # However, the simple counting might fail if there are escaped braces \{
                # But for this task, standard braces are the concern.
                
                while open_braces > close_braces:
                    try:
                        next_line = next(iterator)
                        full_field += next_line
                        open_braces += next_line.count('{')
                        close_braces += next_line.count('}')
                    except StopIteration:
                        break
                
                # Now extract the content inside the delimiters
                # The delimiters are the first '{' and the matching '}'
                
                start_idx = full_field.find('{')
                
                # Find matching closing brace
                balance = 0
                content_start = start_idx + 1
                content_end = -1
                
                for i, char in enumerate(full_field[start_idx:]):
                    if char == '{':
                        balance += 1
                    elif char == '}':
                        balance -= 1
                        if balance == 0:
                            content_end = start_idx + i
                            break
                
                if content_end != -1:
                    title_content = full_field[content_start:content_end]
                    
                    # Process the title content
                    current_content = title_content
                    
                    while True:
                        # Find innermost braces: {text} where text has no { or }
                        match = re.search(r'\{([^{}]+)\}', current_content)
                        if not match:
                            break
                        
                        inner_text = match.group(1)
                        
                        if inner_text in protected_words:
                            # Protect it by replacing braces with markers
                            replacement = MARKER_OPEN + inner_text + MARKER_CLOSE
                        else:
                            # Remove braces
                            replacement = inner_text
                        
                        # Replace only the first occurrence found to avoid overlapping issues (though regex finds one)
                        # We use the span to be precise
                        span = match.span()
                        current_content = current_content[:span[0]] + replacement + current_content[span[1]:]
                    
                    # Restore markers to braces
                    current_content = current_content.replace(MARKER_OPEN, "{").replace(MARKER_CLOSE, "}")
                    
                    # Reconstruct the field
                    processed_field = full_field[:content_start] + current_content + full_field[content_end:]
                    new_lines.append(processed_field)
                else:
                    # Could not parse boundaries, keep original
                    new_lines.append(full_field)
            else:
                new_lines.append(line)
                
    except StopIteration:
        pass

    # Write back to file
    with open(file_path, 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
    print(f"Processed {file_path}")

if __name__ == "__main__":
    clean_titles("ref.bib")

