def bin_to_dec(binarni_cislo):
  
    return int(str(binarni_cislo), 2)


def test_bin_to_dec():
    assert bin_to_dec("0") == 0
    assert bin_to_dec(1) == 1
    assert bin_to_dec("100") == 4
    assert bin_to_dec(101) == 5
    assert bin_to_dec("010101") == 21
    assert bin_to_dec(10000000) == 128


    print(bin_to_dec("0"), bin_to_dec(1), bin_to_dec("100"),
          bin_to_dec(101), bin_to_dec("010101"), bin_to_dec(10000000))


if __name__ == "__main__":
    test_bin_to_dec()