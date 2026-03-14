from library_system.member import Member


def test_member_creation():
    member = Member("Kavya Reddy", "MEM001")

    assert member.name == "Kavya Reddy"
    assert member.member_id == "MEM001"
    assert member.borrowed_books == []


def test_member_borrow_book():
    member = Member("Rahul Sharma", "MEM002")

    result = member.borrow_book("101")

    assert result == True
    assert "101" in member.borrowed_books


def test_member_return_book():
    member = Member("Priya Iyer", "MEM003")

    member.borrow_book("102")
    member.return_book("102")

    assert "102" not in member.borrowed_books