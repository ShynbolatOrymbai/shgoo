package main

import (
	"fmt"
)

func main() {

	grades := make(map[string]int)

	grades["Aknazar"] = 85
	grades["Shynbolat"] = 92
	grades["Nurai"] = 76
	grades["Zhansaya"] = 92

	maxGrade := 0
	for _, grade := range grades {
		if grade > maxGrade {
			maxGrade = grade
		}

	}

	sum := 0.0
	fmt.Println("Үздік студент(тер):")
	for name, grade := range grades {
		if grade == maxGrade {
			fmt.Printf("%s -> %d\n", name, grade)
		}
		sum += float64(grade)

	}
	avera := sum / 4.0
	fmt.Print(avera)
}
