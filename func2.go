package main

import "fmt"

func SumDigits(num int) int {
	sum := 0
	if num < 0 {
		num = -num
	}
	for num > 0 {
		digit := num % 10
		sum += digit
		num /= 10
	}
	return sum
}

func main() {
	var n int
	fmt.Print("Сан енгізіңіз: ")
	fmt.Scan(&n)

	result := SumDigits(n)
	fmt.Printf("Цифрлар қосындысы: %d\n", result)
}
