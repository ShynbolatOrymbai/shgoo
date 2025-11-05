package main

import (
	"fmt"
	"math"
)

func main() {

	arr := []int{0, 1, 0, 1, 1, 0, 1}

	var D int
	fmt.Print("D енгізіңіз (0 немесе 1): ")
	fmt.Scan(&D)

	maxDist := -1
	element := -1
	index := -1

	for i, val := range arr {
		dist := int(math.Abs(float64(val - D)))
		if dist > maxDist {
			maxDist = dist
			element = val
			index = i
		}
	}

	fmt.Println("Массив:", arr)
	fmt.Println("Берілген D =", D)
	fmt.Printf("Ең алыс элемент: %d (индекс %d)\n", element, index)
}
