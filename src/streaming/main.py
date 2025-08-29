"""
Real-Time Streaming Pipeline for LogiTrack Linfox DataCore Insights
Handles real-time GPS tracking and vehicle monitoring data
"""

import os
import sys
import time
from pathlib import Path
from typing import Dict, List, Any, Optional
import structlog
import click
from datetime import datetime, timedelta

# Add src to path for imports
sys.path.append(str(Path(__file__).parent.parent))

from utils.config_manager import ConfigManager
from etl.spark_session import SparkSessionManager
from utils.data_generator import LogisticsDataGenerator

# Configure logging
structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer,
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder,
        structlog.processors.JSONRenderer
    ],
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)

logger = structlog.get_logger(__name__)

class LogiTrackStreamingPipeline:
    """Real-time streaming pipeline for logistics data"""
    
    def __init__(self, config_dir: str = "config"):
        """
        Initialize Streaming Pipeline
        
        Args:
            config_dir: Directory containing configuration files
        """
        self.config_manager = ConfigManager(config_dir)
        self.spark_manager = SparkSessionManager(self.config_manager)
        self.spark = None
        self.data_generator = LogisticsDataGenerator(seed=42)
        
    def initialize_spark_streaming(self, app_name: Optional[str] = None):
        """Initialize Spark streaming session"""
        try:
            logger.info("Initializing Spark streaming session")
            self.spark = self.spark_manager.create_spark_session(
                app_name or "LogiTrack Streaming Pipeline"
            )
            logger.info("Spark streaming session initialized successfully")
        except Exception as e:
            logger.error("Failed to initialize Spark streaming session", error=str(e))
            raise
    
    def simulate_real_time_gps_stream(self, output_dir: str = "data/streaming", duration_minutes: int = 5):
        """Simulate real-time GPS data stream"""
        try:
            logger.info("Starting real-time GPS stream simulation", 
                       output_dir=output_dir, 
                       duration_minutes=duration_minutes)
            
            # Create output directory
            os.makedirs(output_dir, exist_ok=True)
            
            # Generate initial vehicle fleet
            fleet = self.data_generator.generate_fleet_data(20)
            vehicle_ids = [v['vehicle_id'] for v in fleet]
            
            # Stream GPS data every 30 seconds for the specified duration
            start_time = datetime.now()
            end_time = start_time + timedelta(minutes=duration_minutes)
            interval_seconds = 30
            
            stream_count = 0
            
            while datetime.now() < end_time:
                # Generate GPS tracking data for current timestamp
                gps_data = self.data_generator.generate_gps_tracking_data(
                    count=len(vehicle_ids), 
                    vehicle_ids=vehicle_ids
                )
                
                # Update timestamps to current time
                current_time = datetime.now()
                for record in gps_data:
                    record['timestamp'] = current_time
                    record['created_at'] = current_time
                
                # Save to streaming directory with timestamp
                timestamp_str = current_time.strftime("%Y%m%d_%H%M%S")
                output_file = os.path.join(output_dir, f"gps_stream_{timestamp_str}.csv")
                
                import pandas as pd
                df = pd.DataFrame(gps_data)
                df.to_csv(output_file, index=False)
                
                stream_count += 1
                logger.info(f"Streamed GPS data batch {stream_count}", 
                           timestamp=current_time,
                           records=len(gps_data),
                           output_file=output_file)
                
                # Wait for next interval
                time.sleep(interval_seconds)
            
            logger.info("GPS stream simulation completed", 
                       total_batches=stream_count,
                       duration_minutes=duration_minutes)
            
        except Exception as e:
            logger.error("GPS stream simulation failed", error=str(e))
            raise
    
    def process_streaming_data(self, input_dir: str = "data/streaming", output_dir: str = "data/streaming_processed"):
        """Process streaming data in real-time"""
        try:
            logger.info("Processing streaming data", input_dir=input_dir, output_dir=output_dir)
            
            # Create output directory
            os.makedirs(output_dir, exist_ok=True)
            
            # Get list of streaming files
            streaming_files = [f for f in os.listdir(input_dir) if f.startswith('gps_stream_') and f.endswith('.csv')]
            streaming_files.sort()  # Process in chronological order
            
            if not streaming_files:
                logger.warning("No streaming files found", input_dir=input_dir)
                return
            
            logger.info(f"Found {len(streaming_files)} streaming files to process")
            
            # Process each streaming file
            for filename in streaming_files:
                input_file = os.path.join(input_dir, filename)
                output_file = os.path.join(output_dir, f"processed_{filename.replace('.csv', '.parquet')}")
                
                try:
                    # Read streaming data
                    df = self.spark.read.csv(input_file, header=True, inferSchema=True)
                    
                    # Apply real-time transformations
                    processed_df = self._transform_streaming_data(df)
                    
                    # Save processed data
                    processed_df.write.mode("overwrite").parquet(output_file)
                    
                    logger.info(f"Processed streaming file {filename}", 
                               input_records=df.count(),
                               output_records=processed_df.count(),
                               output_file=output_file)
                    
                except Exception as e:
                    logger.error(f"Failed to process streaming file {filename}", error=str(e))
                    continue
            
            logger.info("Streaming data processing completed")
            
        except Exception as e:
            logger.error("Streaming data processing failed", error=str(e))
            raise
    
    def _transform_streaming_data(self, df):
        """Transform streaming GPS data in real-time"""
        from pyspark.sql.functions import col, when, current_timestamp, lit
        
        # Add real-time analytics
        transformed = df.withColumn(
            "processing_timestamp",
            current_timestamp()
        ).withColumn(
            "is_moving",
            when(col("speed_kmh") > 5, True).otherwise(False)
        ).withColumn(
            "fuel_alert",
            when(col("fuel_level_percent") < 20, "Low Fuel")
            .when(col("fuel_level_percent") < 10, "Critical Fuel")
            .otherwise("Normal")
        ).withColumn(
            "speed_alert",
            when(col("speed_kmh") > 100, "High Speed")
            .when(col("speed_kmh") > 80, "Moderate Speed")
            .otherwise("Normal Speed")
        ).withColumn(
            "engine_alert",
            when(col("engine_status") == "Off", "Engine Off")
            .when(col("engine_status") == "Idle", "Engine Idle")
            .otherwise("Engine Running")
        )
        
        return transformed
    
    def run_streaming_pipeline(self, 
                              simulate_stream: bool = True, 
                              process_stream: bool = True,
                              stream_duration: int = 5):
        """Run the complete streaming pipeline"""
        try:
            logger.info("Starting streaming pipeline", 
                       simulate_stream=simulate_stream,
                       process_stream=process_stream,
                       stream_duration=stream_duration)
            
            # Initialize Spark streaming
            self.initialize_spark_streaming("LogiTrack Streaming Pipeline")
            
            # Simulate real-time GPS stream
            if simulate_stream:
                self.simulate_real_time_gps_stream(duration_minutes=stream_duration)
            
            # Process streaming data
            if process_stream:
                self.process_streaming_data()
            
            logger.info("Streaming pipeline completed successfully")
            
        except Exception as e:
            logger.error("Streaming pipeline failed", error=str(e))
            raise
    
    def cleanup(self):
        """Clean up resources"""
        try:
            if self.spark_manager:
                self.spark_manager.stop_spark_session()
            logger.info("Streaming pipeline cleanup completed")
        except Exception as e:
            logger.error("Cleanup failed", error=str(e))

@click.command()
@click.option('--config-dir', default='config', help='Configuration directory')
@click.option('--simulate-stream', is_flag=True, help='Simulate real-time GPS data stream')
@click.option('--process-stream', is_flag=True, help='Process streaming data')
@click.option('--stream-duration', default=5, help='Duration of stream simulation in minutes')
@click.option('--run-pipeline', is_flag=True, help='Run the complete streaming pipeline')
def main(config_dir, simulate_stream, process_stream, stream_duration, run_pipeline):
    """LogiTrack Linfox DataCore Insights Streaming Pipeline"""
    
    try:
        # Initialize streaming pipeline
        streaming_pipeline = LogiTrackStreamingPipeline(config_dir)
        
        # Run streaming pipeline if requested
        if run_pipeline:
            streaming_pipeline.run_streaming_pipeline(
                simulate_stream=True,
                process_stream=True,
                stream_duration=stream_duration
            )
        elif simulate_stream:
            streaming_pipeline.initialize_spark_streaming("LogiTrack GPS Stream")
            streaming_pipeline.simulate_real_time_gps_stream(duration_minutes=stream_duration)
        elif process_stream:
            streaming_pipeline.initialize_spark_streaming("LogiTrack Stream Processing")
            streaming_pipeline.process_streaming_data()
        else:
            click.echo("No action specified. Use --help for options.")
            click.echo("Use --simulate-stream to generate GPS data stream")
            click.echo("Use --process-stream to process streaming data")
            click.echo("Use --run-pipeline to run the complete streaming pipeline")
    
    except Exception as e:
        logger.error("Streaming pipeline execution failed", error=str(e))
        sys.exit(1)
    
    finally:
        # Cleanup
        if 'streaming_pipeline' in locals():
            streaming_pipeline.cleanup()

if __name__ == "__main__":
    main()

