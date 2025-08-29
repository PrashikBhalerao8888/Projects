"""
Main ETL Pipeline for LogiTrack Linfox DataCore Insights
Orchestrates the entire data processing workflow
"""

import os
import sys
from pathlib import Path
from typing import Dict, List, Any, Optional
import structlog
import click

# Add src to path for imports
sys.path.append(str(Path(__file__).parent.parent))

from utils.config_manager import ConfigManager
from etl.spark_session import SparkSessionManager
from etl.data_ingestion import DataIngestion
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

class LogiTrackETLPipeline:
    """Main ETL pipeline orchestrator"""
    
    def __init__(self, config_dir: str = "config"):
        """
        Initialize ETL Pipeline
        
        Args:
            config_dir: Directory containing configuration files
        """
        self.config_manager = ConfigManager(config_dir)
        self.spark_manager = SparkSessionManager(self.config_manager)
        self.spark = None
        self.data_ingestion = None
        
    def initialize_spark(self, app_name: Optional[str] = None):
        """Initialize Spark session"""
        try:
            logger.info("Initializing Spark session")
            self.spark = self.spark_manager.create_spark_session(app_name)
            self.data_ingestion = DataIngestion(self.spark)
            logger.info("Spark session initialized successfully")
        except Exception as e:
            logger.error("Failed to initialize Spark session", error=str(e))
            raise
    
    def generate_sample_data(self, output_dir: str = "data/sample_data", format: str = "csv"):
        """Generate sample logistics data"""
        try:
            logger.info("Generating sample logistics data")
            
            # Create data generator
            data_generator = LogisticsDataGenerator(seed=42)
            
            # Generate data with reasonable counts for testing
            counts = {
                'warehouses': 5,
                'drivers': 20,
                'fleet': 50,
                'customers': 100,
                'suppliers': 50,
                'shipments': 500,
                'gps_tracking': 1000,
                'routes': 200,
                'inventory': 1000,
                'maintenance': 150,
                'fuel_transactions': 400
            }
            
            all_data = data_generator.generate_all_data(counts)
            
            # Save data in specified format
            if format.lower() == "csv":
                data_generator.save_to_csv(all_data, output_dir)
            elif format.lower() == "parquet":
                data_generator.save_to_parquet(all_data, output_dir)
            else:
                raise ValueError(f"Unsupported format: {format}")
            
            logger.info("Sample data generation completed", 
                       output_dir=output_dir, 
                       format=format,
                       total_records=sum(len(data) for data in all_data.values()))
            
            return all_data
            
        except Exception as e:
            logger.error("Failed to generate sample data", error=str(e))
            raise
    
    def process_shipment_data(self, input_path: str, output_path: str):
        """Process shipment data through ETL pipeline"""
        try:
            logger.info("Processing shipment data", input_path=input_path, output_path=output_path)
            
            # Read shipment data
            shipments_df = self.data_ingestion.read_with_schema(
                input_path, 'shipment', 'csv'
            )
            
            # Validate data quality
            validation_results = self.data_ingestion.validate_data_quality(
                shipments_df, 'shipment'
            )
            
            if not validation_results['validation_passed']:
                logger.warning("Data quality validation failed", 
                             issues=validation_results['issues'])
            
            # Apply transformations
            processed_shipments = self._transform_shipment_data(shipments_df)
            
            # Save processed data
            processed_shipments.write.mode("overwrite").parquet(output_path)
            
            logger.info("Shipment data processing completed", 
                       input_records=shipments_df.count(),
                       output_records=processed_shipments.count(),
                       output_path=output_path)
            
            return processed_shipments
            
        except Exception as e:
            logger.error("Failed to process shipment data", error=str(e))
            raise
    
    def process_fleet_data(self, input_path: str, output_path: str):
        """Process fleet data through ETL pipeline"""
        try:
            logger.info("Processing fleet data", input_path=input_path, output_path=output_path)
            
            # Read fleet data
            fleet_df = self.data_ingestion.read_with_schema(
                input_path, 'fleet', 'csv'
            )
            
            # Validate data quality
            validation_results = self.data_ingestion.validate_data_quality(
                fleet_df, 'fleet'
            )
            
            if not validation_results['validation_passed']:
                logger.warning("Data quality validation failed", 
                             issues=validation_results['issues'])
            
            # Apply transformations
            processed_fleet = self._transform_fleet_data(fleet_df)
            
            # Save processed data
            processed_fleet.write.mode("overwrite").parquet(output_path)
            
            logger.info("Fleet data processing completed", 
                       input_records=fleet_df.count(),
                       output_records=processed_fleet.count(),
                       output_path=output_path)
            
            return processed_fleet
            
        except Exception as e:
            logger.error("Failed to process fleet data", error=str(e))
            raise
    
    def process_gps_tracking_data(self, input_path: str, output_path: str):
        """Process GPS tracking data through ETL pipeline"""
        try:
            logger.info("Processing GPS tracking data", input_path=input_path, output_path=output_path)
            
            # Read GPS tracking data
            gps_df = self.data_ingestion.read_with_schema(
                input_path, 'gps_tracking', 'csv'
            )
            
            # Validate data quality
            validation_results = self.data_ingestion.validate_data_quality(
                gps_df, 'gps_tracking'
            )
            
            if not validation_results['validation_passed']:
                logger.warning("Data quality validation failed", 
                             issues=validation_results['issues'])
            
            # Apply transformations
            processed_gps = self._transform_gps_tracking_data(gps_df)
            
            # Save processed data
            processed_gps.write.mode("overwrite").parquet(output_path)
            
            logger.info("GPS tracking data processing completed", 
                       input_records=gps_df.count(),
                       output_records=processed_gps.count(),
                       output_path=output_path)
            
            return processed_gps
            
        except Exception as e:
            logger.error("Failed to process GPS tracking data", error=str(e))
            raise
    
    def _transform_shipment_data(self, shipments_df):
        """Transform shipment data"""
        from pyspark.sql.functions import col, when, datediff, current_timestamp
        
        # Add delivery performance metrics
        transformed = shipments_df.withColumn(
            "delivery_delay_days",
            when(col("actual_delivery_date").isNotNull(),
                 datediff(col("actual_delivery_date"), col("estimated_delivery_date")))
        ).withColumn(
            "is_delayed",
            when(col("delivery_delay_days") > 0, True).otherwise(False)
        ).withColumn(
            "processing_timestamp",
            current_timestamp()
        )
        
        return transformed
    
    def _transform_fleet_data(self, fleet_df):
        """Transform fleet data"""
        from pyspark.sql.functions import col, when, current_timestamp, datediff
        
        # Add fleet efficiency metrics
        transformed = fleet_df.withColumn(
            "days_since_maintenance",
            when(col("last_maintenance_date").isNotNull(),
                 datediff(current_timestamp(), col("last_maintenance_date")))
        ).withColumn(
            "maintenance_due_soon",
            when(col("days_since_maintenance") > 150, True).otherwise(False)
        ).withColumn(
            "processing_timestamp",
            current_timestamp()
        )
        
        return transformed
    
    def _transform_gps_tracking_data(self, gps_df):
        """Transform GPS tracking data"""
        from pyspark.sql.functions import col, when, current_timestamp
        
        # Add location-based insights
        transformed = gps_df.withColumn(
            "is_moving",
            when(col("speed_kmh") > 5, True).otherwise(False)
        ).withColumn(
            "fuel_efficiency_alert",
            when(col("fuel_level_percent") < 20, "Low Fuel").otherwise("Normal")
        ).withColumn(
            "processing_timestamp",
            current_timestamp()
        )
        
        return transformed
    
    def run_full_pipeline(self, input_dir: str = "data/sample_data", output_dir: str = "data/processed"):
        """Run the complete ETL pipeline"""
        try:
            logger.info("Starting full ETL pipeline", input_dir=input_dir, output_dir=output_dir)
            
            # Create output directory
            os.makedirs(output_dir, exist_ok=True)
            
            # Process each data type
            data_types = ['shipments', 'fleet', 'gps_tracking', 'routes', 'inventory']
            
            for data_type in data_types:
                input_file = os.path.join(input_dir, f"{data_type}.csv")
                output_file = os.path.join(output_dir, f"{data_type}")
                
                if os.path.exists(input_file):
                    logger.info(f"Processing {data_type} data")
                    
                    if data_type == 'shipments':
                        self.process_shipment_data(input_file, output_file)
                    elif data_type == 'fleet':
                        self.process_fleet_data(input_file, output_file)
                    elif data_type == 'gps_tracking':
                        self.process_gps_tracking_data(input_file, output_file)
                    # Add more data type processors as needed
                    
                else:
                    logger.warning(f"Input file not found for {data_type}", input_file=input_file)
            
            logger.info("Full ETL pipeline completed successfully")
            
        except Exception as e:
            logger.error("Full ETL pipeline failed", error=str(e))
            raise
    
    def cleanup(self):
        """Clean up resources"""
        try:
            if self.spark_manager:
                self.spark_manager.stop_spark_session()
            logger.info("ETL pipeline cleanup completed")
        except Exception as e:
            logger.error("Cleanup failed", error=str(e))

@click.command()
@click.option('--config-dir', default='config', help='Configuration directory')
@click.option('--generate-data', is_flag=True, help='Generate sample data')
@click.option('--input-dir', default='data/sample_data', help='Input data directory')
@click.option('--output-dir', default='data/processed', help='Output data directory')
@click.option('--data-format', default='csv', type=click.Choice(['csv', 'parquet']), help='Data format for sample data')
@click.option('--run-pipeline', is_flag=True, help='Run the full ETL pipeline')
def main(config_dir, generate_data, input_dir, output_dir, data_format, run_pipeline):
    """LogiTrack Linfox DataCore Insights ETL Pipeline"""
    
    try:
        # Initialize ETL pipeline
        etl_pipeline = LogiTrackETLPipeline(config_dir)
        
        # Generate sample data if requested
        if generate_data:
            etl_pipeline.generate_sample_data(output_dir="data/sample_data", format=data_format)
        
        # Run ETL pipeline if requested
        if run_pipeline:
            etl_pipeline.initialize_spark("LogiTrack ETL Pipeline")
            etl_pipeline.run_full_pipeline(input_dir, output_dir)
        
        # If no specific action requested, show help
        if not generate_data and not run_pipeline:
            click.echo("No action specified. Use --help for options.")
            click.echo("Use --generate-data to create sample data")
            click.echo("Use --run-pipeline to process the data")
    
    except Exception as e:
        logger.error("ETL pipeline execution failed", error=str(e))
        sys.exit(1)
    
    finally:
        # Cleanup
        if 'etl_pipeline' in locals():
            etl_pipeline.cleanup()

if __name__ == "__main__":
    main()

