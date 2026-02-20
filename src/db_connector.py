class DBConnector:
    def __init__(self):
        self.cassandra_host = "localhost"
        self.hive_host = "localhost"
    
    def connect_cassandra(self):
        print(f"Connecting to Cassandra node at {self.cassandra_host}...")
        return True
    
    def connect_hive(self):
        print(f"Connecting to Hive metastore at {self.hive_host}...")
        return True
    
    def query_logs(self, query):
        print(f"Executing Query: {query}")
        return [{"log_id": 1, "error": "High Latency"}, {"log_id": 2, "error": "Packet Loss"}]

if __name__ == "__main__":
    db = DBConnector()
    db.connect_cassandra()
    db.connect_hive()
    db.query_logs("SELECT * FROM session_logs WHERE latency > 100")
