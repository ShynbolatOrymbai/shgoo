package main

import (
	"fmt"
	"math"
)

func main() {
	xStart := 0.0
	xEnd := 2.0
	h := 0.25

	for x := xStart; x <= xEnd+1e-12; x += h {
		var f float64

		if x > 1 {
			sum := 0.0
			for k := 1; k <= 5; k++ {
				sum += math.Pow(x, float64(k))
			}
			f = 10 - sum
		} else {
			f = math.Exp(math.Cos(5*x + 3))
		}

		fmt.Printf("x = %4.2f \t f(x) = % .6f\n", x, f)
	}
}
