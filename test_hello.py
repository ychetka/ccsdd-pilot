from hello import greet


def test_default():
    assert greet() == "hello, contour!"


def test_named():
    assert greet("beta") == "hello, beta!"


def test_punctuation():
    assert greet("beta", ".") == "hello, beta."


def test_shout():
    assert greet("beta", shout=True) == "HELLO, BETA!"
