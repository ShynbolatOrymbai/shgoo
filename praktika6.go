package main

import (
	"fmt"
)

func main() {
	var n int
	fmt.Print("Введите число в десятичной системе: ")
	fmt.Scan(&n)

	if n == 0 {
		fmt.Println("Восьмеричное представление: 0")
		return
	}

	var digits [32]int
	i := 0
	num := n

	for num > 0 {
		digits[i] = num % 8
		num = num / 8
		i++
	}

	fmt.Printf("Число %d в восьмеричной системе: ", n)
	for j := i - 1; j >= 0; j-- {
		fmt.Print(digits[j])
	}
	fmt.Println()
}
