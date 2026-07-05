import sqlite3, os

db = os.path.join('Automatic-Number-plate-detection-for-Indian-vehicles','vehicles.db')
conn = sqlite3.connect(db)
cur = conn.cursor()
cur.execute('INSERT INTO vehicles (vehicle_number,payment_time) VALUES (?, datetime("now"))', ('3',))
conn.commit()
print('Inserted vehicle 3 into DB')
conn.close()
