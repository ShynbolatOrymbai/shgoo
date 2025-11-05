package main

import "fmt"

func main() {
	matrix := [3][4]int{
		{5, 12, 7, 9},
		{3, 25, 18, 6},
		{14, 8, 30, 11},
	}

	max := matrix[0][0]
	maxRow, maxCol := 0, 0

	for i := 0; i < len(matrix); i++ {
		for j := 0; j < len(matrix[i]); j++ {
			if matrix[i][j] > max {
				max = matrix[i][j]
				maxRow, maxCol = i, j
			}
		}
	}

	fmt.Println("Ең үлкен элемент:", max)
	fmt.Printf("Оның орны (индексі): жол = %d, баған = %d\n", maxRow, maxCol)
}
