from datetime import datetime

def format_rupiah(amount: int) -> str:
    return f"Rp {amount:,}".replace(',', '.')

def current_time() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
