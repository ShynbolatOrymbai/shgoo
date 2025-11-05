package main

import "fmt"

func main() {
	a := []int{1, -2, 3, -4, -5}
	b := []int{3, 4, 5, 6, 7}

	m := make(map[int]bool)
	for _, val := range a {
		m[val] = true
	}

	intersection := []int{}
	for _, val := range b {
		if m[val] {
			intersection = append(intersection, val)
		}
	}

	fmt.Println("a:", a)
	fmt.Println("b:", b)
	fmt.Println("Ортақ элементтер:", intersection)
}
