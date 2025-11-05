package main

import "fmt"

func main() {
	var n, m int

	
	fmt.Print("Введите натуральное число n: ")
	fmt.Scan(&n)
	fmt.Print("Введите натуральное число m: ")
	fmt.Scan(&m)

	fmt.Printf("Числа меньшие %d, квадрат суммы цифр которых равен %d:\n", n, m)

	found := false 

	
	for i := 1; i < n; i++ {
		
		sum := 0
		num := i

		for num > 0 {
			digit := num % 10 
			sum += digit      
			num /= 10         
		}

		
		if sum*sum == m {
			fmt.Printf("%d (сумма цифр: %d, квадрат: %d)\n", i, sum, sum*sum)
			found = true
		}
	}

	-
	if !found {
		fmt.Println("Таких чисел не найдено")
	}
}
