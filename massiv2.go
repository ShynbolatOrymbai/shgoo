package main

import "fmt"

func main() {

	arr := [6]int{10, 20, 30, 40, 50, 60}

	fmt.Println("Бастапқы массив:", arr)

	fmt.Print("Кері ретпен: ")
	for i := len(arr) - 1; i >= 0; i-- {
		fmt.Print(arr[i], " ")
	}
}
