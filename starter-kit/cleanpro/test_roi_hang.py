
"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.

Chạy: python -m pytest -q test_roi_hang.py
"""

from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()

    q.enqueue("DG-111")
    q.enqueue("DG-222")
    q.enqueue("DG-333")

    # Xóa đơn giặt cuối hàng
    assert q.roi_hang("DG-333") is True

    # Kiểm tra dữ liệu sau khi xóa
    assert q.to_list() == ["DG-111", "DG-222"]
    assert q.size() == 2
    assert q.tail.value == "DG-222"

    # Kiểm tra có thể thêm phần tử mới sau khi xóa tail
    q.enqueue("DG-444")

    assert q.to_list() == ["DG-111", "DG-222", "DG-444"]
    assert q.tail.value == "DG-444"


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()

    q.enqueue("DG-111")
    q.enqueue("DG-222")
    q.enqueue("DG-333")

    # Xóa đơn giặt đầu hàng
    assert q.roi_hang("DG-111") is True

    # Kiểm tra dữ liệu sau khi xóa
    assert q.to_list() == ["DG-222", "DG-333"]
    assert q.size() == 2
    assert q.head.value == "DG-222"
