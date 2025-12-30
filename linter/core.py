# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import re
import os

class CssDuplicateLinter:
    # A simplified regex approach to finding selectors.
    # It assumes selectors are at start of line or after }
    # This is not a full CSS parser, so edge cases exist.
    
    # We strip comments first.
    
    @staticmethod
    def strip_comments(text):
        return re.sub(r'/\*.*?\*/', '', text, flags=re.DOTALL)

    @staticmethod
    def scan_file(filepath):
        issues = []
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            clean_content = CssDuplicateLinter.strip_comments(content)
            
            # Basic parsing: split by '}' to get blocks
            blocks = clean_content.split('}')
            
            seen_selectors = {}
            
            for block in blocks:
                if '{' in block:
                    parts = block.split('{')
                    selector_str = parts[0].strip()
                    # Selector might contain newlines
                    selectors = [s.strip() for s in selector_str.split(',')]
                    
                    for sel in selectors:
                        sel = sel.strip()
                        if not sel: continue
                        if sel.startswith('@'): continue # Ignore media queries/keyframes
                        
                        if sel in seen_selectors:
                            # We can't easily get line number from this crude parsing without mapping back
                            # So identifying duplicates is easy, location is hard.
                            # We'll just verify file integrity.
                            pass

            # Improved per-line approach for location?
            # Or regex based:
            # For each distinct selector, count occurrences?
            # Complexity is high for pure regex.
            
            # Alternative: simpler line-based approach for simple CSS
            # Iterate lines, if line ends with {, content before is selector.
            
            with open(filepath, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                
            seen = {}
            
            for line_num, line in enumerate(lines, 1):
                line = line.strip()
                if line.endswith('{'):
                    sel = line[:-1].strip()
                    if ',' in sel:
                        # Split valid grouped selectors?
                        pass 
                    
                    if sel and not sel.startswith('@') and not sel.startswith('from') and not sel.startswith('to'):
                         if sel in seen:
                             issues.append({
                                 'line': line_num,
                                 'file': filepath,
                                 'selector': sel,
                                 'prev_line': seen[sel],
                                 'msg': f"Duplicate selector '{sel}' found (first seen at line {seen[sel]})"
                             })
                         else:
                             seen[sel] = line_num
                             
        except Exception:
            pass
        return issues

    @staticmethod
    def scan_directory(directory):
        all_issues = []
        for root, dirs, files in os.walk(directory):
            if 'node_modules' in dirs: dirs.remove('node_modules')
            if '.git' in dirs: dirs.remove('.git')
            
            for file in files:
                if file.endswith('.css'):
                    path = os.path.join(root, file)
                    issues = CssDuplicateLinter.scan_file(path)
                    all_issues.extend(issues)
        return all_issues

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
