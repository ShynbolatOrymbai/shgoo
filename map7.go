package main

import (
	"fmt"
)

func mayPanic(divider int) {
	defer func() {
		
		if r := recover(); r != nil {
			fmt.Println("Қате ұсталды:", r)
		}
	}()

	fmt.Println("Бөлгіш:", divider)
	result := 10 / divider 
	fmt.Println("Нәтиже:", result)
}

func main() {
	fmt.Println("Бағдарлама басталды")

	mayPanic(2) 
	mayPanic(0) 	`	`
	mayPanic(5) 

	fmt.Println("Бағдарлама бітті")
}
