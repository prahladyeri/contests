package main

import "fmt"

func lengthOfLongestSubstring(s string) int {
	lastSeen := make(map[rune]int)
	start := 0
	best := 0
	idx := 0

	for _, r := range s {
		if prevIdx, ok := lastSeen[r]; ok && prevIdx >= start {
			start = prevIdx + 1
		}
		lastSeen[r] = idx
		if cur := idx - start + 1; cur > best {
			best = cur
		}
		idx++
	}

	return best
}

func main() {
	fmt.Println(lengthOfLongestSubstring("abcaaaa")) // 3
	fmt.Println(lengthOfLongestSubstring("bbbbb"))   // 1
	fmt.Println(lengthOfLongestSubstring("pwwkew"))  // 3
	fmt.Println(lengthOfLongestSubstring(""))        // 0
}