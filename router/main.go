package main

import (
	"fmt"
	"net/http"
)

func main() {
	fmt.Println("Starting Router on :8080...")
	
	// HTTP Handlers will be added here in Week 2
	http.HandleFunc("/v1/chat/completions", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintf(w, "Inference API - Skeleton")
	})

	if err := http.ListenAndServe(":8080", nil); err != nil {
		panic(err)
	}
}
