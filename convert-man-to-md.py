#!/usr/bin/env python3
from pathlib import Path
import re
import gzip

SRC_ROOT = Path('source')
DST_ROOT = Path('md')
MACRO_RE = re.compile(r'^\.(\S+)(?:\s+(.*))?')

# Map man sections to descriptive category names
CATEGORIES = {
    'man1': 'commands',
    'man2': 'syscalls',
    'man3': 'libraries',
    'man4': 'devices',
    'man5': 'formats',
    'man6': 'games',
    'man7': 'misc',
    'man8': 'admin'
}


def clean_text(line: str) -> str:
    # Replace roff escapes and font sequences with markdown.
    # Handle \\fB, \\fI, \\fR, \\& and simple escape sequences.
    text = line.rstrip('\n')

    # Replace common roff escapes
    text = text.replace('\\&', '')
    text = text.replace('\\e', '-')
    text = text.replace('\\-', '-')
    text = text.replace('\\*', '*')
    text = text.replace('\\|', '|')
    text = text.replace('\\~', '~')
    text = text.replace('\\(em', '—')
    text = text.replace('\\(', '')
    text = text.replace('\\|', '|')

    # Convert font escapes to markdown bold/italic.
    out = []
    fmt = None
    i = 0
    while i < len(text):
        if text[i:i+3] == '\\fB':
            fmt = 'bold'
            out.append('**')
            i += 3
            continue
        if text[i:i+3] == '\\fI':
            fmt = 'italic'
            out.append('*')
            i += 3
            continue
        if text[i:i+3] == '\\fR':
            if fmt == 'bold':
                out.append('**')
            elif fmt == 'italic':
                out.append('*')
            fmt = None
            i += 3
            continue
        if text[i] == '\\' and i + 1 < len(text):
            # Remove unknown roff escape and keep the next character if printable.
            if text[i+1] in 'n\"' or text[i+1] == '&':
                i += 2
                continue
            out.append(text[i+1])
            i += 2
            continue
        out.append(text[i])
        i += 1

    result = ''.join(out)
    result = result.replace('  ', ' ')
    return result


def parse_roff_file(path: Path, category: str) -> str:
    # Skip .so (symlink reference) files
    if path.suffix == '.so' or path.name.endswith('.so'):
        return ''
    
    # Handle both plain and gzip-compressed files
    if path.suffix == '.gz':
        try:
            with gzip.open(path, 'rt', encoding='utf-8', errors='ignore') as f:
                lines = f.read().splitlines()
        except (gzip.BadGzipFile, OSError):
            # If it's not a valid gzip file, try reading as plain text
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.read().splitlines()
    else:
        lines = path.read_text(encoding='utf-8', errors='ignore').splitlines()
    
    # Skip if first line is a .so reference
    if lines and lines[0].strip().startswith('.so '):
        return ''
    
    output = []
    pending_blank = False
    in_code = False
    awaiting_tp_term = False
    pending_tp_term = None
    tp_def_lines = []
    ip_arg = None
    saw_section = False

    def flush_tp_block() -> None:
        nonlocal pending_tp_term, tp_def_lines, awaiting_tp_term
        if pending_tp_term is None:
            pending_tp_term = None
            tp_def_lines = []
            awaiting_tp_term = False
            return
        if pending_tp_term.startswith('**') or pending_tp_term.startswith('*'):
            output.append(pending_tp_term)
        else:
            output.append(f'**{pending_tp_term}**')
        if tp_def_lines:
            output.append(f': {tp_def_lines[0]}')
            for line in tp_def_lines[1:]:
                output.append(f'  {line}')
        output.append('')
        pending_tp_term = None
        tp_def_lines = []
        awaiting_tp_term = False

    for raw in lines:
        if raw.startswith('.\"'):
            continue
        if not saw_section and raw.strip().startswith('*'):
            continue
        m = MACRO_RE.match(raw)
        if m:
            macro, arg = m.group(1), m.group(2) or ''
            macro = macro.strip()
            if in_code and macro not in {'fi', 'nf'}:
                output.append('```')
                in_code = False
            if macro in {'TH', 'SH', 'SS', 'LP', 'PP', 'sp', 'PD', 'nh', 'ad', 'ig', 'ie', 'el'}:
                if macro == 'SH':
                    saw_section = True
                    flush_tp_block()
                    title = arg.strip().strip('"')
                    output.append(f'## {clean_text(title)}')
                    output.append('')
                elif macro == 'SS':
                    saw_section = True
                    flush_tp_block()
                    title = arg.strip().strip('"')
                    output.append(f'### {clean_text(title)}')
                    output.append('')
                elif macro in {'PP', 'sp', 'LP', 'PD'}:
                    pending_blank = True
                continue
            if macro == 'TP':
                flush_tp_block()
                term_line = arg.strip()
                if term_line and not term_line.isdigit():
                    pending_tp_term = clean_text(term_line)
                    awaiting_tp_term = False
                else:
                    pending_tp_term = None
                    awaiting_tp_term = True
                continue
            if macro == 'IP':
                flush_tp_block()
                parts = raw.split(None, 2)
                ip_arg = parts[1] if len(parts) > 1 else ''
                if ip_arg.isdigit():
                    output.append('```')
                    in_code = True
                elif ip_arg:
                    output.append(f'* {clean_text(ip_arg)}')
                continue
            if macro == 'nf':
                output.append('```')
                in_code = True
                continue
            if macro == 'fi':
                if in_code:
                    output.append('```')
                    in_code = False
                continue
            if macro == 'RS' or macro == 'RE':
                continue
            if macro in {'BR', 'BI', 'IB', 'RI', 'IR'}:
                content = arg.replace('  ', ' ')
                content = clean_text(content)
                output.append(content)
                continue
            continue
        text = clean_text(raw)
        if not text:
            if pending_tp_term is not None and tp_def_lines:
                flush_tp_block()
            pending_blank = True
            continue
        if awaiting_tp_term:
            pending_tp_term = text
            awaiting_tp_term = False
            continue
        if pending_tp_term is not None and not awaiting_tp_term:
            tp_def_lines.append(text)
            continue
        if in_code:
            output.append(text)
            continue
        if pending_blank:
            output.append('')
            pending_blank = False
        output.append(text)
    if pending_tp_term is not None:
        flush_tp_block()
    if in_code:
        output.append('```')
    content = '\n'.join(output).strip() + '\n'

    # Add front matter with tags optimized for Obsidian
    tags = ['linux', 'manpage', 'turkish']
    if category == 'commands':
        tags.extend(['command', 'user_command'])
    elif category == 'syscalls':
        tags.extend(['syscall', 'system_call'])
    elif category == 'libraries':
        tags.extend(['library', 'function'])
    elif category == 'devices':
        tags.extend(['device', 'special_file'])
    elif category == 'formats':
        tags.extend(['format', 'file_format'])
    elif category == 'games':
        tags.extend(['game'])
    elif category == 'misc':
        tags.extend(['miscellaneous'])
    elif category == 'admin':
        tags.extend(['admin', 'administration', 'system_admin'])

    front_matter = f'---\ntags: {tags}\n---\n\n'
    return front_matter + content


def convert_all() -> None:
    if not SRC_ROOT.exists():
        raise SystemExit('source/ dizini bulunamadı.')
    # Clean up old structure
    if DST_ROOT.exists():
        import shutil
        shutil.rmtree(DST_ROOT)
    DST_ROOT.mkdir(parents=True, exist_ok=True)
    for subdir in sorted(SRC_ROOT.iterdir()):
        if not subdir.is_dir() or not subdir.name.startswith('man'):
            continue
        category = CATEGORIES.get(subdir.name, subdir.name)
        out_subdir = DST_ROOT / category
        out_subdir.mkdir(parents=True, exist_ok=True)
        for file in sorted(subdir.glob('*')):
            if not file.is_file():
                continue
            # Skip .so (symlink reference) files
            if file.name.endswith('.so') or file.name.endswith('.so.gz'):
                continue
            # Get base name without .gz and man section number (e.g., apachectl.8.gz -> apachectl)
            base_name = file.stem
            if base_name.endswith('.8') or base_name.endswith('.1') or base_name.endswith('.2') or \
               base_name.endswith('.3') or base_name.endswith('.4') or base_name.endswith('.5') or \
               base_name.endswith('.6') or base_name.endswith('.7'):
                base_name = base_name.rsplit('.', 1)[0]
            out_file = out_subdir / (base_name + '.md')
            content = parse_roff_file(file, category)
            if content:  # Only write if there's actual content
                out_file.write_text(content, encoding='utf-8')
                print(f'Converted {file} -> {out_file}')

if __name__ == '__main__':
    convert_all()
