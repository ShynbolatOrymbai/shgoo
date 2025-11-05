package main

import (
	"fmt"
	"sort"
)

func main() {

	s := []int{5, 2, 8, 2, 3, 5, 1, 8, 4}

	fmt.Println("Бастапқы тілім:", s)

	sort.Ints(s)
	fmt.Println("Сұрыпталған:", s)

	unique := []int{}
	for i, val := range s {
		if i == 0 || val != s[i-1] {
			unique = append(unique, val)
		}
	}

	fmt.Println("Қайталанбайтын элементтер:", unique)
}
