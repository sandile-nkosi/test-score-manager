def parse_csv(data):
    rows = []
    row = []
    field = ""

    inside_quotes = False
    i = 0

    while i < len(data):
        char = data[i]

        if char == '"':
            if inside_quotes:
                # Handle escaped quotation marks
                if i + 1 < len(data) and data[i + 1] == '"':
                    field += '"'
                    i += 1
                else:
                    inside_quotes = False
            else:
                inside_quotes = True

        elif char == ',' and not inside_quotes:
            row.append(field)
            field = ""

        elif char == '\n' and not inside_quotes:
            row.append(field)
            rows.append(row)

            row = []
            field = ""

        elif char == '\r' and not inside_quotes:
            # Ignore carriage returns in Windows line endings
            pass

        else:
            field += char

        i += 1

    # Add the final field and row
    if field or row:
        row.append(field)
        rows.append(row)

    if inside_quotes:
        raise ValueError("Invalid CSV: unclosed quotation mark")

    return rows
