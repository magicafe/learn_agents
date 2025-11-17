from datetime import datetime

def get_date() -> str:
    return f"It is currently {datetime.now().month} {datetime.now().year}"

if __name__ == "__main__":
    print(get_date())