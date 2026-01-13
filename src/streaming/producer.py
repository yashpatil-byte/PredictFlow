"""
Kafka producer for event streaming.
"""

import logging
import json
from typing import Dict, Any
from kafka import KafkaProducer

logger = logging.getLogger(__name__)


class EventProducer:
    """Kafka event producer."""
    
    def __init__(self, bootstrap_servers: str = "localhost:9092"):
        """
        Initialize Kafka producer.
        
        Args:
            bootstrap_servers: Kafka broker addresses
        """
        self.bootstrap_servers = bootstrap_servers
        self.producer = KafkaProducer(
            bootstrap_servers=bootstrap_servers,
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )
        logger.info(f"Producer initialized for {bootstrap_servers}")
    
    def send(self, topic: str, event: Dict[str, Any]):
        """
        Send event to Kafka topic.
        
        Args:
            topic: Topic name
            event: Event data
        """
        try:
            future = self.producer.send(topic, event)
            # Wait for send to complete
            future.get(timeout=10)
            logger.debug(f"Event sent to topic {topic}")
        except Exception as e:
            logger.error(f"Error sending event: {e}")
            raise
    
    def close(self):
        """Close producer."""
        self.producer.close()
        logger.info("Producer closed")

