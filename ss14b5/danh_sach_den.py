"""Kiểm tra tài khoản nhận tiền với danh sách cảnh báo lừa đảo của VietinBank."""
import timeit


def make_blacklist():
    """Có sẵn. Danh sách tài khoản cảnh báo mẫu (có số viết kèm dấu cách, dấu gạch)."""
    return ["1903 5566 7788", "0071000123456", "108-869-123-456", "19035566778899", "123456789", "9704 1234 5678"]


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def normalize_account(text):
    """Bỏ dấu cách, dấu gạch; hợp lệ khi gồm 9 đến 14 chữ số."""
    normalized = text.strip().replace(" ", "").replace("-", "")
    if not normalized.isdigit() or not 9 <= len(normalized) <= 14:
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")
    return normalized


def build_index(accounts):
    """Set các số tài khoản đã chuẩn hóa (tạo một lần, tra nhiều lần)."""
    return {normalize_account(account) for account in accounts}


def check_transfer(index, account_text, amount_text):
    """Dòng kết quả kiểm tra một giao dịch."""
    account = normalize_account(account_text)
    try:
        amount = int(amount_text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên") from None
    if amount < 10000:
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")
    if account in index:
        return f"CHẶN: tài khoản {account} nằm trong danh sách cảnh báo"
    return f"Cho phép chuyển {money(amount)}đ tới {account}"


def add_to_blacklist(index, account_text):
    """Thêm tài khoản cảnh báo; trả số đã chuẩn hóa."""
    account = normalize_account(account_text)
    if account in index:
        raise ValueError("Tài khoản đã có trong danh sách cảnh báo")
    index.add(account)
    return account


def screen_batch(index, batch_text):
    """Kiểm tra một lô số tài khoản cách nhau dấu phẩy; trả (số bị chặn, tổng số, list số bị chặn theo thứ tự)."""
    accounts = [normalize_account(item.strip()) for item in batch_text.split(",")]
    blocked = [account for account in accounts if account in index]
    return len(blocked), len(accounts), blocked


def bench(sizes, queries=2000):
    """Mỗi n: (n, ms tra queries lần bằng `in` trên list, ms tra bằng `in` trên set). Dữ liệu dựng ngoài phần tính giờ."""
    rows = []
    for n in sizes:
        accounts = [str(100000000 + i) for i in range(n)]
        values = accounts + ["99999999999999"]
        target = "99999999999999"
        list_ms = timeit.timeit(lambda: target in values, number=queries) * 1000
        indexed = set(values)
        set_ms = timeit.timeit(lambda: target in indexed, number=queries) * 1000
        rows.append((n, list_ms, set_ms))
    return rows
