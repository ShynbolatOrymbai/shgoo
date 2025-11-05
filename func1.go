package main

import "fmt"

func multiply(a int, b int) int {
	return a * b
}

func main() {
	var x, y int

	fmt.Print("Бірінші санды енгізіңіз: ")
	fmt.Scan(&x)

	fmt.Print("Екінші санды енгізіңіз: ")
	fmt.Scan(&y)

	result := multiply(x, y)
	fmt.Printf("Көбейтінді: %d * %d = %d\n", x, y, result)
}
