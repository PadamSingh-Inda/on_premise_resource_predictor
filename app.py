#!/usr/bin/env python3
"""
On-Premise Resource Predictor
A simple application to predict resource requirements for on-premise key storage solutions.
"""

import os
import json
import logging
from datetime import datetime
from typing import Dict, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ResourcePredictor:
    """Main class for predicting on-premise storage resources."""
    
    def __init__(self):
        self.base_memory_mb = 512
        self.base_storage_gb = 10
        self.base_cpu_cores = 1
        
    def predict_resources(self, workload_config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Predict resource requirements based on workload configuration.
        
        Args:
            workload_config: Dictionary containing workload parameters
            
        Returns:
            Dictionary with predicted resource requirements
        """
        # Extract workload parameters
        expected_keys = workload_config.get('expected_keys', 1000)
        key_size_kb = workload_config.get('average_key_size_kb', 4)
        operations_per_second = workload_config.get('operations_per_second', 100)
        retention_days = workload_config.get('retention_days', 30)
        
        # Calculate predicted resources
        # Memory: base + buffer for operations + key cache
        predicted_memory_mb = self.base_memory_mb + (operations_per_second * 2) + (expected_keys * key_size_kb / 1024)
        
        # Storage: base + key storage + logs + buffer
        key_storage_gb = (expected_keys * key_size_kb) / (1024 * 1024)
        log_storage_gb = (operations_per_second * retention_days * 0.001)  # Approximate log size
        predicted_storage_gb = self.base_storage_gb + key_storage_gb + log_storage_gb + 5  # 5GB buffer
        
        # CPU: base + scale with operations
        predicted_cpu_cores = max(self.base_cpu_cores, operations_per_second // 50)
        
        prediction = {
            'timestamp': datetime.utcnow().isoformat(),
            'workload_config': workload_config,
            'predicted_resources': {
                'memory_mb': round(predicted_memory_mb, 2),
                'storage_gb': round(predicted_storage_gb, 2),
                'cpu_cores': predicted_cpu_cores
            }
        }
        
        logger.info(f"Generated prediction: {prediction}")
        return prediction


def main():
    """Main application entry point."""
    logger.info("Starting On-Premise Resource Predictor")
    
    predictor = ResourcePredictor()
    
    # Example workload configuration
    example_config = {
        'expected_keys': int(os.getenv('EXPECTED_KEYS', '5000')),
        'average_key_size_kb': float(os.getenv('AVERAGE_KEY_SIZE_KB', '8')),
        'operations_per_second': int(os.getenv('OPERATIONS_PER_SECOND', '200')),
        'retention_days': int(os.getenv('RETENTION_DAYS', '90'))
    }
    
    logger.info(f"Using workload configuration: {example_config}")
    
    # Generate prediction
    prediction = predictor.predict_resources(example_config)
    
    # Output prediction
    print("\n" + "="*60)
    print("ON-PREMISE RESOURCE PREDICTION")
    print("="*60)
    print(f"Timestamp: {prediction['timestamp']}")
    print("\nWorkload Configuration:")
    for key, value in prediction['workload_config'].items():
        print(f"  {key}: {value}")
    
    print("\nPredicted Resources:")
    resources = prediction['predicted_resources']
    print(f"  Memory: {resources['memory_mb']} MB")
    print(f"  Storage: {resources['storage_gb']} GB")
    print(f"  CPU Cores: {resources['cpu_cores']}")
    print("="*60)
    
    # Save prediction to file if output directory exists
    output_dir = os.getenv('OUTPUT_DIR', '/app/output')
    if os.path.exists(output_dir):
        output_file = os.path.join(output_dir, f"prediction_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json")
        with open(output_file, 'w') as f:
            json.dump(prediction, f, indent=2)
        logger.info(f"Prediction saved to {output_file}")
    
    logger.info("Resource prediction completed")


if __name__ == "__main__":
    main()