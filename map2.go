package main

import (
	"fmt"
	"strings"
)

func main() {
	text := "СалеМ,Менің есІмім ШЫНболат"
	lower := strings.ToLower(text)
	fmt.Println("Кіші әріппен:", lower)
	upper := strings.ToUpper(text)
	fmt.Println("Үлкен әріппен:", upper)
}
