from balldontlie import BalldontlieAPI
import random


api = BalldontlieAPI(api_key="d329431f-08b7-42c8-b54a-2b27a85a6b3c")

# Range of possible player IDs
lower = 1
upper = 3092

random_player_number = random.randint(lower, upper)

# Player data from the API using the random ID
player_final = api.nba.players.get(random_player_number)


# Extract the actual player object from the API response
player = player_final.data


# Build a dictionary with only the fields we care about
player_info = {
    "first_name": player.first_name,
    "last_name": player.last_name,
    "team": player.team.full_name,
    "position": player.position or "N/A",
    "height": player.height or "N/A",
    "weight": player.weight or "N/A",
    "jersey_number": player.jersey_number or "N/A",
    "college": player.college or "N/A",
    "country": player.country or "N/A"
}

# HTML template string with embedded player information
html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Random NBA Player</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 0;
            background-color: #1e272e;
            color: #f5f6fa;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }}
        .profile {{
            width: 100%;
            height: 100%;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            text-align: center;
            background: linear-gradient(135deg, #2c3e50, #34495e);
        }}
        h1 {{
            font-size: 3em;
            margin-bottom: 20px;
            color: #e1b12c;
        }}
        p {{
            font-size: 1.5em;
            margin: 10px 0;
        }}
        strong {{
            color: #00a8ff;
        }}
    </style>
</head>
<body>
    <div class="profile">
        <h1>{player_info['first_name']} {player_info['last_name']}</h1>
        <p><strong>Team:</strong> {player_info['team']}</p>
        <p><strong>Position:</strong> {player_info['position']}</p>
        <p><strong>Height:</strong> {player_info['height']}</p>
        <p><strong>Weight:</strong> {player_info['weight']}</p>
        <p><strong>Jersey:</strong> {player_info['jersey_number']}</p>
        <p><strong>College:</strong> {player_info['college']}</p>
        <p><strong>Country:</strong> {player_info['country']}</p>
    </div>
</body>
</html>
"""

# Write the HTML content to player.html
with open("player.html", "w", encoding="utf-8") as file:
    file.write(html_content)




