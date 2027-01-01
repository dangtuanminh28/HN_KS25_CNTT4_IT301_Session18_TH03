"""Chương trình menu dòng lệnh lịch suất chiếu CGV. Chạy: python main.py"""
from suat_chieu import make_shows, sort_shows, book, still_open


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV - LỊCH SUẤT CHIẾU =====")
    print("1. Xem lịch theo tiêu chí")
    print("2. Đặt vé")
    print("3. Xem suất còn vé")
    print("4. Thoát")

def show_rows(rows):
    """Có sẵn. In từng dòng "1. S02 | 09:15 | P1 | Doraemon | 120 ghế"."""
    for k, (code, film, time, room, seats) in enumerate(rows, 1):
        print("%d. %s | %s | P%d | %s | %d ghế" % (k, code, time, room, film, seats))

def show_movie(movie):
    while True:
        print("1. Theo giờ chiếu")
        print("2. Nhiều ghế trống nhất")
        print("3. Theo tên phim")
        choice_mini = input("Chọn tiêu chí(1-3): ").strip()
        show_rows(sort_shows(movie, choice_mini))


def book_movie(shows):
    code_text = input("Mã suất: ")
    seats_text = input("Số vé: ")
    code, seats_left = book(shows, code_text, seats_text)
    print(f"Đã đặt vé suất {code}, còn {seats_left} ghế")

def open_movie(shows):
    rows = still_open(shows)
    if len(rows) == 0:
        print("Không còn suất nào còn vé.")
    else:
        show_rows(rows)

def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        try :
            match choice:
                case '1':
                    show_movie(shows)
                case '2':
                    book_movie(shows)
                case '3':
                    open_movie(shows)
                case '4':
                    print("Tạm biệt!")
                    break
                case _: 
                    raise ValueError("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as err:
            print(f"Lỗi: {err}")

if __name__ == "__main__":
    main()