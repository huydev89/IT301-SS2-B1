from uoc_luong import norm, halve, steps, ratio, fits


def test_norm():
    inputs = ("O(1)", " o(log N) ", "O(n)", "O( n log n )", "O(n²)", "O(n^3)", "O(2^n)")
    got = []
    for x in inputs:
        got.append(norm(x))
    expected = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)", None, None]
    if got != expected:
        return f"chuẩn hóa ra {got}"
    return None


def test_steps():
    inputs = ("O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)")
    got = []
    for c in inputs:
        got.append(steps(c, 1000000))
    if got != [1, 19, 1000000, 19000000, 1000000000000]:
        return f"1.000.000 ra {got}"
    if halve(8) != 3 or halve(1000) != 9 or halve(1) != 0:
        return "hàm halve sai"
    return None


def test_min():
    if steps("O(log n)", 1) != 1 or steps("O(n log n)", 1) != 1:
        return "ít nhất 1 bước khi n = 1"
    return None


def test_err():
    if steps("O(2^n)", 10) is not None or steps("O(n)", 0) is not None or steps("O(n)", -5) is not None:
        return "steps chưa trả về None khi không hợp lệ"
    if ratio("O(n^3)", 10, 100) is not None or ratio("O(n)", 0, 100) is not None:
        return "ratio chưa trả về None khi không hợp lệ"
    return None


def test_ratio():
    got = (
        ratio("O(n^2)", 1000, 10000),
        ratio("O(n)", 1000, 10000),
        ratio("o(log N)", 1000, 10000),
        ratio("O(1)", 5, 500000),
    )
    if got != (100.0, 10.0, 1.4, 1.0):
        return f"tỉ lệ tăng ra {got}"
    return None


def test_fits():
    if fits("O(n log n)", 2000000, 10000000, 7200) != "Kịp: cần khoảng 40000000 bước, khung giờ cho phép 72000000000 bước.":
        return "sai trường hợp Kịp"
    if fits("O(n²)", 2000000, 10000000, 7200) != "Không kịp: cần khoảng 4000000000000 bước, vượt 3928000000000 bước.":
        return "sai trường hợp Không kịp"
    if fits(" O(2^n) ", 50, 10000000, 7200) != "Không hỗ trợ độ phức tạp O(2^n).":
        return "sai trường hợp không hỗ trợ"
    if fits("O(n)", 0, 10000000, 7200) != "Số lượng dữ liệu phải lớn hơn 0.":
        return "sai trường hợp n <= 0"
    return None


CHECKS = [
    ("chuẩn hóa cách viết độ phức tạp", test_norm),
    ("ước lượng số bước với n = 1.000.000", test_steps),
    ("ít nhất 1 bước", test_min),
    ("độ phức tạp không hỗ trợ hoặc n không dương", test_err),
    ("tỉ lệ tăng khi n tăng", test_ratio),
    ("thông báo kịp / không kịp khung giờ", test_fits),
]


if __name__ == "__main__":
    passed = 0
    for name, check in CHECKS:
        try:
            err = check()
            if err is None:
                print("ĐẠT      |", name)
                passed += 1
            else:
                print("CHƯA ĐẠT |", name, "-", err)
        except NotImplementedError:
            print("CHƯA LÀM |", name)
        except Exception as error:
            print("LỖI      |", name, "-", type(error).__name__, error)
    print(f"Kết quả: {passed}/{len(CHECKS)} mục đạt")
