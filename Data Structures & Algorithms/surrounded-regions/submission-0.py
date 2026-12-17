from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:

        # visited = []
        # for _ in range(len(board)):
        #     visited.append([False] * len(board[0]))

        queue = deque()

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        # Start from edges
        for j in range(len(board[0])):
            addToQueue(board, queue, 0, j)
            addToQueue(board, queue, len(board) - 1, j)

        for i in range(1, len(board) - 1):
            addToQueue(board, queue, i, 0)
            addToQueue(board, queue, i, len(board[0]) - 1)

        # BFS - mark all regions connected to edges with "E"
        while len(queue) > 0:
            i, j = queue.popleft()

            for di, dj in directions:
                addToQueue(board, queue, i + di, j + dj)

        # Finish processing by converting "E" back to "O" and interior "O" to "X"
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == "O":
                    board[i][j] = "X"
                elif board[i][j] == "E":
                    board[i][j] = "O"


def addToQueue(board: List[List[str]], queue: deque, i: int, j: int) -> None:
    """
    Check if (i, j) are within board coordinates.
    If it has "O", turn it to "E" to mark it as visited and append it to the queue.
    """
    if (0 <= i < len(board)) and (0 <= j < len(board[0])) and board[i][j] == "O":
        board[i][j] = "E"
        queue.append((i, j))
