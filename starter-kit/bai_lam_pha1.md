# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Lương Trọng Đạt
- **Lớp:** CNTT3
- **Link repository:** https://github.com/luongtrongdat/HN_KS25_CNTT3_CSDL_GT_HN01
- **Hệ điều hành (Windows/macOS):**
- **Phiên bản Python (gõ `python --version`):**

## 4.1. Phân tích độ phức tạp


| Hàm         | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                              |
| ------------ | --------------------------------------- | ------------------------------------------------------------------------------- |
| tim_don_giat | O(n)                                    | Phải duyệt hết các tất cả nếu giá trị cần tìm ở cuối mảng         |
| loc_trung    | O(n^2)                                  | Phải duyệt qua toàn bộ để tìm kiếm giá trị trùng ở cuối danh sách |
| goi_het      | O(n)                                    | Phải duyệt toàn bộ các phần tử trong danh sách                          |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X]  enqueue
- [X]  dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X]  size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [X]  huy_nhan
- [X]  hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [X]  hoan_tac đẩy thao tác vào _lam_lai
- [X]  lam_lai
- [X]  dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
if len(ma) == 1:
        return True

```

### b) Tên lỗi Python báo

```text
IndexError

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
