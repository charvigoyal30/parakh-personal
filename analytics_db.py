import mysql.connector

def insert_scan_log(file_name, is_fake, confidence_score):
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="charvigoyal3008@gmail.com",
            database="parakh_analytics"
        )
        
        cursor = db.cursor()
        
        sql = "INSERT INTO scan_logs (file_name, is_fake, confidence_score) VALUES (%s, %s, %s)"
        values = (file_name, is_fake, confidence_score)
        
        cursor.execute(sql, values)
        db.commit()
        
        print(" Success! Scan log saved to database.")
        
        cursor.close()
        db.close()
        
    except Exception as e:
        print(f" Error: {e}")

if __name__ == "__main__":
    insert_scan_log("test_photo.jpg", True, 0.95)