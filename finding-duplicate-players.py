import sqlite3

conn = sqlite3.connect("Test.db")
cursor = conn.cursor()
cursor.execute("SELECT person_id, MIN(year_id), MAX(year_id), MIN(CASE class WHEN 'FR' THEN 1 WHEN 'SO' THEN 2 WHEN 'JR' THEN 3 WHEN 'SR' THEN 4 END), MAX(CASE class WHEN 'FR' THEN 1 WHEN 'SO' THEN 2 WHEN 'JR' THEN 3 WHEN 'SR' THEN 4 END) FROM player GROUP BY person_id")
players = cursor.fetchall()
for player1 in players:
    player1ID = player1[0]
    player1FirstYear = player1[1]
    player1LastYear = player1[2]
    player1FirstClass = player1[3]
    player1LastClass = player1[4]
    for player2 in players:
        player2ID = player2[0]
        player2FirstYear = player2[1]
        player2LastYear = player2[2]
        player2FirstClass = player2[3]
        player2LastClass = player2[4]
        if player1LastYear < player2FirstYear and player2FirstYear - player1LastYear <= 4 and player1LastClass <= player2FirstClass:
            player1Names = player1ID.split("-")
            player1FirstName = player1Names[0]
            player1LastName = "-".join(player1Names[1:-1])
            player2Names = player2ID.split("-")
            player2FirstName = player2Names[0]
            player2LastName = "-".join(player2Names[1:-1])
            if (player1LastName == player2LastName):
                print(f"Potential duplicate: {player1} and {player2}")
            if (player1FirstName == player2FirstName and player1LastName != player2LastName):
                print(f"Potential duplicate: {player1} and {player2}")
