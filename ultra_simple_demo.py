#!/usr/bin/env python3
"""
Ultra Simple Personal Project Demo - Data Processing & Analytics
Uses only Python built-in libraries - no external dependencies!
"""

import os
import sys
import json
import csv
from pathlib import Path
from datetime import datetime, timedelta
import random

class UltraSimpleDataProcessor:
    """Ultra simple data processor using only built-in Python libraries"""
    
    def __init__(self):
        self.data_dir = Path("data")
        self.data_dir.mkdir(exist_ok=True)
        self.sample_dir = self.data_dir / "sample_data"
        self.sample_dir.mkdir(exist_ok=True)
        self.processed_dir = self.data_dir / "processed"
        self.processed_dir.mkdir(exist_ok=True)
        
    def generate_simple_data(self):
        """Generate simple sample data"""
        print("🔄 Generating sample data...")
        
        # Generate simple shipment data
        random.seed(42)
        n_shipments = 50  # Smaller dataset for simplicity
        
        shipments = []
        for i in range(n_shipments):
            shipment = {
                'id': f'SHIP_{i:03d}',
                'origin': random.choice(['Warehouse A', 'Warehouse B', 'Warehouse C']),
                'destination': random.choice(['Store 1', 'Store 2', 'Store 3', 'Store 4']),
                'weight_kg': round(random.uniform(5, 100), 2),
                'distance_km': round(random.uniform(10, 500), 1),
                'shipped_date': (datetime.now() - timedelta(days=random.randint(1, 30))).strftime('%Y-%m-%d'),
                'delivered_date': (datetime.now() - timedelta(days=random.randint(0, 15))).strftime('%Y-%m-%d'),
                'status': random.choice(['Delivered', 'In Transit', 'Pending']),
                'cost': round(random.uniform(25, 500), 2)
            }
            shipments.append(shipment)
        
        # Generate simple vehicle data
        vehicles = []
        for i in range(15):
            vehicle = {
                'id': f'VEH_{i:02d}',
                'type': random.choice(['Truck', 'Van', 'Car']),
                'capacity_kg': random.choice([500, 1000, 2000, 5000]),
                'fuel_efficiency': round(random.uniform(8, 15), 1),
                'maintenance_status': random.choice(['Good', 'Fair', 'Needs Service']),
                'last_service_date': (datetime.now() - timedelta(days=random.randint(30, 180))).strftime('%Y-%m-%d')
            }
            vehicles.append(vehicle)
        
        # Generate simple route data
        routes = []
        for i in range(25):
            route = {
                'id': f'ROUTE_{i:02d}',
                'start_location': random.choice(['Warehouse A', 'Warehouse B', 'Warehouse C']),
                'end_location': random.choice(['Store 1', 'Store 2', 'Store 3', 'Store 4']),
                'estimated_time_hours': round(random.uniform(1, 8), 1),
                'actual_time_hours': round(random.uniform(0.8, 1.2) * random.choice([1, 2, 3, 4, 5, 6, 7, 8]), 1),
                'traffic_condition': random.choice(['Low', 'Medium', 'High']),
                'weather_condition': random.choice(['Clear', 'Rainy', 'Cloudy', 'Snowy'])
            }
            routes.append(route)
        
        # Save data
        self.save_data_csv(shipments, 'shipments.csv')
        self.save_data_csv(vehicles, 'vehicles.csv')
        self.save_data_csv(routes, 'routes.csv')
        
        print(f"✅ Generated {len(shipments)} shipments, {len(vehicles)} vehicles, {len(routes)} routes")
        return {'shipments': shipments, 'vehicles': vehicles, 'routes': routes}
    
    def save_data_csv(self, data, filename):
        """Save data to CSV using built-in csv module"""
        filepath = self.sample_dir / filename
        with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
            if data:
                fieldnames = data[0].keys()
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)
        print(f"  📁 Saved: {filepath}")
    
    def process_data(self):
        """Process the sample data and create insights"""
        print("\n🔄 Processing data and creating insights...")
        
        # Read data
        shipments = self.read_csv_data('shipments.csv')
        vehicles = self.read_csv_data('vehicles.csv')
        routes = self.read_csv_data('routes.csv')
        
        # Basic analytics
        insights = {}
        
        # Shipment insights
        insights['total_shipments'] = len(shipments)
        delivered_count = sum(1 for s in shipments if s['status'] == 'Delivered')
        insights['delivered_shipments'] = delivered_count
        insights['delivery_rate'] = round(delivered_count / len(shipments) * 100, 1) if shipments else 0
        
        # Calculate averages manually
        total_weight = sum(float(s['weight_kg']) for s in shipments)
        total_cost = sum(float(s['cost']) for s in shipments)
        total_distance = sum(float(s['distance_km']) for s in shipments)
        
        insights['avg_weight'] = round(total_weight / len(shipments), 2) if shipments else 0
        insights['avg_cost'] = round(total_cost / len(shipments), 2) if shipments else 0
        insights['total_distance'] = round(total_distance, 1)
        
        # Vehicle insights
        insights['total_vehicles'] = len(vehicles)
        needs_service = sum(1 for v in vehicles if v['maintenance_status'] == 'Needs Service')
        insights['vehicles_needing_service'] = needs_service
        
        total_capacity = sum(int(v['capacity_kg']) for v in vehicles)
        total_fuel_efficiency = sum(float(v['fuel_efficiency']) for v in vehicles)
        insights['avg_capacity'] = round(total_capacity / len(vehicles), 0) if vehicles else 0
        insights['avg_fuel_efficiency'] = round(total_fuel_efficiency / len(vehicles), 1) if vehicles else 0
        
        # Route insights
        insights['total_routes'] = len(routes)
        total_estimated = sum(float(r['estimated_time_hours']) for r in routes)
        total_actual = sum(float(r['actual_time_hours']) for r in routes)
        insights['avg_estimated_time'] = round(total_estimated / len(routes), 1) if routes else 0
        insights['avg_actual_time'] = round(total_actual / len(routes), 1) if routes else 0
        
        # Calculate time accuracy
        if routes:
            time_diffs = [abs(float(r['actual_time_hours']) - float(r['estimated_time_hours'])) for r in routes]
            avg_diff = sum(time_diffs) / len(time_diffs)
            avg_estimated = total_estimated / len(routes)
            insights['time_accuracy'] = round((1 - avg_diff / avg_estimated) * 100, 1) if avg_estimated > 0 else 0
        else:
            insights['time_accuracy'] = 0
        
        # Save insights
        insights_file = self.processed_dir / 'insights.json'
        with open(insights_file, 'w') as f:
            json.dump(insights, f, indent=2)
        
        print(f"✅ Saved insights to: {insights_file}")
        return insights
    
    def read_csv_data(self, filename):
        """Read CSV data using built-in csv module"""
        filepath = self.sample_dir / filename
        data = []
        with open(filepath, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                data.append(row)
        return data
    
    def display_insights(self, insights):
        """Display the insights in a nice format"""
        print("\n" + "="*60)
        print("📊 DATA INSIGHTS & ANALYTICS")
        print("="*60)
        
        print(f"\n📦 SHIPMENTS:")
        print(f"  • Total shipments: {insights['total_shipments']}")
        print(f"  • Delivered: {insights['delivered_shipments']} ({insights['delivery_rate']}%)")
        print(f"  • Average weight: {insights['avg_weight']} kg")
        print(f"  • Average cost: ${insights['avg_cost']}")
        print(f"  • Total distance: {insights['total_distance']} km")
        
        print(f"\n🚗 VEHICLES:")
        print(f"  • Total vehicles: {insights['total_vehicles']}")
        print(f"  • Need service: {insights['vehicles_needing_service']}")
        print(f"  • Average capacity: {insights['avg_capacity']} kg")
        print(f"  • Average fuel efficiency: {insights['avg_fuel_efficiency']} km/L")
        
        print(f"\n🛣️  ROUTES:")
        print(f"  • Total routes: {insights['total_routes']}")
        print(f"  • Average estimated time: {insights['avg_estimated_time']} hours")
        print(f"  • Average actual time: {insights['avg_actual_time']} hours")
        print(f"  • Time accuracy: {insights['time_accuracy']}%")
        
        print("\n" + "="*60)
    
    def create_sample_report(self):
        """Create a simple HTML report"""
        print("\n🔄 Creating sample report...")
        
        # Read data for the report
        shipments = self.read_csv_data('shipments.csv')
        vehicles = self.read_csv_data('vehicles.csv')
        
        # Create HTML report
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Ultra Simple Data Analytics Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                .header {{ background-color: #f0f0f0; padding: 20px; border-radius: 5px; }}
                .section {{ margin: 20px 0; padding: 15px; border: 1px solid #ddd; border-radius: 5px; }}
                .metric {{ display: inline-block; margin: 10px; padding: 10px; background-color: #e8f4f8; border-radius: 3px; }}
                table {{ border-collapse: collapse; width: 100%; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                th {{ background-color: #f2f2f2; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🚀 Ultra Simple Data Analytics Report</h1>
                <p>Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                <p>Built with only Python built-in libraries!</p>
            </div>
            
            <div class="section">
                <h2>📊 Summary Statistics</h2>
                <div class="metric">
                    <strong>Total Shipments:</strong> {len(shipments)}
                </div>
                <div class="metric">
                    <strong>Total Vehicles:</strong> {len(vehicles)}
                </div>
            </div>
            
            <div class="section">
                <h2>📦 Recent Shipments</h2>
                <table>
                    <tr>
                        <th>ID</th>
                        <th>Origin</th>
                        <th>Destination</th>
                        <th>Weight (kg)</th>
                        <th>Status</th>
                        <th>Cost ($)</th>
                    </tr>
        """
        
        # Add shipment rows
        for shipment in shipments[:10]:  # Show first 10
            html_content += f"""
                    <tr>
                        <td>{shipment['id']}</td>
                        <td>{shipment['origin']}</td>
                        <td>{shipment['destination']}</td>
                        <td>{shipment['weight_kg']}</td>
                        <td>{shipment['status']}</td>
                        <td>{shipment['cost']}</td>
                    </tr>
            """
        
        html_content += """
                </table>
            </div>
            
            <div class="section">
                <h2>🚗 Vehicle Fleet</h2>
                <table>
                    <tr>
                        <th>ID</th>
                        <th>Type</th>
                        <th>Capacity (kg)</th>
                        <th>Fuel Efficiency</th>
                        <th>Maintenance Status</th>
                    </tr>
        """
        
        # Add vehicle rows
        for vehicle in vehicles:
            html_content += f"""
                    <tr>
                        <td>{vehicle['id']}</td>
                        <td>{vehicle['type']}</td>
                        <td>{vehicle['capacity_kg']}</td>
                        <td>{vehicle['fuel_efficiency']}</td>
                        <td>{vehicle['maintenance_status']}</td>
                    </tr>
            """
        
        html_content += """
                </table>
            </div>
        </body>
        </html>
        """
        
        report_file = self.processed_dir / 'report.html'
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"✅ Created HTML report: {report_file}")
        return report_file
    
    def create_data_summary(self):
        """Create a simple text summary of the data"""
        print("\n🔄 Creating data summary...")
        
        # Read data
        shipments = self.read_csv_data('shipments.csv')
        vehicles = self.read_csv_data('vehicles.csv')
        routes = self.read_csv_data('routes.csv')
        
        summary_content = f"""
ULTRA SIMPLE DATA SUMMARY REPORT
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Built with only Python built-in libraries!

SHIPMENTS DATA:
- Total records: {len(shipments)}
- Columns: {', '.join(shipments[0].keys()) if shipments else 'None'}
- Sample data (first 3):
"""
        
        # Add sample shipment data
        for i, shipment in enumerate(shipments[:3]):
            summary_content += f"  {i+1}. {shipment}\n"
        
        summary_content += f"""

VEHICLES DATA:
- Total records: {len(vehicles)}
- Columns: {', '.join(vehicles[0].keys()) if vehicles else 'None'}
- Sample data (first 3):
"""
        
        # Add sample vehicle data
        for i, vehicle in enumerate(vehicles[:3]):
            summary_content += f"  {i+1}. {vehicle}\n"
        
        summary_content += f"""

ROUTES DATA:
- Total records: {len(routes)}
- Columns: {', '.join(routes[0].keys()) if routes else 'None'}
- Sample data (first 3):
"""
        
        # Add sample route data
        for i, route in enumerate(routes[:3]):
            summary_content += f"  {i+1}. {route}\n"
        
        summary_content += f"""

QUICK STATS:
- Total shipments: {len(shipments)}
- Total vehicles: {len(vehicles)}
- Total routes: {len(routes)}
- Project status: SUCCESS - No external dependencies needed!
        """
        
        summary_file = self.processed_dir / 'data_summary.txt'
        with open(summary_file, 'w') as f:
            f.write(summary_content)
        
        print(f"✅ Created data summary: {summary_file}")
        return summary_file

def main():
    """Main function to run the demo"""
    print("🚀 Ultra Simple Data Analytics Project - Personal Demo")
    print("=" * 60)
    print("✨ Built with only Python built-in libraries!")
    print("=" * 60)
    
    try:
        # Initialize processor
        processor = UltraSimpleDataProcessor()
        
        # Generate sample data
        data = processor.generate_simple_data()
        
        # Process data and create insights
        insights = processor.process_data()
        
        # Display insights
        processor.display_insights(insights)
        
        # Create report
        report_file = processor.create_sample_report()
        
        # Create data summary
        summary_file = processor.create_data_summary()
        
        print("\n🎉 Project completed successfully!")
        print("\n📁 Files created:")
        print(f"  • Sample data: {processor.sample_dir}")
        print(f"  • Processed data: {processor.processed_dir}")
        print(f"  • Insights: {processor.processed_dir}/insights.json")
        print(f"  • Report: {report_file}")
        print(f"  • Summary: {summary_file}")
        
        print("\n🔧 Next steps:")
        print("  • Open the HTML report in your browser")
        print("  • Check the data summary text file")
        print("  • Modify the data generation in ultra_simple_demo.py")
        print("  • Add more analytics and data types")
        print("  • Integrate with other data sources")
        
        print("\n💡 Key benefits of this approach:")
        print("  • No external dependencies to install")
        print("  • Works on any Python installation")
        print("  • Easy to modify and extend")
        print("  • Perfect for learning and personal projects")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
