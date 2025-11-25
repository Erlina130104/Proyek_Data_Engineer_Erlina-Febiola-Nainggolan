import json
import time
import random
from datetime import datetime, timedelta
from faker import Faker
import pandas as pd

fake = Faker('id_ID')

class KafkaProducer:
    """Simulates Kafka Producer - sends payment events"""
    
    def __init__(self, topic_name):
        self.topic_name = topic_name
        self.messages_sent = 0
    
    def send_message(self, message):
        """Send message to Kafka topic"""
        timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        print(f"[{timestamp}] [PRODUCER] → Topic: {self.topic_name}")
        print(f"    Message: {json.dumps(message, indent=2, ensure_ascii=False)}")
        self.messages_sent += 1
        return True

class KafkaConsumer:
    """Simulates Kafka Consumer - processes payment events"""
    
    def __init__(self, name, topic_name):
        self.name = name
        self.topic_name = topic_name
        self.messages_processed = 0
    
    def process_message(self, message):
        """Process message from Kafka topic"""
        timestamp = datetime.now().strftime("%H:%M:%S.%f")[:-3]
        print(f"[{timestamp}] [CONSUMER: {self.name}] ← Processing...")
        self.messages_processed += 1
        
        # Simulate different processing for different consumers
        time.sleep(0.1)  # Simulate processing time
        return True

def generate_payment_event():
    """Generate realistic payment event"""
    
    payment_status = random.choices(
        ['success', 'pending', 'failed'],
        weights=[85, 10, 5]
    )[0]
    
    event = {
        "event_id": fake.uuid4(),
        "payment_id": random.randint(1, 1000),
        "customer_id": fake.uuid4(),
        "customer_name": fake.name(),
        "amount": random.randint(3000000, 8000000),
        "payment_method": random.choice(['transfer', 'virtual_account', 'credit_card']),
        "status": payment_status,
        "timestamp": datetime.now().isoformat(),
        "bank": random.choice(['BCA', 'Mandiri', 'BNI', 'BRI'])
    }
    
    return event

def simulate_kafka_streaming(num_events=20, delay=1):
    """
    Simulate Kafka streaming architecture
    
    Architecture:
    Payment Gateway (Producer) 
      → Kafka Topic "payment_events" 
      → Multiple Consumers (Accounting, Risk, Notification)
    """
    
    print("="*70)
    print(" KAFKA PAYMENT STREAM SIMULATION")
    print("="*70)
    print("\nArchitecture:")
    print("  Producer: Payment Gateway")
    print("  Topic: payment_events")
    print("  Consumers: Accounting System, Risk Analysis, Notification Service")
    print("\n" + "="*70 + "\n")
    
    # Initialize Kafka components
    producer = KafkaProducer(topic_name="payment_events")
    
    consumers = [
        KafkaConsumer("Accounting System", "payment_events"),
        KafkaConsumer("Risk Analysis", "payment_events"),
        KafkaConsumer("Notification Service", "payment_events")
    ]
    
    all_events = []
    
    # Simulate streaming
    for i in range(num_events):
        print(f"\n{'─'*70}")
        print(f"EVENT #{i+1}/{num_events}")
        print(f"{'─'*70}\n")
        
        # Producer sends event
        event = generate_payment_event()
        producer.send_message(event)
        all_events.append(event)
        
        print()
        
        # Multiple consumers process the same event
        for consumer in consumers:
            consumer.process_message(event)
        
        # Simulate real-time delay
        time.sleep(delay)
    
    # Summary
    print("\n" + "="*70)
    print(" STREAMING SUMMARY")
    print("="*70)
    print(f"Producer sent: {producer.messages_sent} messages")
    for consumer in consumers:
        print(f"{consumer.name}: {consumer.messages_processed} messages processed")
    
    # Save to CSV for analysis
    df = pd.DataFrame(all_events)
    df.to_csv('kafka_payment_events.csv', index=False)
    print(f"\n Events saved to: kafka_payment_events.csv")
    
    # Statistics
    print("\n EVENT STATISTICS:")
    print(f"Total events: {len(all_events)}")
    print(f"Success: {len([e for e in all_events if e['status'] == 'success'])}")
    print(f"Pending: {len([e for e in all_events if e['status'] == 'pending'])}")
    print(f"Failed: {len([e for e in all_events if e['status'] == 'failed'])}")
    print(f"Total amount: Rp {sum(e['amount'] for e in all_events):,}")
    
    return all_events

if __name__ == "__main__":
    # Run simulation
    events = simulate_kafka_streaming(num_events=20, delay=0.5)
    
    print("\n Kafka simulation complete!")
    print("\nThis demonstrates:")
    print("  ✓ Real-time event streaming")
    print("  ✓ Producer-Consumer pattern")
    print("  ✓ Multiple consumers processing same event")
    print("  ✓ Decoupled architecture")