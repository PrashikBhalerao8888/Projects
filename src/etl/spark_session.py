"""
Spark Session Manager for LogiTrack Linfox DataCore Insights
Handles Spark session creation and configuration
"""

import os
from pyspark.sql import SparkSession
from pyspark.sql.types import *
from typing import Optional, Dict, Any
import structlog

from ..utils.config_manager import ConfigManager

logger = structlog.get_logger(__name__)

class SparkSessionManager:
    """Manages Spark session creation and configuration"""
    
    def __init__(self, config_manager: ConfigManager):
        """
        Initialize SparkSessionManager
        
        Args:
            config_manager: Configuration manager instance
        """
        self.config_manager = config_manager
        self.spark: Optional[SparkSession] = None
        self._spark_config = config_manager.get_spark_config()
    
    def create_spark_session(self, app_name: Optional[str] = None) -> SparkSession:
        """
        Create and configure a new Spark session
        
        Args:
            app_name: Custom application name
            
        Returns:
            Configured SparkSession
        """
        if self.spark is not None:
            logger.warning("Spark session already exists, returning existing session")
            return self.spark
        
        # Get application name from config or use default
        if app_name is None:
            app_name = self.config_manager.get_nested_config('spark', 'app_name', 
                                                          default='LogiTrack DataCore Insights')
        
        logger.info("Creating new Spark session", app_name=app_name)
        
        # Build Spark session with configuration
        builder = SparkSession.builder.appName(app_name)
        
        # Apply all Spark configurations
        for key, value in self._spark_config.items():
            builder = builder.config(key, value)
        
        # Set master if specified
        master = self.config_manager.get_nested_config('spark', 'master')
        if master:
            builder = builder.master(master)
        
        # Enable Delta Lake if configured
        if self.config_manager.get_nested_config('spark', 'delta', 'enabled', default=False):
            builder = builder.config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
            builder = builder.config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
        
        # Enable Hive support if configured
        if self.config_manager.get_nested_config('spark', 'hive', 'enabled', default=False):
            builder = builder.enableHiveSupport()
        
        try:
            self.spark = builder.getOrCreate()
            logger.info("Spark session created successfully", 
                       app_name=app_name,
                       spark_version=self.spark.version)
            
            # Configure additional settings after session creation
            self._configure_session()
            
            return self.spark
            
        except Exception as e:
            logger.error("Failed to create Spark session", error=str(e))
            raise
    
    def _configure_session(self):
        """Configure additional Spark session settings"""
        if self.spark is None:
            return
        
        try:
            # Set log level
            log_level = self.config_manager.get_nested_config('spark', 'log_level', default='WARN')
            self.spark.sparkContext.setLogLevel(log_level)
            
            # Configure SQL settings
            sql_config = self.config_manager.get_nested_config('spark', 'sql', default={})
            for key, value in sql_config.items():
                if key != 'adaptive' and key != 'coalesce_partitions':  # Skip nested configs
                    self.spark.conf.set(f"spark.sql.{key}", value)
            
            logger.info("Spark session configured successfully")
            
        except Exception as e:
            logger.warning("Failed to configure some Spark session settings", error=str(e))
    
    def get_spark_session(self) -> SparkSession:
        """
        Get existing Spark session or create new one
        
        Returns:
            SparkSession instance
        """
        if self.spark is None:
            return self.create_spark_session()
        return self.spark
    
    def stop_spark_session(self):
        """Stop the current Spark session"""
        if self.spark is not None:
            logger.info("Stopping Spark session")
            self.spark.stop()
            self.spark = None
            logger.info("Spark session stopped")
    
    def restart_spark_session(self, app_name: Optional[str] = None) -> SparkSession:
        """
        Restart Spark session with new configuration
        
        Args:
            app_name: Custom application name
            
        Returns:
            New SparkSession instance
        """
        logger.info("Restarting Spark session")
        self.stop_spark_session()
        return self.create_spark_session(app_name)
    
    def get_spark_context(self):
        """
        Get Spark context from current session
        
        Returns:
            SparkContext instance
        """
        if self.spark is None:
            raise RuntimeError("Spark session not initialized. Call create_spark_session() first.")
        return self.spark.sparkContext
    
    def get_sql_context(self):
        """
        Get SQL context from current session
        
        Returns:
            SQLContext instance
        """
        if self.spark is None:
            raise RuntimeError("Spark session not initialized. Call create_spark_session() first.")
        return self.spark.sqlContext
    
    def is_session_active(self) -> bool:
        """
        Check if Spark session is active
        
        Returns:
            True if session is active, False otherwise
        """
        if self.spark is None:
            return False
        
        try:
            # Try to access Spark context to check if session is active
            _ = self.spark.sparkContext.version
            return True
        except Exception:
            return False
    
    def get_session_info(self) -> Dict[str, Any]:
        """
        Get information about the current Spark session
        
        Returns:
            Dictionary containing session information
        """
        if self.spark is None:
            return {"status": "not_initialized"}
        
        try:
            return {
                "status": "active",
                "app_name": self.spark.conf.get("spark.app.name"),
                "master": self.spark.conf.get("spark.master"),
                "spark_version": self.spark.version,
                "executor_memory": self.spark.conf.get("spark.executor.memory"),
                "driver_memory": self.spark.conf.get("spark.driver.memory"),
                "executor_cores": self.spark.conf.get("spark.executor.cores")
            }
        except Exception as e:
            return {
                "status": "error",
                "error": str(e)
            }

