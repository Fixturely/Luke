import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from typing import List, Dict, Any
import logging
from config import config

class DatabaseService:
    def __init__(self):
        # Set up the connection using config
        self.database_url = config['DATABASE_URL']
        self.engine = create_engine(self.database_url)
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
    
    def test_connection(self):
        try:
            with self.engine.connect() as conn:
                result=conn.execute(text("SELECT 1"))
                return result.fetchone()[0] == 1
        except Exception as e:
            logging.error(f"Error testing database connection: {e}")
            return False
    
    def get_tables(self):
        try:
            with self.engine.connect() as conn:
                # Get table names and row counts
                query = text("""
                select table_name, (select COUNT(*) from information_schema.columns where table_schema='public' and table_name=t.table_name) as column_count
                from information_schema.tables t
                where table_schema='public'
                order by table_name
                """)
                result=conn.execute(query)
                tables=[]
                for row in result:
                    tables.append({
                        "table_name": row[0],
                        "column_count": row[1]
                    })
                return tables

        except Exception as e:
            logging.error(f"Error getting tables: {e}")
            return []
    
    def search_data(self, query: str):
        # Search for sports data based on user question
        pass