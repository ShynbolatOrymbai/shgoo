package main

import "fmt"

func main() {
	s := []int{1, -2, 3, -4, -5}

	t, s := -1, -1
	for i, val := range s {
		if val < 0 {
			if t == -1 {
				t = i
			} else {
				s = i
				break
			}
		}
	}

	if t != -1 && s != -1 && s-t > 1 {
		fmt.Println("Теріс сандардың арасындағы сан:", s[t+1:s])
	} else {
		fmt.Println("Арасында сан жоқ!")
	}
}
