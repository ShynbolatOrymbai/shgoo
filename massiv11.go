package main

import "fmt"

func main() {
	arr := []int{5, 7, 2, 9, 4, 6, 8}

	sumEvenIdx := 0
	sumOddIdx := 0

	for i, val := range arr {
		if i%2 == 0 {
			sumEvenIdx += val
		} else {
			sumOddIdx += val
		}
	}

	fmt.Println("Жұп индекстер қосындысы:", sumEvenIdx)
	fmt.Println("Тақ индекстер қосындысы:", sumOddIdx)

	if sumOddIdx != 0 {
		fmt.Println("Қалдық:", sumEvenIdx%sumOddIdx)
	} else {
		fmt.Println("Тақ индекстер қосындысы 0-ге тең, бөлу мүмкін емес!")
	}
}
