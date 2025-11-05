package main

import "fmt"

func main() {

	matrix := [5][5]int{
		{1, 2, 3, 4, 5},
		{6, 7, 8, 9, 10},
		{11, 12, 13, 14, 15},
		{16, 17, 18, 19, 20},
		{21, 22, 23, 24, 25},
	}

	fmt.Println("Бастапқы матрица:")
	for _, row := range matrix {
		fmt.Println(row)
	}

	matrix[3], matrix[4] = matrix[4], matrix[3]

	fmt.Println("\nАуыстырғаннан кейінгі матрица:")
	for _, row := range matrix {
		fmt.Println(row)
	}
}
