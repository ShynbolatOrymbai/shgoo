package main

import (
	"fmt"
	"math"
)

func main() {
	var n int
	var x float64

	fmt.Print("Введите количество членов ряда n: ")
	fmt.Scan(&n)

	fmt.Print("Введите значение x: ")
	fmt.Scan(&x)

	sum := 0.0
	cosX := math.Cos(x)
	power := cosX

	fmt.Printf("Вычисление суммы ряда для x = %.1f\n", x)
	fmt.Printf("cos(%.1f) = %.6f\n", x, cosX)
	fmt.Println("------------------------------")

	for i := 1; i <= n; i++ {
		term := float64(i) * power
		sum += term
		power *= cosX

		fmt.Printf("Член %d: %d*cos%d(%.1f) = %.6f\n", i, i, i, x, term)
		fmt.Printf("Текущая сумма: %.6f\n", sum)
		fmt.Println("------------------------------")
	}

	fmt.Printf("\nИтоговая сумма %d членов ряда: %.6f\n", n, sum)
}
