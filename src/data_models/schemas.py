"""
Data schemas for LogiTrack Linfox DataCore Insights
Defines the structure for all logistics entities and their relationships
"""

from pyspark.sql.types import *
from typing import Dict, Any

class LogisticsSchemas:
    """Centralized schema definitions for all logistics entities"""
    
    # Shipment Schema
    SHIPMENT_SCHEMA = StructType([
        StructField("shipment_id", StringType(), False),
        StructField("tracking_number", StringType(), False),
        StructField("origin_warehouse_id", StringType(), False),
        StructField("destination_warehouse_id", StringType(), False),
        StructField("customer_id", StringType(), False),
        StructField("shipment_date", TimestampType(), False),
        StructField("estimated_delivery_date", TimestampType(), False),
        StructField("actual_delivery_date", TimestampType(), True),
        StructField("status", StringType(), False),
        StructField("priority", StringType(), False),
        StructField("weight_kg", DoubleType(), False),
        StructField("volume_m3", DoubleType(), False),
        StructField("dimensions", StructType([
            StructField("length_cm", DoubleType(), False),
            StructField("width_cm", DoubleType(), False),
            StructField("height_cm", DoubleType(), False)
        ]), False),
        StructField("special_requirements", ArrayType(StringType()), True),
        StructField("created_at", TimestampType(), False),
        StructField("updated_at", TimestampType(), False)
    ])
    
    # Fleet Schema
    FLEET_SCHEMA = StructType([
        StructField("vehicle_id", StringType(), False),
        StructField("vehicle_type", StringType(), False),
        StructField("make", StringType(), False),
        StructField("model", StringType(), False),
        StructField("year", IntegerType(), False),
        StructField("license_plate", StringType(), False),
        StructField("vin", StringType(), False),
        StructField("capacity_kg", DoubleType(), False),
        StructField("capacity_m3", DoubleType(), False),
        StructField("fuel_type", StringType(), False),
        StructField("fuel_efficiency_kmpl", DoubleType(), True),
        StructField("maintenance_status", StringType(), False),
        StructField("last_maintenance_date", TimestampType(), True),
        StructField("next_maintenance_date", TimestampType(), True),
        StructField("driver_id", StringType(), True),
        StructField("warehouse_id", StringType(), False),
        StructField("is_active", BooleanType(), False),
        StructField("created_at", TimestampType(), False),
        StructField("updated_at", TimestampType(), False)
    ])
    
    # Driver Schema
    DRIVER_SCHEMA = StructType([
        StructField("driver_id", StringType(), False),
        StructField("first_name", StringType(), False),
        StructField("last_name", StringType(), False),
        StructField("employee_id", StringType(), False),
        StructField("license_number", StringType(), False),
        StructField("license_expiry_date", DateType(), False),
        StructField("phone", StringType(), False),
        StructField("email", StringType(), True),
        StructField("experience_years", IntegerType(), True),
        StructField("rating", DoubleType(), True),
        StructField("is_available", BooleanType(), False),
        StructField("warehouse_id", StringType(), False),
        StructField("created_at", TimestampType(), False),
        StructField("updated_at", TimestampType(), False)
    ])
    
    # Warehouse Schema
    WAREHOUSE_SCHEMA = StructType([
        StructField("warehouse_id", StringType(), False),
        StructField("name", StringType(), False),
        StructField("address", StructType([
            StructField("street", StringType(), False),
            StructField("city", StringType(), False),
            StructField("state", StringType(), False),
            StructField("postal_code", StringType(), False),
            StructField("country", StringType(), False),
            StructField("latitude", DoubleType(), True),
            StructField("longitude", DoubleType(), True)
        ]), False),
        StructField("capacity_m3", DoubleType(), False),
        StructField("operating_hours", StructType([
            StructField("open_time", StringType(), False),
            StructField("close_time", StringType(), False),
            StructField("days_open", ArrayType(StringType()), False)
        ]), False),
        StructField("is_active", BooleanType(), False),
        StructField("created_at", TimestampType(), False),
        StructField("updated_at", TimestampType(), False)
    ])
    
    # GPS Tracking Schema
    GPS_TRACKING_SCHEMA = StructType([
        StructField("tracking_id", StringType(), False),
        StructField("vehicle_id", StringType(), False),
        StructField("timestamp", TimestampType(), False),
        StructField("latitude", DoubleType(), False),
        StructField("longitude", DoubleType(), False),
        StructField("altitude", DoubleType(), True),
        StructField("speed_kmh", DoubleType(), True),
        StructField("heading_degrees", DoubleType(), True),
        StructField("engine_status", StringType(), True),
        StructField("fuel_level_percent", DoubleType(), True),
        StructField("odometer_km", DoubleType(), True),
        StructField("engine_rpm", IntegerType(), True),
        StructField("temperature_celsius", DoubleType(), True),
        StructField("battery_voltage", DoubleType(), True),
        StructField("location_accuracy_meters", DoubleType(), True),
        StructField("created_at", TimestampType(), False)
    ])
    
    # Route Schema
    ROUTE_SCHEMA = StructType([
        StructField("route_id", StringType(), False),
        StructField("vehicle_id", StringType(), False),
        StructField("driver_id", StringType(), False),
        StructField("origin_warehouse_id", StringType(), False),
        StructField("destination_warehouse_id", StringType(), False),
        StructField("planned_departure_time", TimestampType(), False),
        StructField("actual_departure_time", TimestampType(), True),
        StructField("planned_arrival_time", TimestampType(), False),
        StructField("actual_arrival_time", TimestampType(), True),
        StructField("status", StringType(), False),
        StructField("total_distance_km", DoubleType(), False),
        StructField("estimated_duration_minutes", IntegerType(), False),
        StructField("actual_duration_minutes", IntegerType(), True),
        StructField("fuel_consumed_liters", DoubleType(), True),
        StructField("stops", ArrayType(StructType([
            StructField("stop_id", StringType(), False),
            StructField("location_name", StringType(), False),
            StructField("latitude", DoubleType(), False),
            StructField("longitude", DoubleType(), False),
            StructField("planned_time", TimestampType(), False),
            StructField("actual_time", TimestampType(), True),
            StructField("stop_type", StringType(), False)
        ])), True),
        StructField("created_at", TimestampType(), False),
        StructField("updated_at", TimestampType(), False)
    ])
    
    # Inventory Schema
    INVENTORY_SCHEMA = StructType([
        StructField("inventory_id", StringType(), False),
        StructField("warehouse_id", StringType(), False),
        StructField("product_id", StringType(), False),
        StructField("product_name", StringType(), False),
        StructField("category", StringType(), False),
        StructField("quantity", IntegerType(), False),
        StructField("unit", StringType(), False),
        StructField("unit_cost", DoubleType(), False),
        StructField("total_value", DoubleType(), False),
        StructField("reorder_level", IntegerType(), False),
        StructField("reorder_quantity", IntegerType(), False),
        StructField("supplier_id", StringType(), True),
        StructField("last_updated", TimestampType(), False),
        StructField("expiry_date", DateType(), True),
        StructField("location_in_warehouse", StringType(), True),
        StructField("created_at", TimestampType(), False)
    ])
    
    # Customer Schema
    CUSTOMER_SCHEMA = StructType([
        StructField("customer_id", StringType(), False),
        StructField("company_name", StringType(), False),
        StructField("contact_person", StringType(), True),
        StructField("phone", StringType(), False),
        StructField("email", StringType(), False),
        StructField("address", StructType([
            StructField("street", StringType(), False),
            StructField("city", StringType(), False),
            StructField("state", StringType(), False),
            StructField("postal_code", StringType(), False),
            StructField("country", StringType(), False)
        ]), False),
        StructField("customer_type", StringType(), False),
        StructField("credit_limit", DoubleType(), True),
        StructField("payment_terms", StringType(), True),
        StructField("is_active", BooleanType(), False),
        StructField("created_at", TimestampType(), False),
        StructField("updated_at", TimestampType(), False)
    ])
    
    # Supplier Schema
    SUPPLIER_SCHEMA = StructType([
        StructField("supplier_id", StringType(), False),
        StructField("company_name", StringType(), False),
        StructField("contact_person", StringType(), True),
        StructField("phone", StringType(), False),
        StructField("email", StringType(), False),
        StructField("address", StructType([
            StructField("street", StringType(), False),
            StructField("city", StringType(), False),
            StructField("state", StringType(), False),
            StructField("postal_code", StringType(), False),
            StructField("country", StringType(), False)
        ]), False),
        StructField("supplier_type", StringType(), False),
        StructField("rating", DoubleType(), True),
        StructField("is_active", BooleanType(), False),
        StructField("created_at", TimestampType(), False),
        StructField("updated_at", TimestampType(), False)
    ])
    
    # Maintenance Schema
    MAINTENANCE_SCHEMA = StructType([
        StructField("maintenance_id", StringType(), False),
        StructField("vehicle_id", StringType(), False),
        StructField("maintenance_type", StringType(), False),
        StructField("description", StringType(), True),
        StructField("scheduled_date", DateType(), False),
        StructField("actual_date", DateType(), True),
        StructField("cost", DoubleType(), True),
        StructField("technician_id", StringType(), True),
        StructField("status", StringType(), False),
        StructField("next_maintenance_date", DateType(), True),
        StructField("mileage_at_service", DoubleType(), True),
        StructField("parts_used", ArrayType(StringType()), True),
        StructField("created_at", TimestampType(), False),
        StructField("updated_at", TimestampType(), False)
    ])
    
    # Fuel Transaction Schema
    FUEL_TRANSACTION_SCHEMA = StructType([
        StructField("transaction_id", StringType(), False),
        StructField("vehicle_id", StringType(), False),
        StructField("driver_id", StringType(), False),
        StructField("fuel_station", StringType(), False),
        StructField("fuel_type", StringType(), False),
        StructField("quantity_liters", DoubleType(), False),
        StructField("unit_price", DoubleType(), False),
        StructField("total_amount", DoubleType(), False),
        StructField("odometer_km", DoubleType(), False),
        StructField("transaction_date", TimestampType(), False),
        StructField("payment_method", StringType(), False),
        StructField("receipt_number", StringType(), True),
        StructField("created_at", TimestampType(), False)
    ])
    
    @classmethod
    def get_schema_by_name(cls, schema_name: str) -> StructType:
        """Get schema by name"""
        schema_map = {
            'shipment': cls.SHIPMENT_SCHEMA,
            'fleet': cls.FLEET_SCHEMA,
            'driver': cls.DRIVER_SCHEMA,
            'warehouse': cls.WAREHOUSE_SCHEMA,
            'gps_tracking': cls.GPS_TRACKING_SCHEMA,
            'route': cls.ROUTE_SCHEMA,
            'inventory': cls.INVENTORY_SCHEMA,
            'customer': cls.CUSTOMER_SCHEMA,
            'supplier': cls.SUPPLIER_SCHEMA,
            'maintenance': cls.MAINTENANCE_SCHEMA,
            'fuel_transaction': cls.FUEL_TRANSACTION_SCHEMA
        }
        
        if schema_name not in schema_map:
            raise ValueError(f"Schema '{schema_name}' not found. Available schemas: {list(schema_map.keys())}")
        
        return schema_map[schema_name]
    
    @classmethod
    def get_all_schemas(cls) -> Dict[str, StructType]:
        """Get all available schemas"""
        return {
            'shipment': cls.SHIPMENT_SCHEMA,
            'fleet': cls.FLEET_SCHEMA,
            'driver': cls.DRIVER_SCHEMA,
            'warehouse': cls.WAREHOUSE_SCHEMA,
            'gps_tracking': cls.GPS_TRACKING_SCHEMA,
            'route': cls.ROUTE_SCHEMA,
            'inventory': cls.INVENTORY_SCHEMA,
            'customer': cls.CUSTOMER_SCHEMA,
            'supplier': cls.SUPPLIER_SCHEMA,
            'maintenance': cls.MAINTENANCE_SCHEMA,
            'fuel_transaction': cls.FUEL_TRANSACTION_SCHEMA
        }

