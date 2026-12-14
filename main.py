from datetime import datetime


def main() -> None:
    """In lời chào sẵn sàng kèm ngày giờ hiện tại."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Xin chào! Môi trường của tôi đã sẵn sàng cho khóa học AI Agent 101! ({now})")


if __name__ == "__main__":
    main()
