package main

import "fmt"

func main() {
	matrix := [3][3]int{
		{1, 2, 3},
		{51, 61, 71},
		{99, 100, 101},
	}

	fmt.Println("Бастапқы матрица:")
	for _, row := range matrix {
		fmt.Println(row)
	}

	fmt.Println("Жолдарды кері ретпен шығару:")
	for i := len(matrix) - 1; i >= 0; i-- {
		fmt.Println(matrix[i])
	}
}
