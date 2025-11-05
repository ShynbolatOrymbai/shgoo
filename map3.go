package main

import (
	"fmt"
	"unicode"
)

func main() {
	text := "Shin 2 cty 2006 lf 8"
	sum := 0

	for _, ch := range text {
		if unicode.IsDigit(ch) {
			sum += int(ch - '0')
		}
	}

	fmt.Println("Жолдағы сандардың қосындысы:", sum)
}
