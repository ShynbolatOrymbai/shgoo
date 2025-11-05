package main

import (
	"fmt"
	"math"
)

func main() {
	xStart := -math.Pi / 2
	xEnd := 2 * math.Pi
	h := 0.25

	for x := xStart; x <= xEnd+1e-12; x += h {
		var y float64

		if x > 4.5 {
			y = 3 * x * x
		} else if x >= 1 && x <= 4.5 {
			y = math.Exp(-x)
		} else { // x < 1
			y = -math.Pow(math.Cos(2*x), 2)
		}

		fmt.Printf("x = %8.4f \t y = % .6f\n", x, y)
	}
}
