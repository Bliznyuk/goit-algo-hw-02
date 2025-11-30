from queue import Queue
import random
import time

# Initialize the queue to store incoming requests
queue = Queue()


def generate_request():
    """
    Generate a new request with a random identifier and add it to the queue.
    """
    new_request = f"New request {random.randint(1, 100)}"
    queue.put(new_request)
    print(f"New request added: {new_request}")


def process_request():
    """
    Process the next request from the queue.
    Or notify if the queue is empty.
    """
    if not queue.empty():
        processed_request = queue.get()
        print(f"Processing request: {processed_request}")
        # Simulate processing time with a 1-second delay
        time.sleep(1)
    else:
        print("Queue is empty, no requests for processing.")


while True:
    # Generate 1-2 random requests per iteration
    for _ in range(random.randint(1, 2)):
        generate_request()

    # Process 1-4 requests per iteration (may process more than generated
    # to demonstrate empty queue handling)
    for _ in range(random.randint(1, 4)):
        process_request()
