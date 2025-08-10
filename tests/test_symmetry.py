from quvio_svqlr.symmetry import x_parity_from_bitstring, postselect_counts_by_x_parity

def test_parity():
    assert x_parity_from_bitstring("00") == 1
    assert x_parity_from_bitstring("01") == -1
    kept, tot = postselect_counts_by_x_parity({"00":5,"01":4,"10":3,"11":2}, desired_parity=1)
    assert tot == 7  # 5 + 2
