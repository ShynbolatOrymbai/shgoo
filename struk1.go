package main

import (
	"fmt"
)

type Student struct {
	lastName    string
	group       string
	birthYear   int
	physics     float64
	math        float64
	informatics float64
}

func main() {
	students := []Student{
		{"Орымбай", "IS-23A", 2006, 90, 95, 40},
		{"Дуйсен", "IS-23A", 2006, 85, 95, 20},
		{"Мурат", "IS-23A", 2005, 95, 85, 90},
		{"Рахметов", "IS-23A", 2006, 85, 90, 95},
	}

	var sumPhysics float64
	for _, s := range students {
		sumPhysics += s.physics
	}
	avgPhysics := sumPhysics / float64(len(students))

	var sumInformatics float64
	for _, s := range students {
		sumInformatics += s.informatics
	}
	avgInformatics := sumInformatics / float64(len(students))

	fmt.Printf("Средний балл по информатика: %.2f\n", avgInformatics)
	fmt.Printf("Средний балл по физике: %.2f\n", avgPhysics)
	fmt.Println("--------------------------------------------------")
	fmt.Println("Фамилия\t\tГод рождения\tОценка по информатике")

	for _, s := range students {
		fmt.Printf("%-10s\t%d\t\t%.1f\n", s.lastName, s.birthYear, s.informatics)
	}
}
