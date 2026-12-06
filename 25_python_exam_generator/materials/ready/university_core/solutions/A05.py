def read_sections(stream):
    sections = {}
    orphans = []
    current = None
    for number, line in enumerate(stream, 1):
        text = line.strip()
        if text and not text.startswith("#"):
            name = text[1:-1].strip()
            is_header = text.startswith("[") and text.endswith("]") and name != ""
            if is_header:
                current = name
                if current not in sections:
                    sections[current] = []
            elif current is None:
                orphans.append((number, text))
            else:
                sections[current].append(text)
    return sections, orphans
