package main

import "fmt"

type Student struct {
	name  string
	score int
}

func deleteByIndex(students *[]Student, index int) {
	if index < 0 || index >= len(*students) {
		fmt.Println("Қате: мұндай индекс жоқ!")
		return
	}

	*students = append((*students)[:index], (*students)[index+1:]...)
}

func main() {

	students := []Student{
		{"Шынболат", 90},
		{"Акназар", 75},
		{"Нурай", 82},
		{"Данияр", 90},
	}

	fmt.Println("Бастапқы тізім:")
	for i, s := range students {
		fmt.Printf("%d) %s — %d балл\n", i, s.name, s.score)
	}

	deleteByIndex(&students, 2)

	fmt.Println("\nЖойғаннан кейінгі тізім:")
	for i, s := range students {
		fmt.Printf("%d) %s — %d балл\n", i, s.name, s.score)
	}
}
