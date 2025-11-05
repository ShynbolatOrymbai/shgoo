package main

import (
	"fmt"
	"math"
)

func main() {
	y := 2.0
	h := 2.0

	T := math.Exp(y+h) + math.Sqrt(math.Abs(6.4*y))

	fmt.Println(T)
}
