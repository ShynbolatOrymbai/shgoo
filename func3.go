package main

import (
	"errors"
	"fmt"
)

func Divide(a, b float64) (float64, error) {
	if b == 0 {
		return 0, errors.New("қате: 0-ге бөлуге болмайды")
	}
	return a / b, nil
}

func main() {
	var x, y float64

	fmt.Print("Бірінші санды енгізіңіз: ")
	fmt.Scan(&x)
	fmt.Print("Екінші санды енгізіңіз: ")
	fmt.Scan(&y)

	result, err := Divide(x, y)

	if err != nil {
		fmt.Println(err)
	} else {
		fmt.Printf("Нәтиже: %.2f / %.2f = %.2f\n", x, y, result)
	}
}
