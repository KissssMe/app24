# Alternative extractor (experimental)

_ALT_TS_START = 1
_ALT_TS_END = 16
_ALT_LVL_START = 18
_ALT_LVL_END = 22


def extract_alt(line):
    """Alternative extraction logic."""
    if not line:
        return None
    
    ts = line[_ALT_TS_START:_ALT_TS_END]
    lvl = line[_ALT_LVL_START:_ALT_LVL_END]
    
    return {
        'timestamp': ts.strip(),
        'level': lvl.strip()
    }


def get_alt_positions():
    """Return alternative position settings."""
    return {
        'timestamp': (_ALT_TS_START, _ALT_TS_END),
        'level': (_ALT_LVL_START, _ALT_LVL_END)
    }



