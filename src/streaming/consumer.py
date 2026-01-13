"""
Kafka consumer for real-time event processing.
"""

import logging
from typing import Callable, Optional
from kafka import KafkaConsumer
import json

logger = logging.getLogger(__name__)


class EventConsumer:
    """Kafka event consumer for real-time processing."""
    
    def __init__(
        self,
        bootstrap_servers: str = "localhost:9092",
        topic: str = "events",
        group_id: str = "predictflow-consumer"
    ):
        """
        Initialize Kafka consumer.
        
        Args:
            bootstrap_servers: Kafka broker addresses
            topic: Topic to consume from
            group_id: Consumer group ID
        """
        self.bootstrap_servers = bootstrap_servers
        self.topic = topic
        self.group_id = group_id
        self.consumer = None
    
    def start(self, callback: Callable):
        """
        Start consuming events.
        
        Args:
            callback: Function to call for each event
        """
        try:
            self.consumer = KafkaConsumer(
                self.topic,
                bootstrap_servers=self.bootstrap_servers,
                group_id=self.group_id,
                value_deserializer=lambda m: json.loads(m.decode('utf-8')),
                auto_offset_reset='latest',
                enable_auto_commit=True
            )
            
            logger.info(f"Started consuming from topic: {self.topic}")
            
            for message in self.consumer:
                try:
                    event = message.value
                    callback(event)
                except Exception as e:
                    logger.error(f"Error processing event: {e}")
        
        except Exception as e:
            logger.error(f"Consumer error: {e}")
            raise
    
    def stop(self):
        """Stop consumer."""
        if self.consumer:
            self.consumer.close()
            logger.info("Consumer stopped")

