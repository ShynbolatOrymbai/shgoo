package main

import "fmt"

func main() {

	arr := [7]int{12, 45, 3, 67, 23, 89, 34}

	min := arr[0]

	for _, val := range arr {
		if val < min {
			min = val
		}
	}

	fmt.Println("Ең кіші элемент:", min)
}
