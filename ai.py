import heapq
from board import Cell, Board

class DuckAgent:
    def __init__(self, board: Board):
        self.board = board

    def heuristic(self, a: Cell, b: Cell):
        return abs(a[0]-b[0]) + abs(a[1]-b[1])

    def next_step(self):
        start = self.board.duck_pos
        edges = [
            (0,c) for c in range(self.board.cols)
        ] + [
            (self.board.rows-1,c) for c in range(self.board.cols)
        ]

        best = None
        for e in edges:
            path = self._a_star(start, e)
            if path and (best is None or len(path) < len(best)):
                best = path

        return best[1] if best and len(best) > 1 else None

    def _a_star(self, start, goal):
        heap = [(0, start)]
        came = {}
        cost = {start: 0}

        while heap:
            _, cur = heapq.heappop(heap)
            if cur == goal:
                path = [cur]
                while cur in came:
                    cur = came[cur]
                    path.append(cur)
                return path[::-1]

            for nb in self.board.get_neighbors(cur):
                if not self.board.is_walkable(nb):
                    continue
                ncost = cost[cur] + 1
                if nb not in cost or ncost < cost[nb]:
                    cost[nb] = ncost
                    heapq.heappush(heap, (ncost, nb))
                    came[nb] = cur
        return None
