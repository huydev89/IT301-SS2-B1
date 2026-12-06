SUPPORTED = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)"]


def norm(c):
    s = ""
    for ch in c:
        if ch != " " and ch != "\t" and ch != "\n":
            s += ch
    if len(s) > 0 and s[0] == "o":
        s = "O" + s[1:]
    s = s.replace("N", "n")
    s = s.replace("²", "^2")

    if s == "O(1)":
        return "O(1)"
    elif s == "O(logn)":
        return "O(log n)"
    elif s == "O(n)":
        return "O(n)"
    elif s == "O(nlogn)":
        return "O(n log n)"
    elif s == "O(n^2)":
        return "O(n^2)"
    else:
        return None


def halve(n):
    cnt = 0
    while n > 1:
        n = n // 2
        cnt += 1
    return cnt


def steps(c, n):
    f = norm(c)
    if f is None or n <= 0:
        return None

    if f == "O(1)":
        kq = 1
    elif f == "O(log n)":
        kq = halve(n)
    elif f == "O(n)":
        kq = n
    elif f == "O(n log n)":
        kq = n * halve(n)
    else:
        kq = n * n

    if kq < 1:
        kq = 1
    return kq


def ratio(c, n1, n2):
    s1 = steps(c, n1)
    s2 = steps(c, n2)
    if s1 is None or s2 is None:
        return None
    return round(s2 / s1, 1)


def fits(c, n, sps, sec):
    if norm(c) is None:
        return f"Không hỗ trợ độ phức tạp {c.strip()}."
    if n <= 0:
        return "Số lượng dữ liệu phải lớn hơn 0."

    kq = steps(c, n)
    allow = sps * sec
    if kq <= allow:
        return f"Kịp: cần khoảng {kq} bước, khung giờ cho phép {allow} bước."
    return f"Không kịp: cần khoảng {kq} bước, vượt {kq - allow} bước."


if __name__ == "__main__":
    for c in SUPPORTED:
        print(f"{c:10s} n = 1.000.000:", steps(c, 1000000))
    print("Tăng khi n từ 1.000 lên 10.000, O(n^2):", ratio("O(n^2)", 1000, 10000))
    print("Tăng khi n từ 1.000 lên 10.000, O(log n):", ratio("o(log N)", 1000, 10000))
    print("O(n log n) với n = 1:", steps("O(n log n)", 1))
    print(fits("O(n log n)", 2000000, 10000000, 7200))
    print(fits("O(n²)", 2000000, 10000000, 7200))
    print(fits("O(2^n)", 50, 10000000, 7200))
    print(fits("O(n)", 0, 10000000, 7200))
