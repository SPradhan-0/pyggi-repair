import time
import pytest
from calc import calc

def test_add():
    assert calc("add", 2, 3) == 5

def test_sub():
    assert calc("sub", 5, 2) == 3

def test_mul():
    assert calc("mul", 4, 3) == 12

def test_div():
    assert calc("div", 10, 2) == 5
    assert calc("div", 10, 0) == None

@pytest.fixture(scope="session", autouse=True)
def starter(request):
    start_time = time.time()
    def finalizer():
        print("runtime: {}".format(str(time.time() - start_time)))
    request.addfinalizer(finalizer)
