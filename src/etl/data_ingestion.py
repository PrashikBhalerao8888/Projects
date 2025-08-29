"""
Data Ingestion Module for LogiTrack Linfox DataCore Insights
Handles data ingestion from various sources (CSV, JSON, Parquet, etc.)
"""

import os
from pathlib import Path
from typing import Dict, List, Optional, Union, Any
from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.types import StructType
import structlog

from ..data_models.schemas import LogisticsSchemas

logger = structlog.get_logger(__name__)

class DataIngestion:
    """Handles data ingestion from various sources"""
    
    def __init__(self, spark_session: SparkSession):
        """
        Initialize DataIngestion
        
        Args:
            spark_session: Active Spark session
        """
        self.spark = spark_session
        self.schemas = LogisticsSchemas()
    
    def read_csv(self, 
                 file_path: str, 
                 schema: Optional[StructType] = None,
                 header: bool = True,
                 infer_schema: bool = False,
                 delimiter: str = ",",
                 **kwargs) -> DataFrame:
        """
        Read data from CSV file
        
        Args:
            file_path: Path to CSV file
            schema: Optional schema for the data
            header: Whether file has header row
            infer_schema: Whether to infer schema automatically
            delimiter: Field delimiter
            **kwargs: Additional options for spark.read.csv
            
        Returns:
            DataFrame containing the CSV data
        """
        logger.info("Reading CSV file", file_path=file_path)
        
        try:
            reader = self.spark.read.csv(
                file_path,
                header=header,
                inferSchema=infer_schema,
                sep=delimiter,
                **kwargs
            )
            
            if schema:
                reader = reader.schema(schema)
            
            df = reader.load()
            
            logger.info("CSV file read successfully", 
                       file_path=file_path,
                       row_count=df.count(),
                       column_count=len(df.columns))
            
            return df
            
        except Exception as e:
            logger.error("Failed to read CSV file", file_path=file_path, error=str(e))
            raise
    
    def read_json(self, 
                  file_path: str,
                  schema: Optional[StructType] = None,
                  multi_line: bool = False,
                  **kwargs) -> DataFrame:
        """
        Read data from JSON file
        
        Args:
            file_path: Path to JSON file
            schema: Optional schema for the data
            multi_line: Whether each line is a JSON object
            **kwargs: Additional options for spark.read.json
            
        Returns:
            DataFrame containing the JSON data
        """
        logger.info("Reading JSON file", file_path=file_path)
        
        try:
            reader = self.spark.read.json(
                file_path,
                multiLine=multi_line,
                **kwargs
            )
            
            if schema:
                reader = reader.schema(schema)
            
            df = reader.load()
            
            logger.info("JSON file read successfully", 
                       file_path=file_path,
                       row_count=df.count(),
                       column_count=len(df.columns))
            
            return df
            
        except Exception as e:
            logger.error("Failed to read JSON file", file_path=file_path, error=str(e))
            raise
    
    def read_parquet(self, 
                     file_path: str,
                     **kwargs) -> DataFrame:
        """
        Read data from Parquet file
        
        Args:
            file_path: Path to Parquet file
            **kwargs: Additional options for spark.read.parquet
            
        Returns:
            DataFrame containing the Parquet data
        """
        logger.info("Reading Parquet file", file_path=file_path)
        
        try:
            df = self.spark.read.parquet(file_path, **kwargs)
            
            logger.info("Parquet file read successfully", 
                       file_path=file_path,
                       row_count=df.count(),
                       column_count=len(df.columns))
            
            return df
            
        except Exception as e:
            logger.error("Failed to read Parquet file", file_path=file_path, error=str(e))
            raise
    
    def read_delta(self, 
                   table_path: str,
                   **kwargs) -> DataFrame:
        """
        Read data from Delta table
        
        Args:
            table_path: Path to Delta table
            **kwargs: Additional options for spark.read.format("delta")
            
        Returns:
            DataFrame containing the Delta table data
        """
        logger.info("Reading Delta table", table_path=table_path)
        
        try:
            df = self.spark.read.format("delta").load(table_path, **kwargs)
            
            logger.info("Delta table read successfully", 
                       table_path=table_path,
                       row_count=df.count(),
                       column_count=len(df.columns))
            
            return df
            
        except Exception as e:
            logger.error("Failed to read Delta table", table_path=table_path, error=str(e))
            raise
    
    def read_multiple_files(self, 
                           file_pattern: str,
                           file_format: str = "csv",
                           **kwargs) -> DataFrame:
        """
        Read multiple files matching a pattern
        
        Args:
            file_pattern: Glob pattern for files (e.g., "data/*.csv")
            file_format: Format of the files
            **kwargs: Additional options for the reader
            
        Returns:
            DataFrame containing data from all matching files
        """
        logger.info("Reading multiple files", pattern=file_pattern, format=file_format)
        
        try:
            if file_format.lower() == "csv":
                df = self.spark.read.csv(file_pattern, **kwargs)
            elif file_format.lower() == "json":
                df = self.spark.read.json(file_pattern, **kwargs)
            elif file_format.lower() == "parquet":
                df = self.spark.read.parquet(file_pattern, **kwargs)
            elif file_format.lower() == "delta":
                df = self.spark.read.format("delta").load(file_pattern, **kwargs)
            else:
                raise ValueError(f"Unsupported file format: {file_format}")
            
            logger.info("Multiple files read successfully", 
                       pattern=file_pattern,
                       format=file_format,
                       row_count=df.count(),
                       column_count=len(df.columns))
            
            return df
            
        except Exception as e:
            logger.error("Failed to read multiple files", 
                        pattern=file_pattern, 
                        format=file_format, 
                        error=str(e))
            raise
    
    def read_with_schema(self, 
                         file_path: str,
                         schema_name: str,
                         file_format: str = "csv",
                         **kwargs) -> DataFrame:
        """
        Read file with predefined schema
        
        Args:
            file_path: Path to the file
            schema_name: Name of the schema to use
            file_format: Format of the file
            **kwargs: Additional options for the reader
            
        Returns:
            DataFrame with the specified schema
        """
        logger.info("Reading file with schema", 
                   file_path=file_path, 
                   schema_name=schema_name,
                   format=file_format)
        
        try:
            schema = self.schemas.get_schema_by_name(schema_name)
            
            if file_format.lower() == "csv":
                return self.read_csv(file_path, schema=schema, **kwargs)
            elif file_format.lower() == "json":
                return self.read_json(file_path, schema=schema, **kwargs)
            elif file_format.lower() == "parquet":
                return self.read_parquet(file_path, **kwargs)
            else:
                raise ValueError(f"Unsupported file format: {file_format}")
                
        except Exception as e:
            logger.error("Failed to read file with schema", 
                        file_path=file_path, 
                        schema_name=schema_name, 
                        error=str(e))
            raise
    
    def validate_data_quality(self, 
                             df: DataFrame,
                             schema_name: str,
                             required_columns: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Validate data quality against schema and requirements
        
        Args:
            df: DataFrame to validate
            schema_name: Expected schema name
            required_columns: List of required columns
            
        Returns:
            Dictionary with validation results
        """
        logger.info("Validating data quality", schema_name=schema_name)
        
        try:
            expected_schema = self.schemas.get_schema_by_name(schema_name)
            validation_results = {
                "schema_name": schema_name,
                "total_rows": df.count(),
                "total_columns": len(df.columns),
                "validation_passed": True,
                "issues": []
            }
            
            # Check column count
            if len(df.columns) != len(expected_schema.fields):
                validation_results["validation_passed"] = False
                validation_results["issues"].append(
                    f"Column count mismatch: expected {len(expected_schema.fields)}, got {len(df.columns)}"
                )
            
            # Check required columns if specified
            if required_columns:
                missing_columns = [col for col in required_columns if col not in df.columns]
                if missing_columns:
                    validation_results["validation_passed"] = False
                    validation_results["issues"].append(
                        f"Missing required columns: {missing_columns}"
                    )
            
            # Check for null values in non-nullable fields
            for field in expected_schema.fields:
                if not field.nullable and field.name in df.columns:
                    null_count = df.filter(df[field.name].isNull()).count()
                    if null_count > 0:
                        validation_results["validation_passed"] = False
                        validation_results["issues"].append(
                            f"Found {null_count} null values in non-nullable field: {field.name}"
                        )
            
            # Check data types
            for field in expected_schema.fields:
                if field.name in df.columns:
                    actual_type = str(df.schema[field.name].dataType)
                    expected_type = str(field.dataType)
                    if actual_type != expected_type:
                        validation_results["validation_passed"] = False
                        validation_results["issues"].append(
                            f"Type mismatch for {field.name}: expected {expected_type}, got {actual_type}"
                        )
            
            logger.info("Data quality validation completed", 
                       schema_name=schema_name,
                       passed=validation_results["validation_passed"],
                       issues_count=len(validation_results["issues"]))
            
            return validation_results
            
        except Exception as e:
            logger.error("Data quality validation failed", 
                        schema_name=schema_name, 
                        error=str(e))
            raise
    
    def get_file_info(self, file_path: str) -> Dict[str, Any]:
        """
        Get information about a file
        
        Args:
            file_path: Path to the file
            
        Returns:
            Dictionary with file information
        """
        try:
            path = Path(file_path)
            if not path.exists():
                return {"exists": False, "error": "File not found"}
            
            stat = path.stat()
            return {
                "exists": True,
                "size_bytes": stat.st_size,
                "size_mb": round(stat.st_size / (1024 * 1024), 2),
                "modified_time": stat.st_mtime,
                "extension": path.suffix,
                "filename": path.name
            }
        except Exception as e:
            return {"exists": False, "error": str(e)}

