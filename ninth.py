def dec_to_bin(cislo):
    return bin(int(cislo))[2:]


def test_bin_to_dec():
    assert dec_to_bin("0") == "0"
    assert dec_to_bin(1) == "1"
    assert dec_to_bin("100") == "1100100"
    assert dec_to_bin(101) == "1100101"
    assert dec_to_bin(127) == "1111111"
    assert dec_to_bin("128") == "10000000"

    print(
        dec_to_bin("0"),
        dec_to_bin(1),
        dec_to_bin("100"),
        dec_to_bin(101),
        dec_to_bin(127),
        dec_to_bin("128")
    )


if __name__ == "__main__":
    test_bin_to_dec()