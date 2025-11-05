package main

import (
	"fmt"
)

func main() {
	// Студенттердің бағалары
	grades := map[string]int{
		"Nurai":     85,
		"Shynbolat": 92,
		"Batyr":     90,
		"Danyar":    76,
		"Aknazar":   95,
	}

	X := 90

	fmt.Printf("Бағасы %d-тен үлкен студенттер:\n", X)
	for name, grade := range grades {
		if grade >= X {
			fmt.Printf("%s -> %d\n", name, grade)
		}
	}
}
