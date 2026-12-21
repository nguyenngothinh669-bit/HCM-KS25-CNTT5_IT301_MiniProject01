# Phân tích và thiết kế VoltGo Station

- **Họ tên** Nguyễn Ngô Quốc Thịnh
- **Lớp** HCM-KS25-CNTT5
- **Tên kho GitHub theo đề** `HCM-KS25-CNTT5_IT301_MiniProject01`
- **Máy đo** Intel Core i7-1355U, Windows (build 26100), Python 3.12.9

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc | Thao tác chính và Big-O | Lý do chọn | Cách khác và chi phí |
|---|---|---|---|---|
| Hàng xe chờ | Hai LinkedQueue có `head`, `tail` | Xếp hoặc lấy đầu O(1), dò biển số O(n) | Mỗi nhóm giữ thứ tự xe đến | `list.pop(0)` dịch các phần tử còn lại |
| Luân phiên ưu tiên/thường | Hai hàng và bộ đếm từ 0 đến 3 | Gọi xe O(1) | Sau ba lượt ưu tiên, gọi một lượt thường nếu có xe đang chờ | Một hàng chung có thể phải quét để chọn nhóm xe |
| Xe rời hàng | Hai danh sách liên kết | Tìm O(n), nối lại liên kết O(1) khi biết node trước | Giữ thứ tự các xe còn lại | Dời phần tử trong mảng có thể tốn O(n) sau khi tìm |
| Lịch và thao tác hoàn tác/làm lại | List lịch và hai stack | Thao tác trên lịch O(n) xấu nhất, thao tác stack O(1) | Stack lấy thao tác gần nhất. Vị trí cũ giúp đặt lại xe đúng lượt | Chép toàn bộ lịch sau mỗi lần chỉnh tốn O(n) bộ nhớ mỗi lần |
| Năm xe vừa gọi | `deque(maxlen=5)` | Thêm và tự bỏ xe cũ nhất O(1) | Giới hạn tự động, hiển thị cũ trước | List cần tự theo dõi và cắt khi đủ năm xe |
| Tính tiền | Danh sách cặp giới hạn và đơn giá | O(b) thời gian, O(b) ngăn xếp với b bậc đã xét | Cùng một hàm tính được bảng giá thay thế | Ghi cứng ba bậc chỉ dùng được cho bảng mặc định |

## 2. Độ phức tạp của các thao tác chính

Với phần Nhóm A, bảng dưới đây mô tả thiết kế theo đề để đối chiếu khi tự cài đặt.

| Phương thức | Big-O xấu nhất | Lý do |
|---|---|---|
| `LinkedQueue.enqueue`, `dequeue`, `peek`, `size` | O(1) | Dùng đầu, cuối và bộ đếm phần tử |
| `LinkedQueue.roi_hang` | O(n) | Có thể phải dò đến cuối hàng |
| `LinkedStack.push`, `pop`, `peek`, `size`, `clear` | O(1) theo mô hình thao tác trên tham chiếu | Chỉ đọc hoặc cập nhật đỉnh và bộ đếm |
| `LichSac.dat_lich`, `LichSac.huy_lich` | O(n) | Dò biển số và có thể dịch phần tử khi hủy |
| `LichSac.hoan_tac` thao tác hủy | O(n) | Chèn vào đúng vị trí cũ có thể dịch phần tử |
| `LichSac.lam_lai` | O(n) | Làm lại thao tác hủy có thể dịch phần tử |
| `TramSac.xe_den`, `roi_hang` | O(n) thời gian, O(1) bộ nhớ phụ | Duyệt hai hàng có tổng cộng n xe |
| `TramSac.goi_xe`, `so_xe_cho` | O(1) | Chọn hàng rồi đọc đầu hàng hoặc bộ đếm |

## 3. Đo hiệu năng

Đã đo đầy đủ ba cấu trúc qua chức năng **10** trong `main.py` (dùng `timeit(number=1)`). Mỗi cấu trúc được tạo trước khi bấm giờ. Đơn vị là mili giây.

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---:|---:|---:|---:|
| 20.000 | 478,5 | 3,7 | 0,6 |
| 40.000 | 2.294,0 | 6,6 | 1,8 |
| 80.000 | 7.007,8 | 85,0 | 16,1 |

Khi n gấp đôi (20.000 → 40.000 → 80.000), `list.pop(0)` tăng ~4,8 lần rồi ~3,1 lần vì mỗi lần lấy đầu phải dịch toàn bộ phần tử còn lại nên tổng chi phí là $O(n^2)$. Ngược lại, `LinkedQueue.dequeue()` và `deque.popleft()` đều đạt $O(1)$ cho mỗi lần lấy đầu nên lấy cạn $n$ phần tử chỉ tốn $O(n)$ (nhanh hơn hàng trăm lần ở $n = 80.000$; `LinkedQueue` chậm hơn `deque` do chi phí đối tượng Python thuần so với C trong `collections.deque`). VoltGo dùng `LinkedQueue` cho hai hàng chờ theo đúng yêu cầu tự cài cấu trúc dữ liệu.

## 4. Phân tích mã do AI sinh

| Hàm | Quyết định | Big-O | Kết quả kiểm chứng |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | O(n) thời gian, O(1) bộ nhớ phụ | kWh 10, 20, 30, 40 cho tổng 100. Danh sách rỗng cho 0. |
| `ai_bo_phien_xong` | Sửa bằng `bo_phien_xong` | Bản gốc O(n²) xấu nhất, bản sửa O(n) | Bản gốc sửa list đầu vào và bỏ sót phiên thứ hai khi có hai phiên xong liền nhau. Bản sửa trả list mới và giữ thứ tự. |
| `ai_dem_luot` | Giữ | O(n²) thời gian xấu nhất, O(n) bộ nhớ | A, B, A, C, B cho A: 2, B: 2, C: 1 theo thứ tự xuất hiện. Mã phù hợp dữ liệu nhỏ và giới hạn tra cứu của đề. |

## 5. Kiểm thử đã chạy

Chạy từ `voltgo_station`.

| Lệnh hoặc ca thử | Mong đợi | Thực tế |
|---|---|---|
| `python -B -m pytest -q -p no:cacheprovider` | Toàn bộ test công khai (`test_cong_khai.py`, 9 test) và test tự viết (`test_cua_toi.py`, 13 test) đều đạt | **22 passed in 0.25s** (9/9 công khai, 13/13 tự viết đạt). |
| Chạy menu chức năng 10 (`10` rồi `0`) qua `python -B -X utf8 main.py` | In bảng 4 cột cho 20000, 40000, 80000 và thoát bằng `Tạm biệt!` | Đạt, mã thoát 0, ra đúng bảng số liệu ở Mục 3. |
| Điều phối với hàng giả lập, 5 xe ưu tiên và 2 xe thường | U1, U2, U3, T1, U4, U5, T2. Lịch sử giữ đúng 5 xe cuối | Đạt. Xác nhận thêm pin 19/20, 0/100, từ chối biển số sai, xe trùng, pin -1, 101, 19.5 và thao tác rời hàng. |
| Gọi `tien_sac` với 0, 10, 11, 30, 31, 35, 200 kWh | 0, 35.000, 39.000, 115.000, 119.500, 137.500, 880.000 đồng | Đạt cả 7 ca. Bảng `[(2, 100), (1, 200), (None, 300)]` với 5 kWh cho 1.000 đồng. |
| Lọc bốn phiên với trạng thái xong, xong, đang sạc, chờ | Lấy hai phiên cuối theo thứ tự, list đầu vào giữ bốn phiên | Đạt. Danh sách rỗng và danh sách toàn phiên xong đều trả list rỗng. |
