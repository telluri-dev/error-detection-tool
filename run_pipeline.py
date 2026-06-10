import sys
from app.error_detection.log_parser import parse_logs
from app.error_detection.failure_identifier import classify_entries
from app.database.db_manager import initialize_db, batch_insert_events

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 run_pipeline.py <path_to_log_file>")
        sys.exit(1)
        
    log_file = sys.argv[1]
    print(f"🔄 Initializing local tracking database...")
    initialize_db()
    
    print(f"🚀 Streaming logs from {log_file} into classification matrix...")
    # Wire the generators up together
    raw_stream = parse_logs(log_file)
    classified_stream = classify_entries(raw_stream)
    
    # Consume them down into the DB batch processor
    batch_insert_events(classified_stream)
    print("✨ Pipeline ran successfully. Anomalies parsed and committed safely to SQLite.")

if __name__ == "__main__":
    main()
