package main

import (
	"fmt"
	"time"
)

type Employee struct {
	lastName   string
	firstName  string
	middleName string
	position   string
	gender     string
	birthYear  int
	hireDate   string
}

func getAge(birthYear int) int {
	currentYear := time.Now().Year()
	return currentYear - birthYear
}

func isRetired(e Employee) bool {
	age := getAge(e.birthYear)
	if e.gender == "М" && age > 65 {
		return true
	}
	if e.gender == "Ж" && age > 60 {
		return true
	}
	return false
}

func main() {
	employees := []Employee{
		{"Орымбай", "Шынболат", "Қажымұратұлы", "Программист", "М", 1995, "2015-01-10"},
		{"Мурат", "Нурай", "Мураткызы", "Программист", "Ж", 1982, "2015-01-01"},
		{"Бакен", "Данияр", "Аманұлы", "Программист", "М", 1955, "2020-02-10"},
		{"Алибай", "Айдана", "Алибайкызы", "Программист", "Ж", 1958, "2015-02-05"},
	}

	countRetired := 0

	fmt.Println("Список сотрудников:")
	for _, e := range employees {
		fmt.Printf("%s %s %s, %s, пол: %s, год рождения: %d, дата приёма: %s\n",
			e.lastName, e.firstName, e.middleName, e.position, e.gender, e.birthYear, e.hireDate)
		if isRetired(e) {
			countRetired++
		}
	}

	fmt.Println("----------------------------------------------------")
	fmt.Printf("Количество сотрудников пенсионного возраста: %d\n", countRetired)
}
