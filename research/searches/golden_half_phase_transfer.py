"""Exact two-hexagon transfer gate for the half-phase golden flux."""
import golden_hexagon_transfer as transfer
from golden_stripe_hexagons import bit, carry, p


def k(i, j):
    return (p(2 * i * (j + p(j))) + 1) // 2


def f(i, j):
    return 2 + p(i) * (1 + bit(j)) - k(i, j + 1) + k(i, j)


def g(i, j):
    return 1 - j + k(i + 1, j) - k(i, j)


def symbol(i, j):
    a, b = bit(i), bit(j)
    west, east = f(i, j), f(i + 1, j)
    south, north = g(i, j), g(i, j + 1)
    incoming, outgoing = carry(i, j), carry(i + 1, j + 1)
    assert west in (0, 1, 2) and east in (0, 1, 2)
    assert south in (0, 1) and north in (0, 1)
    assert outgoing - incoming == b - a
    assert east - west + north - south == a * b + a - 1
    return a, b, west, east, south, north, incoming, outgoing


if __name__ == "__main__":
    transfer.symbol = symbol
    transfer.check(32)
