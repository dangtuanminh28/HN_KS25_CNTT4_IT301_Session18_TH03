# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output


| Chức năng | Dữ liệu nhập (kiểu)    | Kết quả in ra khi hợp lệ                                                                                                                                          | Thông báo trong các bẫy                                                                                                                                     |
| ----------- | -------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1           | choice_mini(str)           | Menu phụ:<br />1.giờ tăng, cùng giờ phòng tăng<br /> 2.ghế trống giảm, cùng ghế giờ tăng rồi phòng tăng<br /> 3.tên phim A-Z, cùng phim giờ tăng | Nhập sai chức năng menu phụ: "Tiêu chí phải là 1, 2 hoặc 3"                                                                                            |
| 2           | code(str), seats_text(int) | "Đã đặt vé suất (mã), còn<n> (số ghế) ghế"                                                                                                                | - Hết vé: "Suất (mã) đã hết vé"<br />- Suất không có: "Không có suất (mã)"<br />- Vé không hợp lệ: "Số vé phải từ 1 đến (ghế trống)" |
| 3           | Không có                 | In ra danh sách suất còn vé                                                                                                                                       | Hết vé: "Suất (mã) đã hết vé"                                                                                                                           |
| 4           | Không có                 | "Tạm biệt!"                                                                                                                                                         | Nhập sai chức năng: "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."                                                                         |

## 2. Luồng chương trình

- Chạy dữ liệu make_shows() mỗi suất là [mã, phim, giờ, phòng, ghế trống] rồi hiển thị chức năng 1-4 vòng lặp
- Chức năng 1: Menu phụ
  1. Hiển thị suất theo giờ tăng, cùng giờ thì phòng tăng
  2. Hiển thị suất theo số ghế trống giảm, cùng ghế thì giờ tăng rồi phòng tăng
  3. Hiển thị suất tên phim theo A-Z, cùng tên phim thì giờ tăng
- Chức năng 2: đặt vé bằng nhập dữ liệu mã vé và số ghế và thông báo đặt thành công (nếu người dùng nhập thỏa mãn hết)
- Chức năng 3: hiển thị suất còn vé
- Chức năng 4: Thoát chương trình và thông báo "Tạm biệt!"
- Còn lại: Thông báo nhập lại 1-4 đến khi thỏa mãn

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2
- Tiêu chí 1 Giờ (giờ, phòng)
- Tiêu chí 2 Ghế trống (-ghế, giờ, phòng)
- Tiêu chí 3 Tên phim (tên phim, giờ)

So sánh: phần tử đầu khác nhau thì quyết định luôn, phần tử sau chỉ được xét khi các phần tử trước bằng nhau. Giờ dạng "HH:MM" có số 0 đứng đầu nên so chuỗi cho kết quả đúng như so giờ

Chạy tay tiêu chí 2:
Suất |	Ghế	| Giờ	| Phòng	 | Khóa |
| ----- | ----- | ------ | ------ | ------ |
| S01 | 42 | 19:30 | 3 | (-42, "19:30", 3) | 
| S02 | 120 | 09:15 | 1 | (-120, "09:15", 1) |
| S03 | 42 | 09:15 | 2 | (-42, "09:15", 2) |
| S04 | 0 | 21:50 | 1 | (0, "21:50", 1) |
| S05 | 80 | 14:00 | 2 | (-80, "14:00", 2) |
| S06 | 42 | 19:30 | 1 | (-42, "19:30", 1) |
## 4. Vì sao reverse=True sai
Nếu dùng khóa (ghế, giờ, phòng) với reverse=True, cả ba phần đều bị đảo, nên trong nhóm cùng 42 ghế giờ và phòng thành giảm dần

- Sai: S02, S05, S01, S06, S03, S04
- Đúng: S02, S05, S03, S06, S01, S04
## 5. Big-O, sorted và list.sort()
- sort_shows: thời gian O(n log n)
- sorted trả về list mới và giữ nguyên list gốc, nên lịch gốc vẫn theo thứ tự lên lịch
- list.sort() sắp xếp ngay trên list gốc và trả về None. Viết rows = shows.sort() thì rows là None, và lịch gốc cũng bị đổi thứ tự
- Vì đề yêu cầu không sửa lịch gốc, ta dùng sorted