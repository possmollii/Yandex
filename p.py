def get_competition_data(data):
    for i in data:
        a = sorted(list(i.keys()))

    scores = dict()
    for race in data:
        for team, score in race.items():
            if team not in scores:
                scores[team] = 0
            scores[team] += score
                
    winner_team = None
    winner_score = 0
    for team, score in scores.items():
        if score > winner_score:
            winner_team = team
            winner_score = score

    print(f'Команды, участвовавшие в гонке: {a[0]}, {a[1]}, {a[2]}, {a[3]}')
    print(f'В гонке победила команда {winner_team} с результатом {winner_score} баллов')

races_data = [
    {'Ferrari': 20, 'Mercedes': 5, 'Aston Martin': 10, 'Williams': 15},
    {'Mercedes': 15, 'Aston Martin': 20, 'Ferrari': 10, 'Williams': 0},
    {'Ferrari': 20, 'Williams': 15, 'Aston Martin': 10, 'Mercedes': 5}
]


get_competition_data(races_data)