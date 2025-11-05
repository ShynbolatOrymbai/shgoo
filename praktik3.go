package main

import (
	"fmt"
	"math"
)

func main() {
	// Координаттарды енгізу
	var x1, y1, x2, y2, x3, y3 float64
	fmt.Print("x1, y1 енгіз: ")
	fmt.Scan(&x1, &y1)
	fmt.Print("x2, y2 енгіз: ")
	fmt.Scan(&x2, &y2)
	fmt.Print("x3, y3 енгіз: ")
	fmt.Scan(&x3, &y3)

	// Қабырғаларды табу
	a := math.Sqrt(math.Pow(x2-x1, 2) + math.Pow(y2-y1, 2))
	b := math.Sqrt(math.Pow(x3-x2, 2) + math.Pow(y3-y2, 2))
	c := math.Sqrt(math.Pow(x1-x3, 2) + math.Pow(y1-y3, 2))

	// Жарты периметр
	p := (a + b + c) / 2

	// Герон формуласы бойынша аудан
	S := math.Sqrt(p * (p - a) * (p - b) * (p - c))

	// Нәтижелерді шығару
	fmt.Println("a =", a)
	fmt.Println("b =", b)
	fmt.Println("c =", c)
	fmt.Println("p =", p)
	fmt.Println("Үшбұрыштың ауданы S =", S)
}
