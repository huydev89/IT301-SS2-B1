# Phân tích và thiết kế

## 1. Input / Output

- `norm(c)`: vào `str`, ra `str` trong `SUPPORTED`. Dư dấu cách, `o`, `N`, `²` -> dạng chuẩn; không hỗ trợ -> `None`.
- `steps(c, n)`: vào `str`, `int`, ra `int`. `n=1` -> `1`; `n<=0` hoặc sai `c` -> `None`.
- `ratio(c, n1, n2)`: vào `str`, `int`, `int`, ra `float` (1 số lẻ). Một trong hai lỗi -> `None`.
- `fits(c, n, sps, sec)`: vào `str`, `int`, `int`, `int`, ra `"Kịp: ..."` hoặc `"Không kịp: ..."`. Sai `c` -> `"Không hỗ trợ..."`; `n<=0` -> `"Số lượng..."`.

## 2. Các bước chuẩn hóa

1. Bỏ dấu cách.
2. Đổi `"o"` đầu thành `"O"`.
3. Đổi `"N"` -> `"n"`, `"²"` -> `"^2"`.
4. Trả về dạng chuẩn hoặc `None`.

Ví dụ:
- `" o(log N) "` -> `"o(logN)"` -> `"O(logN)"` -> `"O(logn)"` -> `"O(log n)"`
- `"O( n log n )"` -> `"O(nlogn)"` -> `"O(nlogn)"` -> `"O(nlogn)"` -> `"O(n log n)"`
- `"O(n²)"` -> `"O(n²)"` -> `"O(n²)"` -> `"O(n^2)"` -> `"O(n^2)"`

## 3. Mã giả của steps; vì sao dùng halve

```text
steps(c, n):
    f = norm(c)
    nếu f == None hoặc n <= 0: trả về None
    tính kq theo f (dùng halve(n) cho log n)
    nếu kq < 1: kq = 1
    trả về kq
```

Dùng `halve` để tính số nguyên, không sai số thực và không viết lại vòng lặp.

## 4. ratio của O(n) và O(log n)

- `O(n)`: số bước là `n` nên tỉ lệ bằng `n2 / n1`.
- `O(log n)`: `n` tăng nhiều nhưng số lần chia đôi tăng ít nên tỉ lệ gần `1`.

## 5. Độ phức tạp

- `halve`: `O(log n)` do chia đôi `n` đến khi còn `<= 1`.
- `steps`: `O(1)` hoặc `O(log n)` do tính trực tiếp hoặc gọi `halve` 1 lần.

`O(n^2)` với `n = 2.000.000` chạy ngay vì chỉ nhân `n * n`, không lặp.
