package main

import (
	"fmt"
	"math"
)

func main() {
	const n = 17
	var arr [n]int

	fmt.Println("17 элемент енгізіңіз:")
	for i := 0; i < n; i++ {
		fmt.Scan(&arr[i])
	}

	sumPos := 0
	countPos := 0
	for _, val := range arr {
		if val > 0 {
			sumPos += val
			countPos++
		}
	}

	if countPos == 0 {
		fmt.Println("Позитив элементтер жоқ!")
		return
	}

	avgPos := float64(sumPos) / float64(countPos)
	fmt.Println("Позитив элементтердің орташа арифметикалық мәні:", avgPos)

	sum := 0
	count := 0
	for _, val := range arr {
		if math.Abs(float64(val)) > avgPos {
			sum += val
			count++
		}
	}

	fmt.Println("Шартқа сай элементтердің саны:", count)
	fmt.Println("Шартқа сай элементтердің қосындысы:", sum)
}
