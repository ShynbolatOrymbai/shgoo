package main

import (
	"fmt"
)

func main() {
	var arr [5]int
	sum := 0

	fmt.Println("5 элемент енгізіңіз:")
	for i := 0; i < 5; i++ {
		fmt.Scan(&arr[i])
		sum += arr[i]
	}

	fmt.Println("Элементтердің қосындысы =", sum)
}
