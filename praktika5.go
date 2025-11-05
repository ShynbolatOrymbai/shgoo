package main

import (
	"fmt"
	"strings"
)

func main() {
	fmt.Println("Числа от 1 до 1000, возведенные в куб:")
	fmt.Println("(каждый третий десяток каждой второй сотни)")
	fmt.Println(strings.Repeat("-", 50))

	for number := 1; number <= 1000; number++ {

		century := (number-1)/100 + 1
		if century%2 == 0 {

			decadeInCentury := ((number-1)%100)/10 + 1

			if decadeInCentury%3 == 0 {
				cube := number * number * number
				fmt.Printf("Число %d (сотня %d, десяток %d) → %d³ = %d\n",
					number, century, decadeInCentury, number, cube)
			}
		}
	}
}
