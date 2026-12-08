"""Preserved first prototype (intentionally incomplete validation)."""
def check(stock, requested):
    if type(stock) not in (int, float) or type(requested) not in (int, float):
        return "INVALID: use whole units in range"
    if not 1 <= requested <= 1000 or stock > 1000:
        return "INVALID: use whole units in range"
    return "AVAILABLE" if requested <= stock else "UNAVAILABLE"
