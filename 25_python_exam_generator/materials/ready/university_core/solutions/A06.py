def parse_windows(rows):
    valid = []
    errors = []
    for number, row in enumerate(rows, 1):
        parts = row.split(":")
        if len(parts) != 2:
            errors.append((number, "format"))
        else:
            try:
                start = int(parts[0])
                stop = int(parts[1])
            except ValueError:
                errors.append((number, "integer"))
            else:
                if 0 <= start < stop <= 1440:
                    valid.append((number, start, stop))
                else:
                    errors.append((number, "bounds"))
    return valid, errors
