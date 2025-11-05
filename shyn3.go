package main

import (
	"fmt"
	"math"
)

func main() {
	x := 1.0
	z := 3.0
	y := 2.0
	c := 1.5

	G := (math.Tan(math.Pow(x, 4)-6) - math.Pow(math.Cos(z+math.Pow(x, 3)*y), 3*x)) / math.Pow(math.Cos(math.Pow(x, 3)*math.Pow(c, 2)), 2)

	fmt.Println(G)
}
