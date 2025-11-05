package main

import (
	"bufio"
	"fmt"
	"math"
	"os"
	"strconv"
	"strings"
)

func main() {
	reader := bufio.NewReader(os.Stdin)

	// Ввод n
	fmt.Print("Введите n (число, может быть целым или вещественным): ")
	nStr, _ := reader.ReadString('\n')
	nStr = strings.TrimSpace(nStr)
	n, err := strconv.ParseFloat(nStr, 64)
	if err != nil {
		fmt.Println("Ошибка: n должен быть числом.")
		return
	}

	// Ввод d
	fmt.Print("Введите d (диаметр, > 0): ")
	dStr, _ := reader.ReadString('\n')
	dStr = strings.TrimSpace(dStr)
	d, err := strconv.ParseFloat(dStr, 64)
	if err != nil {
		fmt.Println("Ошибка: d должен быть числом.")
		return
	}
	if d <= 0 {
		fmt.Println("Ошибка: d должен быть положительным.")
		return
	}

	// вычисляем lambda по формуле из задания
	lambda := 4.0 + 0.1*n

	// проверка подлогарифма: 2*lambda/(pi*d) > 0
	arg := 2.0 * lambda / (math.Pi * d)
	if arg <= 0 {
		fmt.Printf("Некорректные данные: аргумент логарифма = %g <= 0\n", arg)
		return
	}

	// p = 115 * (ln(arg) - 0.667)
	p := 115.0 * (math.Log(arg) - 0.667)

	// Вывод результатов
	fmt.Println()
	fmt.Printf("Введён n = %g, d = %g\n", n, d)
	fmt.Printf("Вычисленное λ = 4 + 0.1*n = %.6f\n", lambda)
	fmt.Printf("Аргумент логарифма 2λ/(π d) = %.6f\n", arg)
	fmt.Printf("Волновое сопротивление p = 115*(ln(2λ/(π d)) - 0.667) = %.6f\n", p)
}
