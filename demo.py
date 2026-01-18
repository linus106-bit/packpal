#!/usr/bin/env python3
"""
PackPal Demo Script
===================
This script populates the database with sample gear items to demonstrate
the PackPal travel packing management system.

Usage:
    python demo.py
"""

from datetime import datetime, timedelta
from packpal.app.database import SessionLocal, get_db, engine
from packpal.app.models import Base, Gear


def create_tables():
    """Create all database tables."""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Tables created successfully")


def clear_existing_data():
    """Clear existing gear data from the database."""
    with get_db() as db:
        deleted_count = db.query(Gear).delete()
        db.commit()
        print(f"✓ Cleared {deleted_count} existing gear items")


def populate_sample_data():
    """Populate the database with sample gear items for different trip types."""

    # Sample gear items for different types of trips
    sample_gears = [
        {
            "name": "Hiking Boots",
            "content": "Waterproof hiking boots with ankle support. Essential for mountain trails and rough terrain.",
            "create_date": datetime.now() - timedelta(days=10)
        },
        {
            "name": "Camping Tent",
            "content": "2-person lightweight camping tent. Includes rainfly and ground sheet. Perfect for weekend camping trips.",
            "create_date": datetime.now() - timedelta(days=9)
        },
        {
            "name": "Sleeping Bag",
            "content": "Cold weather sleeping bag rated for -5°C. Compact and lightweight for backpacking.",
            "create_date": datetime.now() - timedelta(days=8)
        },
        {
            "name": "Travel Backpack",
            "content": "40L travel backpack with laptop compartment. TSA-friendly design with multiple pockets.",
            "create_date": datetime.now() - timedelta(days=7)
        },
        {
            "name": "Water Purifier",
            "content": "Portable water filter and purification system. Removes 99.9% of bacteria and parasites.",
            "create_date": datetime.now() - timedelta(days=6)
        },
        {
            "name": "Headlamp",
            "content": "LED headlamp with 300 lumens. Multiple brightness modes and rechargeable battery.",
            "create_date": datetime.now() - timedelta(days=5)
        },
        {
            "name": "First Aid Kit",
            "content": "Comprehensive first aid kit with bandages, antiseptic, pain relievers, and emergency supplies.",
            "create_date": datetime.now() - timedelta(days=4)
        },
        {
            "name": "Travel Adapter",
            "content": "Universal travel adapter with USB ports. Compatible with outlets in 150+ countries.",
            "create_date": datetime.now() - timedelta(days=3)
        },
        {
            "name": "Portable Charger",
            "content": "20000mAh power bank with fast charging. Can charge phone 4-5 times on a single charge.",
            "create_date": datetime.now() - timedelta(days=2)
        },
        {
            "name": "Rain Jacket",
            "content": "Lightweight waterproof and breathable rain jacket. Packs into its own pocket.",
            "create_date": datetime.now() - timedelta(days=1)
        },
        {
            "name": "Trekking Poles",
            "content": "Adjustable aluminum trekking poles with shock absorption. Reduces strain on knees.",
            "create_date": datetime.now() - timedelta(hours=12)
        },
        {
            "name": "Travel Documents Organizer",
            "content": "RFID-blocking passport holder with compartments for cards, tickets, and cash.",
            "create_date": datetime.now() - timedelta(hours=6)
        },
        {
            "name": "Compression Packing Cubes",
            "content": "Set of 4 packing cubes with compression zippers. Helps organize and maximize luggage space.",
            "create_date": datetime.now() - timedelta(hours=3)
        },
        {
            "name": "Insulated Water Bottle",
            "content": "32oz stainless steel water bottle. Keeps drinks cold for 24h or hot for 12h.",
            "create_date": datetime.now() - timedelta(hours=1)
        },
        {
            "name": "Travel Pillow",
            "content": "Memory foam neck pillow with washable cover. Provides support for long flights or car rides.",
            "create_date": datetime.now() - timedelta(minutes=30)
        }
    ]

    with get_db() as db:
        for gear_data in sample_gears:
            gear = Gear(**gear_data)
            db.add(gear)
        db.commit()
        print(f"✓ Added {len(sample_gears)} sample gear items")


def display_summary():
    """Display a summary of the demo data."""
    with get_db() as db:
        total_gears = db.query(Gear).count()
        print("\n" + "="*60)
        print("PackPal Demo Database Summary")
        print("="*60)
        print(f"Total Gear Items: {total_gears}")
        print("\nRecent Items:")
        recent_gears = db.query(Gear).order_by(Gear.create_date.desc()).limit(5).all()
        for gear in recent_gears:
            print(f"  • {gear.name}")
        print("\n" + "="*60)
        print("\nDemo setup complete! 🎉")
        print("\nTo view the demo:")
        print("  1. Start the backend:  uvicorn packpal.app.main:app --reload")
        print("  2. Start the frontend: cd frontend && npm run dev")
        print("  3. Open http://localhost:5173 in your browser")
        print("\nAPI endpoint: http://localhost:8000/api/gear/list")
        print("="*60 + "\n")


def main():
    """Main function to run the demo setup."""
    print("\n" + "="*60)
    print("PackPal Demo Setup")
    print("="*60 + "\n")

    try:
        create_tables()
        clear_existing_data()
        populate_sample_data()
        display_summary()
    except Exception as e:
        print(f"\n❌ Error during demo setup: {e}")
        raise


if __name__ == "__main__":
    main()
