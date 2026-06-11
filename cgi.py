# Minimal compatibility shim for removed stdlib `cgi` module
# Provides parse_header used by httpx for content-type parsing.

def parse_header(value):
    """Parse a header like 'text/plain; charset=utf-8' into (value, params dict).
    This is a lightweight implementation sufficient for httpx's needs.
    """
    if not value:
        return '', {}

    parts = [p.strip() for p in value.split(';')]
    main = parts[0].lower()
    params = {}

    for param in parts[1:]:
        if '=' in param:
            k, v = param.split('=', 1)
            k = k.strip().lower()
            v = v.strip()
            if len(v) >= 2 and ((v[0] == v[-1] == '"') or (v[0] == v[-1] == "'")):
                v = v[1:-1]
            params[k] = v
        else:
            # flag parameters without value
            params[param.lower()] = ''

    return main, params

# Backwards-compat: make function available as in older stdlib
parse_multipart = None

# Minimal API expectations
__all__ = ["parse_header"]
