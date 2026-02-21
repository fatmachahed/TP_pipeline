"""
consumer.py
----------------
This file contains the logic for a Consumer that continuously reads messages
from the queue and processes them.

The Consumer runs forever, just like a streaming system.
"""

import time
from queue import Queue

class Consumer:
    def __init__(self, q):
        """
        PARAMETERS:
        - q : the shared queue (simulated topic)

        TODO:
        - Store the queue.
        - Initialize any state variables you may want later,
          e.g. a running total for stateful computations.
        """
        self.q = q
        self.running_total=0.0
        self.count=0
        self.somme=0
        
        
        

    def start(self):
        """
        Main loop of the consumer.

        TODO:
        - Continuously call q.get() to receive events.
        - Print the event received.
        - Pass it to the process() function.
        """
        while True:
            event = self.q.get()
            if event is None:
                print("No more events. Consumer stopping.")
                break
            print("--> Consumer")
            print(event)
            self.process(event)
            print("Treated number of lines",self.count)
            print("Sum of amounts:", self.somme)
            
            
    

    def process(self, event):
        """
        TODO:
        - Simulate some processing time using time.sleep().
        - Transform fields (e.g., convert amount to float).
        - Implement optional filtering conditions.
        - Update any state (example: running total).
        """
        
        time.sleep(0.5)
        
        if event.startswith("transaction_id"):
            print("Header ignored")
            return
        try:
            transaction_id, user_id, amount, timestamp = event.split(",")
            amount = float(amount)
            self.count+=1
            self.somme+=amount
        except ValueError:
            print("format invalid")

   

# Debugging test

if __name__ == "__main__":
    """
    Run this alone to see consumer behavior.

    Note: It will block waiting for messages since no producer is running.
    """
    q = Queue()
    consumer = Consumer(q)
    consumer.start()
