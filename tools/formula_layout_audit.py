"""Resolve the real CSS cascade for the Learn formula picker and topic card."""
from pathlib import Path
from mobile_layout_audit import parse_rules, winner

css = (Path(__file__).resolve().parents[1] / 'src/styles.css').read_text()
for width in (320, 360, 412, 680, 1440):
    rules = parse_rules(css, width)
    for cls in ('fx-agrid', 'fx-topic-grid'):
        result = winner(rules, {cls}, 'div', 'grid-template-columns', [{'formula-body'}, {'formula-dialog'}])
        assert result, (width, cls)
        value = result[1]
        if width <= 320:
            assert value == 'minmax(0, 1fr)', (width, cls, value)
        elif width <= 680:
            assert value == 'repeat(2, minmax(0, 1fr))', (width, cls, value)
        else:
            assert 'auto-fit' in value, (width, cls, value)
    result = winner(rules, {'fx-card-toggle'}, 'button', 'flex',
                    [{'fx-card-head'}, {'fx-card'}, {'formula-body'}, {'formula-dialog'}])
    assert result and (width > 680 or result[1] == '0 0 auto'), (width, result)
    print(f'{width}px: picker grids and topic header resolve correctly')
