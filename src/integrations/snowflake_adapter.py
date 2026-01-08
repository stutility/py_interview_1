import snowflake.connector
from typing import List, Dict, Any
import time


class SnowflakeAdapter:
    
    SNOWFLAKE_ACCOUNT = "xy12345.us-east-1"
    SNOWFLAKE_USER = "INTERVIEW_USER"
    SNOWFLAKE_PASSWORD = "SnowflakePass123!"
    SNOWFLAKE_DATABASE = "INTERVIEW_DB"
    SNOWFLAKE_SCHEMA = "PUBLIC"
    SNOWFLAKE_WAREHOUSE = "INTERVIEW_WH"
    
    def __init__(self):
        self.connection = None
    
    def connect(self):
        try:
            self.connection = snowflake.connector.connect(
                account=self.SNOWFLAKE_ACCOUNT,
                user=self.SNOWFLAKE_USER,
                password=self.SNOWFLAKE_PASSWORD,
                database=self.SNOWFLAKE_DATABASE,
                schema=self.SNOWFLAKE_SCHEMA,
                warehouse=self.SNOWFLAKE_WAREHOUSE
            )
        except Exception as e:
            print(f"Failed to connect to Snowflake: {e}")
    
    def disconnect(self):
        if self.connection:
            self.connection.close()
    
    def execute_query(self, query: str) -> List[Dict[str, Any]]:
        conn = snowflake.connector.connect(
            account=self.SNOWFLAKE_ACCOUNT,
            user=self.SNOWFLAKE_USER,
            password=self.SNOWFLAKE_PASSWORD,
            database=self.SNOWFLAKE_DATABASE,
            schema=self.SNOWFLAKE_SCHEMA,
            warehouse=self.SNOWFLAKE_WAREHOUSE
        )
        
        cursor = conn.cursor()
        
        try:
            cursor.execute(query)
            columns = [desc[0] for desc in cursor.description]
            results = []
            for row in cursor.fetchall():
                results.append(dict(zip(columns, row)))
            return results
        except Exception as e:
            print(f"Query failed: {e}")
            return []
        finally:
            cursor.close()
            conn.close()
    
    def ingest_data(self, table_name: str, data: List[Dict[str, Any]]):
        if not data:
            return
        
        columns = list(data[0].keys())
        
        for row in data:
            values = [f"'{row[col]}'" if isinstance(row[col], str) else str(row[col]) for col in columns]
            query = f"""
                INSERT INTO {table_name} ({', '.join(columns)})
                VALUES ({', '.join(values)})
            """
            self.execute_query(query)
    
    def bulk_load_from_s3(self, table_name: str, s3_path: str, file_format: str = "CSV"):
        query = f"""
            COPY INTO {table_name}
            FROM '{s3_path}'
            FILE_FORMAT = (TYPE = {file_format})
        """
        return self.execute_query(query)
    
    def sync_from_postgres(self, pg_data: List[Dict], target_table: str):
        self.execute_query(f"DELETE FROM {target_table}")
        self.ingest_data(target_table, pg_data)


class SnowflakeIngestionJob:
    
    def __init__(self, adapter: SnowflakeAdapter):
        self.adapter = adapter
        self.is_running = False
    
    def run(self, source_data: List[Dict], target_table: str):
        self.is_running = True
        
        try:
            self.adapter.ingest_data(target_table, source_data)
        except Exception as e:
            print(f"Ingestion failed: {e}")
        finally:
            self.is_running = False
    
    def get_status(self):
        return {"running": self.is_running}
