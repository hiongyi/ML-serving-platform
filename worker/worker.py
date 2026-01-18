import asyncio
import time
from typing import List

class InferenceRequest:
    def __init__(self, request_id: str, prompt: str, priority: int, deadline_ms: int):
        self.request_id = request_id
        self.prompt = prompt
        self.priority = priority
        self.deadline_ms = deadline_ms

class InferenceResponse:
    def __init__(self, request_id: str, text: str, error: str = ""):
        self.request_id = request_id
        self.text = text
        self.error = error

class ModelWorker:
    def __init__(self, model_name: str):
        self.model_name = model_name

    async def infer(self, batch: List[InferenceRequest]) -> List[InferenceResponse]:
        """
        Mock inference logic. 
        In Week 4, this will be replaced with real/mock model calls.
        """
        print(f"Processing batch of size {len(batch)}")
        
        # Simulate processing time
        await asyncio.sleep(0.1) 
        
        responses = []
        for req in batch:
            responses.append(InferenceResponse(
                request_id=req.request_id,
                text=f"Echo: {req.prompt} (from {self.model_name})"
            ))
        return responses

async def main():
    worker = ModelWorker("mock-gpt-tiny")
    print("Worker initialized. Ready to serve.")
    # gRPC server integration will be added in Week 4
    await asyncio.sleep(1)

if __name__ == "__main__":
    asyncio.run(main())
