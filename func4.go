package main

import "fmt"

func RemoveDuplicates(slice []int) []int {
	uniqueMap := make(map[int]bool)
	var result []int

	for _, value := range slice {
		if !uniqueMap[value] {
			uniqueMap[value] = true
			result = append(result, value)
		}
	}

	return result
}

func main() {

	numbers := []int{2, 4, 2, 7, 4, 9, 7, 10, 2}

	fmt.Println("Бастапқы тізім:", numbers)

	unique := RemoveDuplicates(numbers)

	fmt.Println("Қайталанусыз тізім:", unique)
}
