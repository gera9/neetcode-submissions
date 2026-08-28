func isValidSudoku(board [][]byte) bool {
  cols := map[int]map[byte]struct{}{}
	rows := map[int]map[byte]struct{}{}
	tmp := map[[2]int]map[byte]struct{}{}

	for i := range 9 {
		for j := range 9 {
			val := board[i][j]

			if val == '.' {
				continue
			}

			coordinatesSubbox := [2]int{i / 3, j / 3}

			if _, existsRows := rows[i]; !existsRows {
				rows[i] = map[byte]struct{}{}
			}
			if _, existsCols := cols[j]; !existsCols {
				cols[j] = map[byte]struct{}{}
			}
			if _, existsSubbox := tmp[coordinatesSubbox]; !existsSubbox {
				tmp[coordinatesSubbox] = map[byte]struct{}{}
			}

			_, existsInSubbox := tmp[coordinatesSubbox][val]
			_, existsInCols := cols[j][val]
			_, existsInRows := rows[i][val]

			if existsInSubbox || existsInRows || existsInCols {
				return false
			}

			tmp[coordinatesSubbox][val] = struct{}{}
			cols[j][val] = struct{}{}
			rows[i][val] = struct{}{}
		}
	}

	return true
}


