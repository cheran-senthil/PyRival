from pyrival.misc.bit_hacks import gray_code, gray_index


def test_gray_code():
    for i in range(1000):
        assert gray_index(gray_code(i)) == i
        assert bin(gray_code(i) ^ gray_code(i + 1)).count("1") == 1