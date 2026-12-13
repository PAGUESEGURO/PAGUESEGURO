"""Check every step, including the transition between cycles."""
import sys
import xml.etree.ElementTree as ET

from board import ROWS, START, calendar, moves, render, route


def check(cols, active):
    path = route(cols, active)
    assert path[0] == path[-1] == START
    assert set(active) <= {s[0] for s in path}
    for before, after in zip(path, path[1:]):
        assert after in moves(before, cols)
        assert len(set(after)) == len(START)
        assert all(0 <= x < cols and 0 <= y < ROWS for x, y in after)
    for i, state in enumerate(path[:-1]):
        for segment, position in enumerate(state):
            # Each segment is drawn using a delayed copy of the head's motion.
            assert path[(i-segment) % (len(path)-1)][0] == position
    svg = ET.fromstring(render(cols, active))
    assert len(svg.findall(".//{*}rect")) == cols*ROWS + len(START) + 1
    print(f"OK · {len(active)} dias ativos / {len(path)-1} passos")


if __name__ == "__main__":
    check(*calendar(sys.argv[1]))
    check(53, {})
    check(53, {(0, 0): 4, (52, 6): 2, (0, 6): 3, (52, 0): 1, (4, 3): 1})
    check(53, {(x,y): 4 for x in range(53) for y in range(7)})
