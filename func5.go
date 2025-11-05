package main

import "fmt"

func SafeDivision(a, b float64) (result float64) {

	defer func() {
		if r := recover(); r != nil {
			fmt.Println("Қате ұсталды:", r)
			result = 0
		}
	}()

	if b == 0 {
		panic("0-ге бөлуге болмайды!")
	}

	return a / b
}

func main() {
	var x, y float64

	fmt.Print("Бірінші санды енгізіңіз: ")
	fmt.Scan(&x)
	fmt.Print("Екінші санды енгізіңіз: ")
	fmt.Scan(&y)

	res := SafeDivision(x, y)
	fmt.Printf("Нәтиже: %.2f\n", res)
}
