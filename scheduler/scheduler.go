package scheduler

import (
	"context"
	"time"
)

// InferenceRequest represents the internal data structure for a request
type InferenceRequest struct {
	RequestID string
	Prompt    string
	Priority  int
	Deadline  time.Time
}

// InferenceResponse represents the result of an inference
type InferenceResponse struct {
	RequestID string
	Text      string
	Error     error
}

// Scheduler defines the core logic for request queuing and batching
type Scheduler interface {
	// Enqueue adds a request to the system and returns a channel for the response
	Enqueue(ctx context.Context, req InferenceRequest) (<-chan InferenceResponse, error)
	
	// DequeueBatch retrieves a batch of requests for the worker
	DequeueBatch(ctx context.Context, maxBatchSize int) []InferenceRequest
}
