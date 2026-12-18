"""Regression cases for the unrestricted area obstruction."""
from research.discovery.area_signature import cyclic_radicals, signature_gate
from research.discovery.preflight import angle_word, edge_squares, length_radical


def test_whole_sides_distinguish_unequal_lengths_with_same_radical():
    faces = [((90,0),(29,88),(-78,56),(-80,-58),(32,-97)),
             ((91,0),(59,73),(-22,95),(-90,43),(-93,-45),(-24,-103),(68,-85))]
    words = [angle_word(poly) for poly in faces]
    assert all(x < 0 and y > 0 for w in words for x,y in w)
    weights = [list(map(length_radical,edge_squares(p))) for p in faces]
    assert weights[1][4:6] == [(25,13),(26,13)]
    result = signature_gate(faces,words,set(),weights)
    assert result["dimension"] == 8 and result["excluded"]


def test_cycle_and_transient_vertices():
    # The only cyclic side has two right endpoints. A lone right corner
    # in the second word allows transitions but does not support a cycle.
    words = [(90,90,120,120,120),(90,110,110,110,120)]
    weights = [[(1,i) for i in row] for row in ((2,3,5,7,11),(13,17,19,23,29))]
    assert cyclic_radicals(words,{(90,90)},weights)=={2}


def test_sliding_rectangle_control():
    faces = [((0,0),(2,0),(2,3),(0,3)), ((0,0),(3,0),(3,5),(0,5))]
    weights = [list(map(length_radical,edge_squares(p))) for p in faces]
    result = signature_gate(faces,[(90,)*4]*2,{(90,90)},weights)
    assert result["dimension"] == 1 and not result["excluded"]
