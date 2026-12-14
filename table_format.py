def simple_grid(rows):
    rows = [list(row) for row in rows]
    if not rows:
        return ''

    column_count = max(len(row) for row in rows)
    cells = [
        [str(value) if value is not None else '' for value in row]
        + [''] * (column_count - len(row))
        for row in rows
    ]
    widths = [
        max(len(row[column]) for row in cells)
        for column in range(column_count)
    ]

    def border():
        return '+' + '+'.join('-' * (width + 2) for width in widths) + '+'

    lines = [border()]
    for row in cells:
        lines.append(
            '| ' + ' | '.join(
                value.ljust(width) for value, width in zip(row, widths)
            ) + ' |'
        )
        lines.append(border())
    return '\n'.join(lines)
