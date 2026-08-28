class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        columns, rows, s = {}, {}, {}
        def isdigit(num): return num >= 0 and num <= 9

        for i, row in enumerate(board):
            # Check rows individually
            rows[i] = rows.get(i, set())
            for e in row:
                if e in rows[i]:
                    if e == '.':
                        continue
                    return False
                rows[i].add(e)

            for j, column in enumerate(row):
                if column == '.':
                    continue

                if not isdigit(int(column)):
                    return False

                # Check columns individually
                columns[j] = columns.get(j, set())
                if column in columns[j]:
                    return False
                columns[j].add(column)

                # Check sub-boxes
                coordinate = tuple([j//3, i//3])
                s[coordinate] = s.get(coordinate, set())

                if column in s[coordinate]:
                    return False

                s[coordinate].add(column)

        return True