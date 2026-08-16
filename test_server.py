from server import ITEMS

def test_catalog():
    assert ITEMS == ["Queued", "Active", "Complete"]
    assert len(ITEMS) == 3

if __name__ == '__main__':
    test_catalog()
    print('test passed')
