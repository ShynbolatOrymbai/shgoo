package main

import (
	"fmt"
)

func main() {
	grades := make(map[string]int)

	grades["Aknazar"] = 85
	grades["Shynbolat"] = 92
	grades["Nurai"] = 76
	grades["Zhansaya"] = 89

	fmt.Println("Бастапқы бағалар:")
	for name, grade := range grades {
		fmt.Printf("%s -> %d\n", name, grade)
	}
	grades["Danyar"] = 85

	fmt.Println("\nЖаңа студент қосылғаннан кейінгі бағалар:")
	for name, grade := range grades {
		fmt.Printf("%s -> %d\n", name, grade)
	}
}
