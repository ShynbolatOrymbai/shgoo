package main

import (
	"fmt"
	"sort"
)

// Map кілттері бойынша сұрыптау
func SortMapByKeys(data map[int]string) []int {
	keys := make([]int, 0, len(data))

	// Барлық кілттерді жинау
	for k := range data {
		keys = append(keys, k)
	}

	// Кілттерді өсу ретімен сұрыптау (анонимді функция арқылы)
	sort.Slice(keys, func(i, j int) bool {
		return keys[i] < keys[j]
	})

	return keys
}

func main() {
	// Map құрамыз (кілт — int, мән — string)
	numbers := map[int]string{
		42: "Қырық екі",
		5:  "Бес",
		19: "Он тоғыз",
		8:  "Сегіз",
		33: "Отыз үш",
		1:  "Бір",
	}

	fmt.Println("Бастапқы map:")
	for k, v := range numbers {
		fmt.Printf("%d: %s\n", k, v)
	}

	// Кілттерді сұрыптау
	sortedKeys := SortMapByKeys(numbers)

	fmt.Println("\nКілт бойынша сұрыпталған map:")
	for _, k := range sortedKeys {
		fmt.Printf("%d: %s\n", k, numbers[k])
	}
}
