package main

import (
	"fmt"
	"math"
)

func main() {
	var k int
	fmt.Print("Enter k: ")
	fmt.Scan(&k)

	if k < 3 {
		fmt.Println("k должно быть не меньше 3")
		return
	}

	Z := 1.0
	for n := 3; n <= k; n++ {

		a := math.Abs(float64(n - 9))

		x := float64(n+2) * a
		y := float64(n + 3)

		Z *= x / y

		fmt.Printf("n=%d: (%d*%.1f)/%d = %.6f\n",
			n, n+2, a, n+3, x/y)
	}

	fmt.Printf("\nZ = %.6f\n", Z)
}
