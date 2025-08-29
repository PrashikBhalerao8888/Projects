#!/usr/bin/env python3
"""
Simple Personal Project Demo - Data Processing & Analytics
A simplified version of the logistics data project for personal use
"""

import os
import sys
import pandas as pd
import numpy as np
from pathlib import Path
import json
from datetime import datetime, timedelta
import random

class SimpleDataProcessor:
    """Simple data processor for personal projects"""
    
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
        np.random.seed(42)
        n_shipments = 100
        
        shipments = []
        for i in range(n_shipments):
            shipment = {
                'id': f'SHIP_{i:03d}',
                'origin': random.choice(['Warehouse A', 'Warehouse B', 'Warehouse C']),
                'destination': random.choice(['Store 1', 'Store 2', 'Store 3', 'Store 4']),
                'weight_kg': round(np.random.uniform(5, 100), 2),
                'distance_km': round(np.random.uniform(10, 500), 1),
                'shipped_date': (datetime.now() - timedelta(days=random.randint(1, 30))).strftime('%Y-%m-%d'),
                'delivered_date': (datetime.now() - timedelta(days=random.randint(0, 15))).strftime('%Y-%m-%d'),
                'status': random.choice(['Delivered', 'In Transit', 'Pending']),
                'cost': round(np.random.uniform(25, 500), 2)
            }
            shipments.append(shipment)
        
        # Generate simple vehicle data
        vehicles = []
        for i in range(20):
            vehicle = {
                'id': f'VEH_{i:02d}',
                'type': random.choice(['Truck', 'Van', 'Car']),
                'capacity_kg': random.choice([500, 1000, 2000, 5000]),
                'fuel_efficiency': round(np.random.uniform(8, 15), 1),
                'maintenance_status': random.choice(['Good', 'Fair', 'Needs Service']),
                'last_service_date': (datetime.now() - timedelta(days=random.randint(30, 180))).strftime('%Y-%m-%d')
            }
            vehicles.append(vehicle)
        
        # Generate simple route data
        routes = []
        for i in range(50):
            route = {
                'id': f'ROUTE_{i:02d}',
                'start_location': random.choice(['Warehouse A', 'Warehouse B', 'Warehouse C']),
                'end_location': random.choice(['Store 1', 'Store 2', 'Store 3', 'Store 4']),
                'estimated_time_hours': round(np.random.uniform(1, 8), 1),
                'actual_time_hours': round(np.random.uniform(0.8, 1.2) * random.choice([1, 2, 3, 4, 5, 6, 7, 8]), 1),
                'traffic_condition': random.choice(['Low', 'Medium', 'High']),
                'weather_condition': random.choice(['Clear', 'Rainy', 'Cloudy', 'Snowy'])
            }
            routes.append(route)
        
        # Save data
        self.save_data(shipments, 'shipments.csv')
        self.save_data(vehicles, 'vehicles.csv')
        self.save_data(routes, 'routes.csv')
        
        print(f"✅ Generated {len(shipments)} shipments, {len(vehicles)} vehicles, {len(routes)} routes")
        return {'shipments': shipments, 'vehicles': vehicles, 'routes': routes}
    
    def save_data(self, data, filename):
        """Save data to CSV"""
        df = pd.DataFrame(data)
        filepath = self.sample_dir / filename
        df.to_csv(filepath, index=False)
        print(f"  📁 Saved: {filepath}")
    
    def process_data(self):
        """Process the sample data and create insights"""
        print("\n🔄 Processing data and creating insights...")
        
        # Read data
        shipments_df = pd.read_csv(self.sample_dir / 'shipments.csv')
        vehicles_df = pd.read_csv(self.sample_dir / 'vehicles.csv')
        routes_df = pd.read_csv(self.sample_dir / 'routes.csv')
        
        # Basic analytics
        insights = {}
        
        # Shipment insights
        insights['total_shipments'] = len(shipments_df)
        insights['delivered_shipments'] = len(shipments_df[shipments_df['status'] == 'Delivered'])
        insights['delivery_rate'] = round(insights['delivered_shipments'] / insights['total_shipments'] * 100, 1)
        insights['avg_weight'] = round(shipments_df['weight_kg'].mean(), 2)
        insights['avg_cost'] = round(shipments_df['cost'].mean(), 2)
        insights['total_distance'] = round(shipments_df['distance_km'].sum(), 1)
        
        # Vehicle insights
        insights['total_vehicles'] = len(vehicles_df)
        insights['vehicles_needing_service'] = len(vehicles_df[vehicles_df['maintenance_status'] == 'Needs Service'])
        insights['avg_capacity'] = round(vehicles_df['capacity_kg'].mean(), 0)
        insights['avg_fuel_efficiency'] = round(vehicles_df['fuel_efficiency'].mean(), 1)
        
        # Route insights
        insights['total_routes'] = len(routes_df)
        insights['avg_estimated_time'] = round(routes_df['estimated_time_hours'].mean(), 1)
        insights['avg_actual_time'] = round(routes_df['actual_time_hours'].mean(), 1)
        insights['time_accuracy'] = round(
            (1 - abs(routes_df['actual_time_hours'] - routes_df['estimated_time_hours']).mean() / 
             routes_df['estimated_time_hours'].mean()) * 100, 1
        )
        
        # Save insights
        insights_file = self.processed_dir / 'insights.json'
        with open(insights_file, 'w') as f:
            json.dump(insights, f, indent=2)
        
        print(f"✅ Saved insights to: {insights_file}")
        return insights
    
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
        shipments_df = pd.read_csv(self.sample_dir / 'shipments.csv')
        vehicles_df = pd.read_csv(self.sample_dir / 'vehicles.csv')
        
        # Create HTML report
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Simple Data Analytics Report</title>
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
                <h1>🚀 Simple Data Analytics Report</h1>
                <p>Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
            
            <div class="section">
                <h2>📊 Summary Statistics</h2>
                <div class="metric">
                    <strong>Total Shipments:</strong> {len(shipments_df)}
                </div>
                <div class="metric">
                    <strong>Total Vehicles:</strong> {len(vehicles_df)}
                </div>
                <div class="metric">
                    <strong>Average Shipment Weight:</strong> {round(shipments_df['weight_kg'].mean(), 2)} kg
                </div>
                <div class="metric">
                    <strong>Average Shipment Cost:</strong> ${round(shipments_df['cost'].mean(), 2)}
                </div>
            </div>
            
            <div class="section">
                <h2>📦 Recent Shipments</h2>
                {shipments_df.head(10).to_html(index=False)}
            </div>
            
            <div class="section">
                <h2>🚗 Vehicle Fleet</h2>
                {vehicles_df.to_html(index=False)}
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
        shipments_df = pd.read_csv(self.sample_dir / 'shipments.csv')
        vehicles_df = pd.read_csv(self.sample_dir / 'vehicles.csv')
        routes_df = pd.read_csv(self.sample_dir / 'routes.csv')
        
        summary_content = f"""
DATA SUMMARY REPORT
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

SHIPMENTS DATA:
- Total records: {len(shipments_df)}
- Columns: {', '.join(shipments_df.columns)}
- Sample data:
{shipments_df.head(3).to_string()}

VEHICLES DATA:
- Total records: {len(vehicles_df)}
- Columns: {', '.join(vehicles_df.columns)}
- Sample data:
{vehicles_df.head(3).to_string()}

ROUTES DATA:
- Total records: {len(routes_df)}
- Columns: {', '.join(routes_df.columns)}
- Sample data:
{routes_df.head(3).to_string()}

QUICK STATS:
- Average shipment weight: {round(shipments_df['weight_kg'].mean(), 2)} kg
- Average shipment cost: ${round(shipments_df['cost'].mean(), 2)}
- Total vehicles: {len(vehicles_df)}
- Total routes: {len(routes_df)}
        """
        
        summary_file = self.processed_dir / 'data_summary.txt'
        with open(summary_file, 'w') as f:
            f.write(summary_content)
        
        print(f"✅ Created data summary: {summary_file}")
        return summary_file

def main():
    """Main function to run the demo"""
    print("🚀 Simple Data Analytics Project - Personal Demo")
    print("=" * 60)
    
    try:
        # Initialize processor
        processor = SimpleDataProcessor()
        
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
        print("  • Modify the data generation in simple_demo.py")
        print("  • Add more analytics and data types")
        print("  • Integrate with other data sources")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
