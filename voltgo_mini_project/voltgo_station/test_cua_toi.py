from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong():
    q = LinkedQueue()
    for method in (q.peek, q.dequeue):
        try:
            method()
        except IndexError as error:
            assert str(error) == "hàng đợi rỗng"
        else:
            assert False, "Thiếu IndexError"
    assert q.roi_hang("A") is False
    assert q.size() == 0


def test_queue_lay_het_roi_them():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.head is q.tail
    q.enqueue("B")
    assert q.peek() == "A"
    assert q.size() == 2
    assert q.dequeue() == "A"
    assert q.size() == 1
    assert q.dequeue() == "B"
    assert q.head is None and q.tail is None
    assert q.size() == 0
    q.enqueue("C")
    assert q.to_list() == ["C"]
    assert q.head is q.tail


def test_queue_xoa_dau_cuoi_va_duy_nhat():
    q = LinkedQueue()
    for value in [1, 2, 3]:
        q.enqueue(value)
    assert q.roi_hang(1) is True
    assert q.peek() == 2 and q.size() == 2
    assert q.roi_hang(3) is True
    assert q.head is q.tail and q.size() == 1
    q.enqueue(4)
    assert q.to_list() == [2, 4]
    assert q.dequeue() == 2
    assert q.roi_hang(4) is True
    assert q.head is None and q.tail is None
    assert q.size() == 0


def test_queue_xoa_giua_co_gia_tri_trung():
    q = LinkedQueue()
    for value in [1, 2, 3, 2]:
        q.enqueue(value)
    assert q.roi_hang(2) is True
    assert q.roi_hang(9) is False
    assert q.to_list() == [1, 3, 2]
    assert q.size() == 3
    assert q.tail.value == 2 and q.tail.next is None


def test_stack_rong():
    stack = LinkedStack()
    for method in (stack.pop, stack.peek):
        try:
            method()
        except IndexError as error:
            assert str(error) == "ngăn xếp rỗng"
        else:
            assert False, "Thiếu IndexError"
    assert stack.size() == 0


def test_stack_lifo():
    stack = LinkedStack()
    stack.push(10)
    stack.push(20)
    assert stack.peek() == 20
    assert stack.size() == 2
    assert stack.pop() == 20
    assert stack.size() == 1
    assert stack.pop() == 10
    assert stack.is_empty() and stack.size() == 0


def test_stack_clear_roi_dung_lai():
    stack = LinkedStack()
    stack.push(1)
    stack.push(2)
    stack.clear()
    assert stack.head is None and stack.size() == 0
    stack.clear()
    stack.push(3)
    assert stack.size() == 1 and stack.pop() == 3


def test_lich_rong():
    lich = LichSac()
    assert lich.huy_lich("A") is False
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.ds_lich == []


def test_lich_huy_giua_va_khoi_phuc():
    lich = LichSac()
    for xe in ["A", "B", "C"]:
        lich.dat_lich(xe)
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]


def test_lich_lam_lai_nhieu_lan():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == []
    assert lich.lam_lai() == "A"
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]
    assert lich.lam_lai() is None


def test_dat_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.hoan_tac()
    lich.dat_lich("B")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["B"]


def test_huy_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.hoan_tac()
    assert lich.huy_lich("A") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []


def test_thao_tac_that_bai_giu_lich_su():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.hoan_tac()
    try:
        lich.dat_lich("A")
    except ValueError as error:
        assert str(error) == "Xe đã có lịch sạc"
    else:
        assert False, "Thiếu ValueError khi đặt trùng"
    assert lich.huy_lich("C") is False
    assert lich.ds_lich == ["A"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]
    assert lich.hoan_tac() == "B"
    assert lich.hoan_tac() == "A"
    assert lich.hoan_tac() is None
