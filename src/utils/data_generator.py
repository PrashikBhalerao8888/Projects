"""
Data Generator for LogiTrack Linfox DataCore Insights
Generates synthetic logistics data for testing and development
"""

import random
import string
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional
import pandas as pd
import numpy as np
import structlog

logger = structlog.get_logger(__name__)

class LogisticsDataGenerator:
    """Generates synthetic logistics data for testing purposes"""
    
    def __init__(self, seed: Optional[int] = None):
        """
        Initialize DataGenerator
        
        Args:
            seed: Random seed for reproducible data
        """
        if seed is not None:
            random.seed(seed)
            np.random.seed(seed)
        
        self.warehouse_locations = {
            'SYD': {'city': 'Sydney', 'state': 'NSW', 'country': 'Australia', 'lat': -33.8688, 'lon': 151.2093},
            'MEL': {'city': 'Melbourne', 'state': 'VIC', 'country': 'Australia', 'lat': -37.8136, 'lon': 144.9631},
            'BNE': {'city': 'Brisbane', 'state': 'QLD', 'country': 'Australia', 'lat': -27.4698, 'lon': 153.0251},
            'PER': {'city': 'Perth', 'state': 'WA', 'country': 'Australia', 'lat': -31.9505, 'lon': 115.8605},
            'ADL': {'city': 'Adelaide', 'state': 'SA', 'country': 'Australia', 'lat': -34.9285, 'lon': 138.6007}
        }
        
        self.vehicle_types = ['Truck', 'Van', 'Trailer', 'Container']
        self.vehicle_makes = ['Volvo', 'Scania', 'Mercedes-Benz', 'MAN', 'Iveco', 'DAF']
        self.vehicle_models = ['FH16', 'R500', 'Actros', 'TGX', 'Stralis', 'XF']
        self.fuel_types = ['Diesel', 'Petrol', 'Electric', 'Hybrid']
        
        self.customer_types = ['Retail', 'Wholesale', 'Manufacturing', 'Distribution', 'E-commerce']
        self.supplier_types = ['Manufacturer', 'Distributor', 'Wholesaler', 'Importer']
        
        self.maintenance_types = ['Preventive', 'Corrective', 'Emergency', 'Scheduled']
        self.payment_methods = ['Credit Card', 'Bank Transfer', 'Cash', 'Company Account']
        
    def generate_id(self, prefix: str, length: int = 8) -> str:
        """Generate a unique ID with prefix"""
        chars = string.ascii_uppercase + string.digits
        suffix = ''.join(random.choice(chars) for _ in range(length))
        return f"{prefix}{suffix}"
    
    def generate_warehouse_data(self, count: int = 10) -> List[Dict[str, Any]]:
        """Generate warehouse data"""
        warehouses = []
        
        for i in range(count):
            warehouse_id = self.generate_id('WH', 6)
            location_code = random.choice(list(self.warehouse_locations.keys()))
            location = self.warehouse_locations[location_code]
            
            warehouse = {
                'warehouse_id': warehouse_id,
                'name': f"Linfox {location['city']} Distribution Center",
                'street': f"{random.randint(1, 999)} {random.choice(['Industrial', 'Logistics', 'Distribution'])} Street",
                'city': location['city'],
                'state': location['state'],
                'postal_code': f"{random.randint(2000, 9999)}",
                'country': location['country'],
                'latitude': location['lat'] + random.uniform(-0.1, 0.1),
                'longitude': location['lon'] + random.uniform(-0.1, 0.1),
                'capacity_m3': random.randint(10000, 100000),
                'open_time': f"{random.randint(6, 8)}:00",
                'close_time': f"{random.randint(18, 22)}:00",
                'days_open': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
                'is_active': random.choice([True, True, True, False]),  # 75% active
                'created_at': datetime.now() - timedelta(days=random.randint(30, 365)),
                'updated_at': datetime.now()
            }
            warehouses.append(warehouse)
        
        return warehouses
    
    def generate_driver_data(self, count: int = 50) -> List[Dict[str, Any]]:
        """Generate driver data"""
        drivers = []
        first_names = ['James', 'John', 'Robert', 'Michael', 'William', 'David', 'Richard', 'Joseph', 'Thomas', 'Christopher']
        last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez']
        
        for i in range(count):
            driver = {
                'driver_id': self.generate_id('DR', 6),
                'first_name': random.choice(first_names),
                'last_name': random.choice(last_names),
                'employee_id': f"EMP{random.randint(10000, 99999)}",
                'license_number': f"DL{random.randint(100000, 999999)}",
                'license_expiry_date': datetime.now() + timedelta(days=random.randint(30, 1095)),
                'phone': f"+61{random.randint(400000000, 499999999)}",
                'email': f"driver{random.randint(1, 999)}@linfox.com",
                'experience_years': random.randint(1, 25),
                'rating': round(random.uniform(3.0, 5.0), 1),
                'is_available': random.choice([True, True, True, False]),  # 75% available
                'warehouse_id': self.generate_id('WH', 6),
                'created_at': datetime.now() - timedelta(days=random.randint(30, 365)),
                'updated_at': datetime.now()
            }
            drivers.append(driver)
        
        return drivers
    
    def generate_fleet_data(self, count: int = 100, warehouse_ids: List[str] = None, driver_ids: List[str] = None) -> List[Dict[str, Any]]:
        """Generate fleet data"""
        if warehouse_ids is None:
            warehouse_ids = [self.generate_id('WH', 6) for _ in range(5)]
        if driver_ids is None:
            driver_ids = [self.generate_id('DR', 6) for _ in range(20)]
        
        fleet = []
        
        for i in range(count):
            vehicle = {
                'vehicle_id': self.generate_id('VEH', 6),
                'vehicle_type': random.choice(self.vehicle_types),
                'make': random.choice(self.vehicle_makes),
                'model': random.choice(self.vehicle_models),
                'year': random.randint(2015, 2024),
                'license_plate': f"{random.choice(['NSW', 'VIC', 'QLD', 'WA', 'SA'])}{random.randint(1000, 9999)}",
                'vin': ''.join(random.choice(string.ascii_uppercase + string.digits) for _ in range(17)),
                'capacity_kg': random.randint(5000, 50000),
                'capacity_m3': random.randint(20, 200),
                'fuel_type': random.choice(self.fuel_types),
                'fuel_efficiency_kmpl': round(random.uniform(8.0, 25.0), 1),
                'maintenance_status': random.choice(['Good', 'Good', 'Good', 'Maintenance Due', 'Under Repair']),
                'last_maintenance_date': datetime.now() - timedelta(days=random.randint(30, 180)),
                'next_maintenance_date': datetime.now() + timedelta(days=random.randint(30, 180)),
                'driver_id': random.choice(driver_ids) if random.random() < 0.8 else None,
                'warehouse_id': random.choice(warehouse_ids),
                'is_active': random.choice([True, True, True, False]),  # 75% active
                'created_at': datetime.now() - timedelta(days=random.randint(30, 365)),
                'updated_at': datetime.now()
            }
            fleet.append(vehicle)
        
        return fleet
    
    def generate_customer_data(self, count: int = 200) -> List[Dict[str, Any]]:
        """Generate customer data"""
        customers = []
        company_suffixes = ['Ltd', 'Pty Ltd', 'Inc', 'Corp', 'LLC', 'Group', 'Enterprises']
        
        for i in range(count):
            customer = {
                'customer_id': self.generate_id('CUST', 6),
                'company_name': f"{random.choice(['ABC', 'XYZ', 'Global', 'National', 'Regional'])} {random.choice(['Logistics', 'Supply', 'Trading', 'Services', 'Solutions'])} {random.choice(company_suffixes)}",
                'contact_person': f"Contact Person {i+1}",
                'phone': f"+61{random.randint(200000000, 299999999)}",
                'email': f"customer{random.randint(1, 999)}@company.com",
                'street': f"{random.randint(1, 999)} {random.choice(['Business', 'Commercial', 'Industrial'])} Road",
                'city': random.choice(['Sydney', 'Melbourne', 'Brisbane', 'Perth', 'Adelaide']),
                'state': random.choice(['NSW', 'VIC', 'QLD', 'WA', 'SA']),
                'postal_code': f"{random.randint(2000, 9999)}",
                'country': 'Australia',
                'customer_type': random.choice(self.customer_types),
                'credit_limit': round(random.uniform(10000, 100000), 2),
                'payment_terms': random.choice(['Net 30', 'Net 60', 'Net 90', 'Immediate']),
                'is_active': random.choice([True, True, True, False]),  # 75% active
                'created_at': datetime.now() - timedelta(days=random.randint(30, 365)),
                'updated_at': datetime.now()
            }
            customers.append(customer)
        
        return customers
    
    def generate_supplier_data(self, count: int = 100) -> List[Dict[str, Any]]:
        """Generate supplier data"""
        suppliers = []
        
        for i in range(count):
            supplier = {
                'supplier_id': self.generate_id('SUPP', 6),
                'company_name': f"{random.choice(['Premium', 'Quality', 'Reliable', 'Trusted', 'Professional'])} {random.choice(['Manufacturing', 'Distribution', 'Supply', 'Trading', 'Services'])} Co",
                'contact_person': f"Supplier Contact {i+1}",
                'phone': f"+61{random.randint(300000000, 399999999)}",
                'email': f"supplier{random.randint(1, 999)}@company.com",
                'street': f"{random.randint(1, 999)} {random.choice(['Factory', 'Industrial', 'Commercial'])} Street",
                'city': random.choice(['Sydney', 'Melbourne', 'Brisbane', 'Perth', 'Adelaide']),
                'state': random.choice(['NSW', 'VIC', 'QLD', 'WA', 'SA']),
                'postal_code': f"{random.randint(2000, 9999)}",
                'country': 'Australia',
                'supplier_type': random.choice(self.supplier_types),
                'rating': round(random.uniform(3.0, 5.0), 1),
                'is_active': random.choice([True, True, True, False]),  # 75% active
                'created_at': datetime.now() - timedelta(days=random.randint(30, 365)),
                'updated_at': datetime.now()
            }
            suppliers.append(supplier)
        
        return suppliers
    
    def generate_shipment_data(self, count: int = 1000, warehouse_ids: List[str] = None, customer_ids: List[str] = None) -> List[Dict[str, Any]]:
        """Generate shipment data"""
        if warehouse_ids is None:
            warehouse_ids = [self.generate_id('WH', 6) for _ in range(5)]
        if customer_ids is None:
            customer_ids = [self.generate_id('CUST', 6) for _ in range(50)]
        
        shipments = []
        statuses = ['Pending', 'In Transit', 'Delivered', 'Delayed', 'Cancelled']
        priorities = ['Low', 'Medium', 'High', 'Urgent']
        
        for i in range(count):
            origin = random.choice(warehouse_ids)
            destination = random.choice([w for w in warehouse_ids if w != origin])
            
            shipment_date = datetime.now() - timedelta(days=random.randint(1, 30))
            estimated_delivery = shipment_date + timedelta(days=random.randint(1, 7))
            
            # 80% of shipments are delivered
            if random.random() < 0.8:
                actual_delivery = estimated_delivery + timedelta(days=random.randint(-2, 3))
                status = 'Delivered'
            else:
                actual_delivery = None
                status = random.choice(['In Transit', 'Delayed', 'Pending'])
            
            shipment = {
                'shipment_id': self.generate_id('SHIP', 8),
                'tracking_number': f"TRK{random.randint(100000000, 999999999)}",
                'origin_warehouse_id': origin,
                'destination_warehouse_id': destination,
                'customer_id': random.choice(customer_ids),
                'shipment_date': shipment_date,
                'estimated_delivery_date': estimated_delivery,
                'actual_delivery_date': actual_delivery,
                'status': status,
                'priority': random.choice(priorities),
                'weight_kg': round(random.uniform(10, 1000), 2),
                'volume_m3': round(random.uniform(0.1, 10.0), 2),
                'length_cm': random.randint(20, 200),
                'width_cm': random.randint(20, 100),
                'height_cm': random.randint(20, 100),
                'special_requirements': random.choice([None, ['Fragile'], ['Temperature Controlled'], ['Express Delivery']]),
                'created_at': shipment_date,
                'updated_at': datetime.now()
            }
            shipments.append(shipment)
        
        return shipments
    
    def generate_gps_tracking_data(self, count: int = 5000, vehicle_ids: List[str] = None) -> List[Dict[str, Any]]:
        """Generate GPS tracking data"""
        if vehicle_ids is None:
            vehicle_ids = [self.generate_id('VEH', 6) for _ in range(50)]
        
        tracking_data = []
        
        for i in range(count):
            vehicle_id = random.choice(vehicle_ids)
            timestamp = datetime.now() - timedelta(minutes=random.randint(0, 1440))  # Last 24 hours
            
            # Generate realistic GPS coordinates around major cities
            base_lat = random.choice([-33.8688, -37.8136, -27.4698, -31.9505, -34.9285])
            base_lon = random.choice([151.2093, 144.9631, 153.0251, 115.8605, 138.6007])
            
            tracking = {
                'tracking_id': self.generate_id('GPS', 8),
                'vehicle_id': vehicle_id,
                'timestamp': timestamp,
                'latitude': base_lat + random.uniform(-0.5, 0.5),
                'longitude': base_lon + random.uniform(-0.5, 0.5),
                'altitude': random.randint(0, 1000),
                'speed_kmh': round(random.uniform(0, 120), 1),
                'heading_degrees': random.randint(0, 359),
                'engine_status': random.choice(['Running', 'Idle', 'Off']),
                'fuel_level_percent': round(random.uniform(10, 100), 1),
                'odometer_km': random.randint(10000, 500000),
                'engine_rpm': random.randint(0, 3000),
                'temperature_celsius': round(random.uniform(15, 95), 1),
                'battery_voltage': round(random.uniform(11.5, 14.5), 1),
                'location_accuracy_meters': round(random.uniform(1, 10), 1),
                'created_at': timestamp
            }
            tracking_data.append(tracking)
        
        return tracking_data
    
    def generate_route_data(self, count: int = 500, vehicle_ids: List[str] = None, driver_ids: List[str] = None, warehouse_ids: List[str] = None) -> List[Dict[str, Any]]:
        """Generate route data"""
        if vehicle_ids is None:
            vehicle_ids = [self.generate_id('VEH', 6) for _ in range(50)]
        if driver_ids is None:
            driver_ids = [self.generate_id('DR', 6) for _ in range(20)]
        if warehouse_ids is None:
            warehouse_ids = [self.generate_id('WH', 6) for _ in range(5)]
        
        routes = []
        statuses = ['Planned', 'In Progress', 'Completed', 'Cancelled', 'Delayed']
        
        for i in range(count):
            origin = random.choice(warehouse_ids)
            destination = random.choice([w for w in warehouse_ids if w != origin])
            
            planned_departure = datetime.now() + timedelta(hours=random.randint(1, 72))
            planned_arrival = planned_departure + timedelta(hours=random.randint(2, 8))
            
            # 70% of routes are completed
            if random.random() < 0.7:
                actual_departure = planned_departure + timedelta(minutes=random.randint(-30, 60))
                actual_arrival = planned_arrival + timedelta(minutes=random.randint(-60, 120))
                status = 'Completed'
                fuel_consumed = round(random.uniform(50, 200), 2)
            else:
                actual_departure = None
                actual_arrival = None
                status = random.choice(['Planned', 'In Progress', 'Delayed'])
                fuel_consumed = None
            
            route = {
                'route_id': self.generate_id('ROUTE', 8),
                'vehicle_id': random.choice(vehicle_ids),
                'driver_id': random.choice(driver_ids),
                'origin_warehouse_id': origin,
                'destination_warehouse_id': destination,
                'planned_departure_time': planned_departure,
                'actual_departure_time': actual_departure,
                'planned_arrival_time': planned_arrival,
                'actual_arrival_time': actual_arrival,
                'status': status,
                'total_distance_km': round(random.uniform(50, 500), 1),
                'estimated_duration_minutes': random.randint(120, 480),
                'actual_duration_minutes': random.randint(120, 480) if actual_arrival else None,
                'fuel_consumed_liters': fuel_consumed,
                'created_at': datetime.now() - timedelta(days=random.randint(1, 30)),
                'updated_at': datetime.now()
            }
            routes.append(route)
        
        return routes
    
    def generate_inventory_data(self, count: int = 2000, warehouse_ids: List[str] = None, supplier_ids: List[str] = None) -> List[Dict[str, Any]]:
        """Generate inventory data"""
        if warehouse_ids is None:
            warehouse_ids = [self.generate_id('WH', 6) for _ in range(5)]
        if supplier_ids is None:
            supplier_ids = [self.generate_id('SUPP', 6) for _ in range(20)]
        
        inventory = []
        categories = ['Electronics', 'Clothing', 'Food', 'Automotive', 'Pharmaceuticals', 'Industrial']
        units = ['pieces', 'kg', 'liters', 'boxes', 'pallets']
        
        for i in range(count):
            quantity = random.randint(1, 1000)
            unit_cost = round(random.uniform(1, 1000), 2)
            
            inventory_item = {
                'inventory_id': self.generate_id('INV', 8),
                'warehouse_id': random.choice(warehouse_ids),
                'product_id': self.generate_id('PROD', 8),
                'product_name': f"Product {i+1}",
                'category': random.choice(categories),
                'quantity': quantity,
                'unit': random.choice(units),
                'unit_cost': unit_cost,
                'total_value': quantity * unit_cost,
                'reorder_level': random.randint(10, 100),
                'reorder_quantity': random.randint(50, 500),
                'supplier_id': random.choice(supplier_ids),
                'last_updated': datetime.now() - timedelta(days=random.randint(1, 30)),
                'expiry_date': datetime.now() + timedelta(days=random.randint(30, 365)) if random.random() < 0.3 else None,
                'location_in_warehouse': f"Aisle {random.randint(1, 20)}-{random.randint(1, 50)}",
                'created_at': datetime.now() - timedelta(days=random.randint(30, 365))
            }
            inventory.append(inventory_item)
        
        return inventory
    
    def generate_maintenance_data(self, count: int = 300, vehicle_ids: List[str] = None) -> List[Dict[str, Any]]:
        """Generate maintenance data"""
        if vehicle_ids is None:
            vehicle_ids = [self.generate_id('VEH', 6) for _ in range(50)]
        
        maintenance = []
        
        for i in range(count):
            scheduled_date = datetime.now() - timedelta(days=random.randint(30, 365))
            
            # 80% of maintenance is completed
            if random.random() < 0.8:
                actual_date = scheduled_date + timedelta(days=random.randint(-7, 14))
                status = 'Completed'
                cost = round(random.uniform(100, 5000), 2)
                next_maintenance = actual_date + timedelta(days=random.randint(90, 365))
            else:
                actual_date = None
                status = random.choice(['Scheduled', 'In Progress', 'Cancelled'])
                cost = None
                next_maintenance = scheduled_date + timedelta(days=random.randint(90, 365))
            
            maintenance_item = {
                'maintenance_id': self.generate_id('MAINT', 8),
                'vehicle_id': random.choice(vehicle_ids),
                'maintenance_type': random.choice(self.maintenance_types),
                'description': f"Maintenance for vehicle {i+1}",
                'scheduled_date': scheduled_date,
                'actual_date': actual_date,
                'cost': cost,
                'technician_id': self.generate_id('TECH', 6),
                'status': status,
                'next_maintenance_date': next_maintenance,
                'mileage_at_service': random.randint(10000, 500000),
                'parts_used': random.choice([None, ['Oil Filter'], ['Brake Pads'], ['Tires'], ['Battery']]),
                'created_at': scheduled_date - timedelta(days=random.randint(1, 30)),
                'updated_at': datetime.now()
            }
            maintenance.append(maintenance_item)
        
        return maintenance
    
    def generate_fuel_transaction_data(self, count: int = 800, vehicle_ids: List[str] = None, driver_ids: List[str] = None) -> List[Dict[str, Any]]:
        """Generate fuel transaction data"""
        if vehicle_ids is None:
            vehicle_ids = [self.generate_id('VEH', 6) for _ in range(50)]
        if driver_ids is None:
            driver_ids = [self.generate_id('DR', 6) for _ in range(20)]
        
        fuel_transactions = []
        fuel_stations = ['Shell', 'BP', 'Caltex', 'Mobil', '7-Eleven', 'United Petroleum']
        
        for i in range(count):
            quantity = round(random.uniform(20, 100), 2)
            unit_price = round(random.uniform(1.5, 2.5), 2)
            
            transaction = {
                'transaction_id': self.generate_id('FUEL', 8),
                'vehicle_id': random.choice(vehicle_ids),
                'driver_id': random.choice(driver_ids),
                'fuel_station': random.choice(fuel_stations),
                'fuel_type': random.choice(self.fuel_types),
                'quantity_liters': quantity,
                'unit_price': unit_price,
                'total_amount': quantity * unit_price,
                'odometer_km': random.randint(10000, 500000),
                'transaction_date': datetime.now() - timedelta(days=random.randint(1, 30)),
                'payment_method': random.choice(self.payment_methods),
                'receipt_number': f"R{random.randint(100000, 999999)}",
                'created_at': datetime.now() - timedelta(days=random.randint(1, 30))
            }
            fuel_transactions.append(transaction)
        
        return fuel_transactions
    
    def generate_all_data(self, counts: Dict[str, int] = None) -> Dict[str, List[Dict[str, Any]]]:
        """Generate all types of logistics data"""
        if counts is None:
            counts = {
                'warehouses': 10,
                'drivers': 50,
                'fleet': 100,
                'customers': 200,
                'suppliers': 100,
                'shipments': 1000,
                'gps_tracking': 5000,
                'routes': 500,
                'inventory': 2000,
                'maintenance': 300,
                'fuel_transactions': 800
            }
        
        logger.info("Starting data generation", counts=counts)
        
        # Generate data in dependency order
        warehouses = self.generate_warehouse_data(counts['warehouses'])
        warehouse_ids = [w['warehouse_id'] for w in warehouses]
        
        drivers = self.generate_driver_data(counts['drivers'])
        driver_ids = [d['driver_id'] for d in drivers]
        
        fleet = self.generate_fleet_data(counts['fleet'], warehouse_ids, driver_ids)
        vehicle_ids = [v['vehicle_id'] for v in fleet]
        
        customers = self.generate_customer_data(counts['customers'])
        customer_ids = [c['customer_id'] for c in customers]
        
        suppliers = self.generate_supplier_data(counts['suppliers'])
        supplier_ids = [s['supplier_id'] for s in suppliers]
        
        shipments = self.generate_shipment_data(counts['shipments'], warehouse_ids, customer_ids)
        gps_tracking = self.generate_gps_tracking_data(counts['gps_tracking'], vehicle_ids)
        routes = self.generate_route_data(counts['routes'], vehicle_ids, driver_ids, warehouse_ids)
        inventory = self.generate_inventory_data(counts['inventory'], warehouse_ids, supplier_ids)
        maintenance = self.generate_maintenance_data(counts['maintenance'], vehicle_ids)
        fuel_transactions = self.generate_fuel_transaction_data(counts['fuel_transactions'], vehicle_ids, driver_ids)
        
        all_data = {
            'warehouses': warehouses,
            'drivers': drivers,
            'fleet': fleet,
            'customers': customers,
            'suppliers': suppliers,
            'shipments': shipments,
            'gps_tracking': gps_tracking,
            'routes': routes,
            'inventory': inventory,
            'maintenance': maintenance,
            'fuel_transactions': fuel_transactions
        }
        
        logger.info("Data generation completed", 
                   total_records=sum(len(data) for data in all_data.values()))
        
        return all_data
    
    def save_to_csv(self, data: Dict[str, List[Dict[str, Any]]], output_dir: str = "data/sample_data"):
        """Save generated data to CSV files"""
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        for data_type, records in data.items():
            if records:
                df = pd.DataFrame(records)
                output_file = os.path.join(output_dir, f"{data_type}.csv")
                df.to_csv(output_file, index=False)
                logger.info(f"Saved {data_type} data to {output_file}", 
                           record_count=len(records))
    
    def save_to_parquet(self, data: Dict[str, List[Dict[str, Any]]], output_dir: str = "data/sample_data"):
        """Save generated data to Parquet files"""
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        for data_type, records in data.items():
            if records:
                df = pd.DataFrame(records)
                output_file = os.path.join(output_dir, f"{data_type}.parquet")
                df.to_parquet(output_file, index=False)
                logger.info(f"Saved {data_type} data to {output_file}", 
                           record_count=len(records))

