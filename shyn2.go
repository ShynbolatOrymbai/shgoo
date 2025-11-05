package main

import (
	"fmt"
	"math"
)

func main() {
	y := 3.0
	v := 3.0

	W := (0.004*v + math.Exp(2*y)) / (y / math.Exp(2))

	fmt.Println(W)
}
