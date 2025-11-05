package main

import (
	"fmt"
	"unicode"
)

func main() {
	text := "ШыНБолат ОРЫМбай."

	fmt.Println("Мәтіндегі барлық бас әріптер:")
	for _, ch := range text {
		if unicode.IsUpper(ch) {
			fmt.Printf("%c ", ch)
		}
	}
	fmt.Println()
}
