from datetime import datetime


def main() -> None:
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("Xin chào! Môi trường của tôi đã sẵn sàng cho khóa học AI Agent 101!")
    print(f"Thời gian hiện tại: {now}")


if __name__ == "__main__":
    main()
