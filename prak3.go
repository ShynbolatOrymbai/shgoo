package main

import (
	"fmt"
	"math"
)

func main() {

	b := 2.19

	var k float64
	fmt.Print("Введите k: ")
	fmt.Scan(&k)

	t := math.Pow(k, 2) + math.Sqrt(b)
	a := b + math.Pow(t, 2)*math.Exp(t)
	y := math.Pow(math.Cos(math.Pow(a, 3)+b), 4)

	fmt.Println("b =", b)
	fmt.Println("k =", k)
	fmt.Println("t =", t)
	fmt.Println("a =", a)
	fmt.Println("y =", y)
}
