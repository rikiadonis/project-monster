from statistics import mean

clubs ={
    'arsenal':     {'h': [2,1,1,3,3,1,2,1],'a': [1,1,3,2,1,0,2,1]},#09 score

    'aston villa': {'h': [2,3,2,0,0,3,2,1],'a': [1,3,3,1,0,0,1,2]},#09 score

    'bournemouth': {'h': [1,1,0,1,2,0,3,2],'a': [2,2,0,1,2,1,2,3]},#09 score

    'brentford':   {'h': [0,3,3,2,1,3,0,3],'a': [2,1,1,1,1,1,1,2]},#09 score

    'brighton':    {'h': [0,2,3,3,1,2,2,2],'a': [1,2,2,0,1,3,1,2]},#09 score

    'chelsea':     {'h': [2,1,1,0,2,1,2,1],'a': [1,0,2,0,3,2,1,3]},#09 score

    'crystal p':   {'h': [2,0,1,2,1,0,2,3],'a': [1,2,2,0,3,2,1,0]},#09 score

    'everton':     {'h': [0,2,2,2,0,1,2,0],'a': [1,0,1,3,0,3,1,0]},#09 score

    'fulham':      {'h': [2,3,1,1,1,1,3,0],'a': [0,0,3,1,0,1,1,1]},#09 score

    'leeds':       {'h': [0,0,1,0,0,2,1,2],'a': [0,2,2,0,0,0,3,0]},#09 score

    'burnley':     {'h': [1,1,0,2,2,0,1,2],'a': [0,2,2,0,2,1,1,3]},#09 score

    'liverpool':   {'h': [1,2,3,2,3,1,3,1],'a': [2,1,2,3,1,1,1,2]},#09 score

    'man city':    {'h': [2,2,3,3,0,3,3,2],'a': [0,0,2,0,3,1,1,0]},#09 score

    'manu':        {'h': [1,0,0,0,3,2,2,3],'a': [0,1,1,0,1,0,1,2]},#09 score

    'newcastle':   {'h': [2,3,2,2,1,1,2,2],'a': [3,1,1,0,0,0,0,1]},#09 score

    'nottingham':  {'h': [1,1,0,2,3,0,0,0],'a': [2,1,2,1,0,1,0,0]},#09 score

    'sunderland':  {'h': [1,1,1,0,3,2,1,2],'a': [1,1,0,0,0,1,0,2]},#09 score

    'spurs':       {'h': [2,2,1,0,3,0,1,1],'a': [2,1,0,2,2,2,2,2]},#09 score

    'west ham':    {'h': [0,2,1,1,1,0,1,0],'a': [1,2,2,0,3,1,0,1]},#09 score

    'wolves':      {'h': [3,3,0,0,2,1,1,2],'a': [2,2,1,2,1,0,1,0]},#09 score

                 }

defence ={
    'def arsenal':     {'def h': [1,2,0,0,0,1,0,0],'def a': [1,1,0,2,0,1,1,0]},#09 defence

    'def aston villa': {'def h': [1,0,0,0,3,1,1,0],'def a': [0,0,0,0,1,0,1,1]},#09 defense

    'def bournemouth': {'def h': [0,1,1,1,1,0,1,0],'def a': [2,2,0,3,3,0,2,3]},#09 defense

    'def brentford':   {'def h': [2,3,3,0,2,1,1,2],'def a': [1,2,1,0,3,2,3,0]},#09 defense

    'def brighton':    {'def h': [3,2,1,2,1,1,2,1],'def a': [2,3,0,2,2,1,1,3]},#09 defense

    'def chelsea':     {'def h': [2,1,0,0,0,3,1,2],'def a': [1,0,1,2,1,2,2,0]},#09 defense

    'def crystal p':   {'def h': [1,0,1,2,1,0,1,3],'def a': [1,3,0,0,0,1,2,1]},#09 defense

    'def everton':     {'def h': [2,2,0,0,0,1,1,2],'def a': [1,1,0,1,1,2,3,2]},#09 defense

    'def fulham':      {'def h': [0,2,2,3,1,0,1,1],'def a': [1,1,2,1,2,3,3,2]},#09 defence

    'def leeds':       {'def h': [0,3,1,0,0,2,2,1],'def a': [1,2,2,2,3,1,1,2]},#09 defence

    'def burnley':     {'def h': [3,1,0,0,0,1,1,0],'def a': [2,2,2,3,3,3,2,2]},#09 defence

    'def liverpool':   {'def h': [1,0,1,1,2,0,1,2],'def a': [0,3,2,2,0,2,2,3]},#09 defence

    'def man city':    {'def h': [0,2,0,1,2,0,1,0],'def a': [0,0,0,0,2,1,0,1]},#09 defence

    'def manu':        {'def h': [1,0,1,1,2,1,0,2],'def a': [3,3,0,1,1,3,3,1]},#09 defence

    'def newcastle':   {'def h': [1,1,0,3,0,2,0,2],'def a': [3,3,1,1,0,0,0,2]},#09 defence

    'def nottingham':  {'def h': [0,0,1,2,1,3,1,1],'def a': [1,1,1,1,1,1,2,2]},#09 defence

    'def sunderland':  {'def h': [2,1,1,0,0,1,1,0],'def a': [1,2,2,2,0,0,2,1]},#09 defence

    'def spurs':       {'def h': [1,2,2,0,0,1,1,2],'def a': [1,3,1,2,0,2,1,0]},#09 defence

    'def west ham':    {'def h': [1,2,1,1,2,3,2,2],'def a': [1,2,0,3,0,1,2,2]},#08 defence

    'def wolves':      {'def h': [1,0,2,2,3,3,1,3],'def a': [1,0,1,3,1,1,1,2]},#09 defence
                 }



class Fpl():
    point = []
    player = []
    team_attack = 0
    team_defence = 0
    def stats(self):
        print(f'{self}')
        print(f'-exGI-: {sum(self.player)/len(self.player):.2f}')
        print(f'Points: {sum(self.point)}')
        print(f'Last 2: {sum(self.last):02d}')
        print(f'Attack: {self.team_attack}')
        print(f'Easy S: {self.team_defence}\n')
        print('Next fixture: ')
        print(f'-exGI-: {sum(self.player2)/len(self.player2):.2f}')
        print(f'Points: {sum(self.point2)}')
        print(f'Attack: {self.team_attack2}')
        print(f'Easy S: {self.team_defence2}\n')
    def compare(self, player1, player2):
        p1 = 0
        p2 = 0
        p1_next = 0
        p2_next = 0
        if sum(player1.point)/len(player1.point) > sum(player2.point,25)/len(player2.point):
            p1 += 3.5
        elif sum(player1.point)/len(player1.point) > sum(player2.point,20)/len(player2.point):
            p1 += 3.0
        elif sum(player1.point)/len(player1.point) > sum(player2.point,15)/len(player2.point):
            p1 += 2.5
        elif sum(player1.point)/len(player1.point) > sum(player2.point,10)/len(player2.point):
            p1 += 2.0
        elif sum(player1.point)/len(player1.point) > sum(player2.point,5)/len(player2.point):
            p1 += 1.5
        elif sum(player1.point)/len(player1.point) > sum(player2.point,3)/len(player2.point):
            p1 += 1.0
        elif sum(player1.point)/len(player1.point) > sum(player2.point)/len(player2.point):
            p1 += 0.5

        if sum(player1.point, 25)/len(player1.point) < sum(player2.point)/len(player2.point):
            p2 += 3.5
        elif sum(player1.point, 20)/len(player1.point) < sum(player2.point)/len(player2.point):
            p2 += 3.0
        elif sum(player1.point, 15)/len(player1.point) < sum(player2.point)/len(player2.point):
            p2 += 2.5
        elif sum(player1.point, 10)/len(player1.point) < sum(player2.point)/len(player2.point):
            p2 += 2.0
        elif sum(player1.point, 5)/len(player1.point) < sum(player2.point)/len(player2.point):
            p2 += 1.5
        elif sum(player1.point, 3)/len(player1.point) < sum(player2.point)/len(player2.point):
            p2 += 1.0
        elif sum(player1.point)/len(player1.point) < sum(player2.point)/len(player2.point):
            p2 += 0.5

        if sum(player1.last) > sum(player2.last)+4:
            p2 += 1
        elif sum(player1.last)+4 < sum(player2.last):
            p1 += 1


        if sum(player1.point2)/len(player1.point2) > sum(player2.point2,10)/len(player2.point2):
            p1_next += 1
        elif sum(player1.point2, 10)/len(player1.point2) < sum(player2.point2)/len(player2.point2):
            p2_next += 1

        if round(mean(player1.player),2) >= 0.2 and round(mean(player1.player),2) < 0.25:
            level1 = -4
        elif round(mean(player1.player),2) >= 0.25 and round(mean(player1.player),2) < 0.3:
            level1 = -3
        elif round(mean(player1.player),2) >= 0.3 and round(mean(player1.player),2) < 0.35:
            level1 = -2
        elif round(mean(player1.player),2) >= 0.35 and round(mean(player1.player),2) < 0.4:
            level1 = -1
        elif round(mean(player1.player),2) >= 0.4 and round(mean(player1.player),2) < 0.45:
            level1 = 0
        elif round(mean(player1.player),2) >= 0.45 and round(mean(player1.player),2) < 0.5:
            level1 = 1
        elif round(mean(player1.player),2) >= 0.5 and round(mean(player1.player),2) < 0.55:
            level1 = 2
        elif round(mean(player1.player),2) >= 0.55 and round(mean(player1.player),2) < 0.6:
            level1 = 3
        elif round(mean(player1.player),2) >= 0.6 and round(mean(player1.player),2) < 0.65:
            level1 = 4
        elif round(mean(player1.player),2) >= 0.65 and round(mean(player1.player),2) < 0.7:
            level1 = 5
        elif round(mean(player1.player),2) >= 0.7 and round(mean(player1.player),2) < 0.75:
            level1 = 6
        elif round(mean(player1.player),2) >= 0.75 and round(mean(player1.player),2) < 0.8:
            level1 = 7
        elif round(mean(player1.player),2) >= 0.8 and round(mean(player1.player),2) < 0.85:
            level1 = 7.5
        elif round(mean(player1.player),2) >= 0.85 and round(mean(player1.player),2) < 0.9:
            level1 = 8
        elif round(mean(player1.player),2) >= 0.9 and round(mean(player1.player),2) < 0.95:
            level1 = 8
        elif round(mean(player1.player),2) >= 0.95 and round(mean(player1.player),2) < 1.0:
            level1 = 8.5
        elif round(mean(player1.player),2) >= 1.0 and round(mean(player1.player),2) < 1.05:
            level1 = 8.5
        elif round(mean(player1.player),2) >= 1.05 and round(mean(player1.player),2) < 1.1:
            level1 = 9
        elif round(mean(player1.player),2) >= 1.2:
            level1 = 9
        else:
            level1 = -5

        if round(mean(player1.player2),2) >= 0.2 and round(mean(player1.player2),2) < 0.3:
            level1_next = -1
        elif round(mean(player1.player2),2) >= 0.3 and round(mean(player1.player2),2) < 0.4:
            level1_next = -0.5
        elif round(mean(player1.player2),2) >= 0.4 and round(mean(player1.player2),2) < 0.5:
            level1_next = 0
        elif round(mean(player1.player2),2) >= 0.5 and round(mean(player1.player2),2) < 0.6:
            level1_next = 0.5
        elif round(mean(player1.player2),2) >= 0.6 and round(mean(player1.player2),2) < 0.7:
            level1_next = 1
        elif round(mean(player1.player2),2) >= 0.7 and round(mean(player1.player2),2) < 0.8:
            level1_next = 1.5
        elif round(mean(player1.player2),2) >= 0.8:
            level1_next = 2
        else:
            level1_next = -1.5

        if round(mean(player2.player),2) >= 0.2 and round(mean(player2.player),2) < 0.25:
            level2 = -4
        elif round(mean(player2.player),2) >= 0.25 and round(mean(player2.player),2) < 0.3:
            level2 = -3
        elif round(mean(player2.player),2) >= 0.3 and round(mean(player2.player),2) < 0.35:
            level2 = -2
        elif round(mean(player2.player),2) >= 0.35 and round(mean(player2.player),2) < 0.4:
            level2 = -1
        elif round(mean(player2.player),2) >= 0.4 and round(mean(player2.player),2) < 0.45:
            level2 = 0
        elif round(mean(player2.player),2) >= 0.45 and round(mean(player2.player),2) < 0.5:
            level2 = 1
        elif round(mean(player2.player),2) >= 0.5 and round(mean(player2.player),2) < 0.55:
            level2 = 2
        elif round(mean(player2.player),2) >= 0.55 and round(mean(player2.player),2) < 0.6:
            level2 = 3
        elif round(mean(player2.player),2) >= 0.6 and round(mean(player2.player),2) < 0.65:
            level2 = 4
        elif round(mean(player2.player),2) >= 0.65 and round(mean(player2.player),2) < 0.7:
            level2 = 5
        elif round(mean(player2.player),2) >= 0.7 and round(mean(player2.player),2) < 0.75:
            level2 = 6
        elif round(mean(player2.player),2) >= 0.75 and round(mean(player2.player),2) < 0.8:
            level2 = 7
        elif round(mean(player2.player),2) >= 0.8 and round(mean(player2.player),2) < 0.85:
            level2 = 7.5
        elif round(mean(player2.player),2) >= 0.85 and round(mean(player2.player),2) < 0.9:
            level2 = 8
        elif round(mean(player2.player),2) >= 0.9 and round(mean(player2.player),2) < 0.95:
            level2 = 8
        elif round(mean(player2.player),2) >= 0.95 and round(mean(player2.player),2) < 1.0:
            level2 = 8.5
        elif round(mean(player2.player),2) >= 1.0 and round(mean(player2.player),2) < 1.05:
            level2 = 8.5
        elif round(mean(player2.player),2) >= 1.05 and round(mean(player2.player),2) < 1.1:
            level2 = 9.0
        elif round(mean(player2.player),2) >= 1.2:
            level2 = 9.0
        else:
            level2 = -5

        if round(mean(player2.player2),2) >= 0.2 and round(mean(player2.player2),2) < 0.3:
            level2_next = -1
        elif round(mean(player2.player2),2) >= 0.3 and round(mean(player2.player2),2) < 0.4:
            level2_next = -0.5
        elif round(mean(player2.player2),2) >= 0.4 and round(mean(player2.player2),2) < 0.5:
            level2_next = 0
        elif round(mean(player2.player2),2) >= 0.5 and round(mean(player2.player2),2) < 0.6:
            level2_next = 0.5
        elif round(mean(player2.player2),2) >= 0.6 and round(mean(player2.player2),2) < 0.7:
            level2_next = 1
        elif round(mean(player2.player2),2) >= 0.7 and round(mean(player2.player2),2) < 0.8:
            level2_next = 1.5
        elif round(mean(player2.player2),2) >= 0.8:
            level2_next = 2
        else:
            level2_next = -1.5

        if player1.team_attack > player2.team_attack + 6:
            p1 += 2.0
        elif player1.team_attack >= player2.team_attack + 5:
            p1 += 1.5
        elif player1.team_attack >= player2.team_attack + 3:
            p1 += 1
        elif player1.team_attack == player2.team_attack + 2:
            p1 += 0.5


        if player1.team_attack + 6 < player2.team_attack:
            p2 += 2.0
        elif player1.team_attack + 5 <= player2.team_attack:
            p2 += 1.5
        elif player1.team_attack + 3 <= player2.team_attack:
            p2 += 1
        elif player1.team_attack + 2 == player2.team_attack:
            p2 += 0.5

        if player1.team_defence > player2.team_defence + 3:
            p1 += 1

        if player1.team_defence >= 20:
            p1 += 3.5
        elif player1.team_defence >= 19:
            p1 += 3.0
        elif player1.team_defence >=18:
            p1 += 2.5
        elif player1.team_defence >= 16:
            p1 += 2.0
        elif player1.team_defence >=14:
            p1 += 1.5
        elif player1.team_defence >= 12:
            p1 += 1.0
        elif player1.team_defence >= 10:
            p1 += 0.5
        elif player1.team_defence >= 8:
            p1 += 0.0
        elif player1.team_defence >= 7:
            p1 -= 0.5
        elif player1.team_defence >= 6:
            p1 -= 1.0
        elif player1.team_defence >= 5:
            p1 -= 1.5
        elif player1.team_defence >= 4:
            p1 -= 2.0
        elif player1.team_defence >= 3:
            p1 -= 2.5
        elif player1.team_defence >= 2:
            p1 -= 3.0
        elif player1.team_defence >= 0:
            p1 -= 3.5

        if player1.team_defence + 3 < player2.team_defence:
            p2 += 1

        if player2.team_defence >= 20:
            p2 += 3.5
        elif player2.team_defence >= 19:
            p2 += 3.0
        elif player2.team_defence >= 18:
            p2 += 2.5
        elif player2.team_defence >= 16:
            p2 += 2.0
        elif player2.team_defence >= 14:
            p2 += 1.5
        elif player2.team_defence >= 12:
            p2 += 1.0
        elif player2.team_defence >= 10:
            p2 += 0.5
        elif player2.team_defence >= 8:
            p2 += 0.0
        elif player2.team_defence >= 7:
            p2 -= 0.5
        elif player2.team_defence >= 6:
            p2 -= 1.0
        elif player2.team_defence >= 5:
            p2 -= 1.5
        elif player2.team_defence >= 4:
            p2 -= 2.0
        elif player2.team_defence >= 3:
            p2 -= 2.5
        elif player2.team_defence >= 2:
            p2 -= 3.0
        elif player2.team_defence >= 0:
            p2 -= 3.5


        if player1.team_attack2 > player2.team_attack2:
            p1_next += 0.5
        elif player1.team_attack2 < player2.team_attack2:
            p2_next += 0.5
        if player1.team_defence2 > player2.team_defence2:
            p1_next += 1
        elif player1.team_defence2 < player2.team_defence2:
            p2_next += 1

        p1 += level1
        captain1 = p1
        p1 += p1_next
        p1 += level1_next
        p2 += level2
        captain2 = p2
        p2 += p2_next
        p2 += level2_next
        bonus1 = 0
        bonus2 = 0
        if sum(player1.last) > sum(player2.last):
            bonus2 = 0.5
        elif sum(player1.last) < sum(player2.last):
            bonus1 = 0.5
        print(f'\n{player1}: {p1:.1f} | Bonus: {bonus1:.1f} | Captain: {captain1:.1f} | Difference: {(sum(player1.player)/len(player1.player) -sum(player2.player)/len(player2.player))*100:.2f} |')
        print(f'{player2}: {p2:.1f} | Bonus: {bonus2:.1f} | Captain: {captain2:.1f}')

class Amad(Fpl):
    #10
    play = 'a'
    player = [0.60, 0.21, 0.67, 0.07, 0.69, 0.43, 0.74, 0.01] if play == 'h' else [0.24, 0.00, 0.74, 0.38, 0.01, 0.16, 0.64, 0.19]
    point = [8, 2, 2, 2, 5, 2, 2, 2] if play == 'h' else [8, 1, 13, 9, 3, 2, 2, 3]
    last = [3, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def nottingham'][opponent])

    #11
    play2 = 'a'
    player2 = [0.60, 0.21, 0.67, 0.07, 0.69, 0.43, 0.74, 0.01] if play2 == 'h' else [0.24, 0.00, 0.74, 0.38, 0.01, 0.16, 0.64, 0.19]
    point2 = [8, 2, 2, 2, 5, 2, 2, 2] if play2 == 'h' else [8, 1, 13, 9, 3, 2, 2, 3]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def spurs'][opponent2])


    team_attack = sum(clubs['manu'][play])
    team_attack2 = sum(clubs['manu'][play2])
    def __repr__(self):
        return 'Amad     '


class Bowen(Fpl):
    #10
    play = 'h'
    player = [0.13, 0.20, 0.58, 0.19, 0.20, 0.14, 0.47, 0.09] if play == 'h' else [0.43, 0.30, 0.28, 0.24, 0.11, 0.21, 0.01, 0.73]
    point = [2, 9, 9, 8, 2, 2, 9, 2] if play == 'h' else [2, 8, 13, 2, 9, 9, 2, 5]
    last = [2, 5]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def newcastle'][opponent])

    #11
    play2 = 'h'
    player2 = [0.13, 0.20, 0.58, 0.19, 0.20, 0.14, 0.47, 0.09] if play2 == 'h' else [0.43, 0.30, 0.28, 0.24, 0.11, 0.21, 0.01, 0.73]
    point2 = [2, 9, 9, 8, 2, 2, 9, 2] if play2 == 'h' else [2, 8, 13, 2, 9, 9, 2, 5]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def burnley'][opponent2])

    team_attack = sum(clubs['west ham'][play])
    team_attack2 = sum(clubs['west ham'][play2])
    def __repr__(self):
        return 'Bowen    '



class Bruno(Fpl):
    #10
    play = 'a'
    player = [0.69, 0.56, 0.79, 0.45, 0.42, 0.90, 0.47, 0.57] + [1.13] if play == 'h' else [0.41, 0.41, 0.06, 0.07, 0.86, 0.34, 0.05, 0.32] + [1.13]
    point = [2, 2, 7, 2, 5, 10, 2, 2] + [8] if play == 'h' else [17, 2, 2, 2, 2, 2, 2, 8] + [8]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def nottingham'][opponent])

    #11
    play2 = 'a'
    player2 = [0.69, 0.56, 0.79, 0.45, 0.42, 0.90, 0.47, 0.57] + [1.13]  if play2 == 'h' else [0.41, 0.41, 0.06, 0.07, 0.86, 0.34, 0.05, 0.32] + [1.13]
    point2 = [2, 2, 7, 2, 5, 10, 2, 2] + [8] if play2 == 'h' else [2, 10, 17, 2, 2, 2, 2, 8] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def spurs'][opponent2])

    team_attack = sum(clubs['manu'][play])
    team_attack2 = sum(clubs['manu'][play2])
    def __repr__(self):
        return 'Bruno    '


class Raul(Fpl):
    #34
    play = 'a'
    player = [0.36, 1.87, 0.08, 0.55, 0.11, 0.07, 0.03, 0.01] if play == 'h' else [0.21, 0.60, 0.19, 0.51, 0.50, 0.58, 0.16, 0.05]
    point = [9, 13, 2, 5, 2, 2, 2, 1] if play == 'h' else [1, 2, 8, 2, 8, 2, 1, 1]
    last = [1, 1]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def sunderland'][opponent])

    #35
    play2 = 'a'
    player2 = [0.36, 1.87, 0.08, 0.55, 0.11, 0.07, 0.03, 0.01] if play2 == 'h' else [0.60, 0.19, 0.51, 0.50, 0.58, 0.16, 0.05, 0.24]
    point2 = [9, 13, 2, 5, 2, 2, 2, 1] if play2 == 'h' else [1, 2, 8, 2, 8, 2, 1, 3]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def aston villa'][opponent2])

    team_attack = sum(clubs['fulham'][play])
    team_attack2 = sum(clubs['fulham'][play2])
    def __repr__(self):
        return 'Raul     '



class Asensio(Fpl):
    #38
    play = 'a'
    player = [0.40, 0.45, 0.01, 1.11, 0.33, 0.67, 0.11, 0.33] if play == 'h' else [0.40, 0.01, 0.00, 0.40, 1.04, 0.00, 0.11, 0.02]
    point = [6, 1, 2, 15, 1, 2, 1, 2] if play == 'h' else [6, 1, 0, 12, 2, 1, 2, 1]
    last = [1, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def manu'][opponent])

    #38
    play2 = 'a'
    player2 = [0.40, 0.45, 0.01, 1.11, 0.33, 0.67, 0.11, 0.33] if play2 == 'h' else [0.40, 0.01, 0.00, 0.40, 2.04, 0.00, 0.11, 0.02]
    point2 = [6, 1, 2, 15, 1, 2, 1, 2] if play2 == 'h' else [6, 1, 0, 12, 2, 1, 2, 1]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def manu'][opponent2])

    team_attack = sum(clubs['aston villa'][play])
    team_attack2 = sum(clubs['aston villa'][play2])
    def __repr__(self):
        return 'Asensio'


class Rashford(Fpl):
    #37
    play = 'h'
    player = [0.24, 0.02, 0.46, 0.92, 0.13, 1.00, 0.72, 0.01] if play == 'h' else [0.19, 0.02, 0.29, 0.00, 0.00, 0.58, 0.24, 1.54]
    point = [2, 1, 14, 7, 2, 9, 1, 1] if play == 'h' else [2, 1, 8, 1, 1, 8, 3, 8]
    last = [1, 8]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def spurs'][opponent])

    #38
    play2 = 'a'
    player2 = [0.24, 0.02, 0.46, 0.92, 0.13, 1.00, 0.72, 0.01] if play2 == 'h' else [0.19, 0.02, 0.29, 0.00, 0.00, 0.58, 0.24, 1.54]
    point2 = [6, 2, 1, 14, 7, 2, 9, 1] if play2 == 'h' else [2, 1, 8, 1, 1, 8, 3, 8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def manu'][opponent2])

    team_attack = sum(clubs['aston villa'][play])
    team_attack2 = sum(clubs['aston villa'][play2])
    def __repr__(self):
        return 'Rashfi   '

class Rogers(Fpl):
    #10
    play = 'a'
    player = [0.46, 0.79, 0.44, 0.05, 0.08, 0.06, 0.32, 0.07] if play == 'h' else [0.08, 0.11, 0.28, 0.01, 0.22, 0.10, 0.27, 0.04]
    point = [6, 3, 6, 3, 2, 5, 5, 2] if play == 'h' else [6, 1, 6, 1, 2, 3, 2, 7]
    last = [7, 2]

    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def liverpool'][opponent])

    #11
    play2 = 'h'
    player2 = [0.46, 0.79, 0.44, 0.05, 0.08, 0.06, 0.32, 0.07] if play2 == 'h' else [0.08, 0.11, 0.28, 0.01, 0.22, 0.10, 0.27, 0.04]
    point2 = [6, 3, 6, 3, 2, 5, 5, 2] if play2 == 'h' else [6, 1, 6, 1, 2, 3, 2, 7]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def bournemouth'][opponent2])

    team_attack = sum(clubs['aston villa'][play])
    team_attack2 = sum(clubs['aston villa'][play2])
    def __repr__(self):
        return 'Rogers   '


class Watkins(Fpl):
    #10
    play = 'a'
    player = [0.51, 0.22, 0.59, 0.45, 0.68, 0.31, 0.29, 0.20] if play == 'h' else [0.01, 0.28, 0.01, 0.38, 0.05, 0.04, 0.00, 0.08]
    point = [12, 2, 5, 2, 2, 8, 2, 2] if play == 'h' else [9, 1, 7, 9, 2, 2, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def liverpool'][opponent])

    #11
    play2 = 'h'
    player2 = [0.51, 0.22, 0.59, 0.45, 0.68, 0.31, 0.29, 0.20]  if play2 == 'h' else [0.01, 0.28, 0.01, 0.38, 0.05, 0.04, 0.00, 0.08]
    point2 = [2, 2, 5, 2, 2, 8, 2, 2] if play2 == 'h' else [9, 1, 7, 9, 2, 2, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def bournemouth'][opponent2])

    team_attack = sum(clubs['aston villa'][play])
    team_attack2 = sum(clubs['aston villa'][play2])
    def __repr__(self):
        return 'Watkins  '

class Marmu(Fpl):
    #09
    play = 'a'
    player = [0.87, 0.25, 1.49, 1.29, 0.43, 0.15, 0.36, 0.66] if play == 'h' else [0.07, 0.01, 0.17, 0.70, 0.13, 0.37, 0.12, 0.49]
    point = [17, 12, 9, 7, 2, 2, 8, 2] if play == 'h' else [2, 2, 2, 2, 2, 2, 2, 7]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def aston villa'][opponent])

    #10
    play2 = 'h'
    player2 = [0.87, 0.25, 1.49, 1.29, 0.43, 0.15, 0.36, 0.66] if play2 == 'h' else [0.07, 0.01, 0.17, 0.70, 0.13, 0.37, 0.12, 0.49]
    point2 = [17, 12, 9, 7, 2, 8, 2] if play2 == 'h' else [10, 2, 2, 2, 2, 2, 2, 7]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def bournemouth'][opponent2])

    team_attack = sum(clubs['man city'][play])
    team_attack2 = sum(clubs['man city'][play2])
    def __repr__(self):
        return 'Marmou   '


class Haaland(Fpl):
    #10
    play = 'h'
    player = [0.36, 0.53, 0.98, 0.17, 0.77, 1.06, 1.41, 1.00] + [1.13] if play == 'h' else [0.18, 0.26, 0.98, 1.26, 1.40, 0.53, 0.30, 0.24] + [1.13]
    point = [12, 5, 7, 2, 2, 9, 16, 13] + [8] if play == 'h' else [2, 2, 6, 9, 9, 9, 8, 2] + [8]
    last = [13, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def bournemouth'][opponent])

    #11
    play2 = 'h'
    player2 = [0.36, 0.53, 0.98, 0.17, 0.77, 1.06, 1.41, 1.00] + [1.13]  if play2 == 'h' else [0.18, 0.26, 0.98, 1.26, 1.40, 0.53, 0.30, 0.24] + [1.13]
    point2 = [12, 5, 7, 2, 2, 9, 16, 13] + [8] if play2 == 'h' else [2, 2, 6, 9, 9, 9, 8, 2] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def liverpool'][opponent2])

    team_attack = sum(clubs['man city'][play])
    team_attack2 = sum(clubs['man city'][play2])

    def __repr__(self):
        return 'Haaland  '


class Foden(Fpl):
    #10
    play = 'h'
    player = [0.31, 0.40, 0.40, 0.40, 0.20, 0.17, 0.49, 0.64] if play == 'h' else [0.06, 0.01, 0.27, 0.27, 0.01, 0.30, 0.30, 0.30, 0.57]
    point = [2, 12, 4, 4, 2, 2, 2, 2] if play == 'h' else [2, 2, 3, 2, 3, 3, 3, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def bournemouth'][opponent])

    #11
    play2 = 'h'
    player2 = [0.31, 0.40, 0.40, 0.40, 0.20, 0.17, 0.49, 0.64] if play2 == 'h' else [0.06, 0.01, 0.27, 0.27, 0.01, 0.30, 0.30, 0.30, 0.57]
    point2 = [2, 12, 4, 4, 2, 2, 2, 2] if play2 == 'h' else [2, 2, 3, 2, 3, 3, 3, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def liverpool'][opponent2])

    team_attack = sum(clubs['man city'][play])
    team_attack2 = sum(clubs['man city'][play2])
    def __repr__(self):
        return 'Foden    '


class Reijnders(Fpl):
    #10
    play = 'h'
    player = [0.40, 0.40, 0.40, 0.40, 0.08, 0.37, 0.20, 0.38] if play == 'h' else [0.30, 0.30, 0.30, 0.34, 0.14, 0.10, 0.24, 0.10]
    point = [4, 4, 4, 4, 2, 3, 2, 2] if play == 'h' else [3, 3, 3, 10, 2, 9, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def bournemouth'][opponent])

    #11
    play2 = 'h'
    player2 = [0.40, 0.40, 0.40, 0.33, 0.08, 0.37, 0.20, 0.38] if play2 == 'h' else [0.30, 0.30, 0.30, 0.34, 0.14, 0.10, 0.24, 0.10]
    point2 = [4, 4, 4, 4, 2, 3, 2, 2] if play2 == 'h' else [3, 3, 3, 3, 10, 2, 9, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def liverpool'][opponent2])

    team_attack = sum(clubs['man city'][play])
    team_attack2 = sum(clubs['man city'][play2])
    def __repr__(self):
        return 'Rei      '



class Savio(Fpl):
    #23
    play = 'h'
    player = [0.70, 0.20, 0.85, 0.34, 0.94, 0.28, 0.56, 0.74] if play == 'h' else [0.70, 0.40, 1.17, 0.62, 0.33, 0.66, 0.46, 0.00]
    point = [8, 9, 1, 7, 6, 2, 3, 13] if play == 'h' else [4, 7, 1, 3, 2, 14, 5, 2]
    last = [5, 0]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def chelsea'][opponent])

    #24
    play2 = 'a'
    player2 = [0.77, 0.66, 0.55, 0.90, 0.55, 0.44, 0.85, 0.77] if play2 == 'h' else [0.70, 0.40, 1.17, 0.62, 0.33, 0.66, 0.46, 0.00]
    point2 = [8, 9, 1, 7, 6, 2, 3, 13] if play2 == 'h' else [4, 7, 1, 3, 2, 14, 5, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def arsenal'][opponent2])

    team_attack = sum(clubs['man city'][play])
    team_attack2 = sum(clubs['man city'][play2])
    def __repr__(self):
        return 'Savio    '

class Beto(Fpl):
    #34
    play = 'a'
    player = [0.40, 0.40, 0.64, 0.67, 0.51, 0.12, 0.01, 0.06] if play == 'h' else [0.40, 0.40, 0.04, 0.56, 0.63, 0.71, 0.31, 0.03]
    point = [4, 4, 13, 8, 6, 2, 2, 1] if play == 'h' else [4, 4, 2, 8, 2, 2, 1, 1]
    last = [1, 1]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def chelsea'][opponent])

    #35
    play2 = 'h'
    player2 = [0.40, 0.40, 0.64, 0.67, 0.51, 0.12, 0.01, 0.06] if play2 == 'h' else [0.40, 0.40, 0.04, 0.56, 0.63, 0.71, 0.31, 0.03]
    point2 = [6, 6, 6, 13, 8, 2, 2, 1] if play2 == 'h' else [6, 6, 2, 8, 2, 2, 1, 1]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def leeds'][opponent2])

    team_attack = sum(clubs['everton'][play])
    team_attack2 = sum(clubs['everton'][play2])
    def __repr__(self):
        return 'Beto     '


class Ndiaye(Fpl):
    #10
    play = 'a'
    player = [0.33, 0.20, 0.06, 0.73, 0.21, 0.19, 0.53, 0.73] + [1.13] if play == 'h' else [0.56, 0.63, 0.71, 0.31, 0.46, 0.02, 0.61, 0.16] + [1.13]
    point = [4, 2, 2, 8, 5, 2, 2, 2] + [8] if play == 'h' else [8, 2, 2, 1, 2, 2, 7, 6] + [8]
    last = [7, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def sunderland'][opponent])

    #10
    play2 = 'h'
    player2 = [0.33, 0.20, 0.06, 0.73, 0.21, 0.19, 0.53, 0.73] + [1.13] if play2 == 'h' else [0.01, 0.25, 0.03, 0.79, 0.46, 0.02, 0.61, 0.16] + [1.13]
    point2 = [4, 2, 2, 8, 5, 2, 2, 2] + [8] if play2 == 'h' else [2, 9, 2, 8, 2, 2, 7, 6] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def fulham'][opponent2])

    team_attack = sum(clubs['everton'][play])
    team_attack2 = sum(clubs['everton'][play2])
    def __repr__(self):
        return 'Ndiaye   '


class Dewsbury_Hall(Fpl):
    #10
    play = 'a'
    player = [0.40, 0.40, 0.40, 0.40, 0.17, 0.32, 0.18, 0.75] if play == 'h' else [0.30, 0.30, 0.30, 0.30, 0.24, 0.65, 0.26, 0.03]
    point = [4, 4, 4, 4, 2, 3, 2, 2] if play == 'h' else [3, 3, 3, 3, 2, 12, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def sunderland'][opponent])

    #11
    play2 = 'h'
    player2 = [0.40, 0.40, 0.40, 0.40, 0.17, 0.32, 0.18, 0.75]  if play2 == 'h' else [0.30, 0.30, 0.30, 0.30, 0.24, 0.65, 0.26, 0.03]
    point2 = [4, 4, 4, 4, 2, 3, 2, 2] if play2 == 'h' else [3, 3, 3, 3, 3, 2, 12, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def fulham'][opponent2])

    team_attack = sum(clubs['everton'][play])
    team_attack2 = sum(clubs['everton'][play2])
    def __repr__(self):
        return 'Dew      '


class Paqueta(Fpl):
    #10
    play = 'h'
    player = [0.40, 0.40, 0.40, 0.40, 0.16, 0.26, 0.11, 0.12] + [1.13] if play == 'h' else [0.30, 0.30, 0.30, 0.08, 0.41, 0.30, 0.35, 0.19] + [1.13]
    point = [4, 4, 4, 4, 9, 2, 2, 2] + [8] if play == 'h' else [3, 3, 3, 2, 5, 4, 2, 2] + [8]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def newcastle'][opponent])

    #11
    play2 = 'h'
    player2 = [0.40, 0.40, 0.40, 0.40, 0.16, 0.26, 0.11, 0.12] + [1.13]  if play2 == 'h' else [0.30, 0.30, 0.30, 0.08, 0.41, 0.30, 0.35, 0.19] + [1.13]
    point2 = [4, 4, 4, 4, 9, 2, 2, 2] + [8] if play2 == 'h' else [3, 3, 3, 2, 5, 4, 2, 2] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def burnley'][opponent2])

    team_attack = sum(clubs['west ham'][play])
    team_attack2 = sum(clubs['west ham'][play2])
    def __repr__(self):
        return 'Paqueta  '


class Xavi(Fpl):
    #10
    play = 'h'
    player = [0.40, 0.40, 0.40, 0.40, 0.40, 0.40, 0.24, 0.03] if play == 'h' else [0.30, 0.30, 0.30, 0.30, 0.11, 0.31, 0.17, 0.02]
    point = [4, 4, 4, 4, 4, 4, 2, 2] if play == 'h' else [3, 3, 3, 3, 6, 2, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def chelsea'][opponent])

    #11
    play2 = 'h'
    player2 = [0.40, 0.40, 0.40, 0.40, 0.40, 0.40, 0.24, 0.03]  if play2 == 'h' else [0.30, 0.30, 0.30, 0.30, 0.11, 0.31, 0.17, 0.02]
    point2 = [4, 4, 4, 4, 4, 4, 2, 2] if play2 == 'h' else [3, 3, 3, 3, 6, 2, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def manu'][opponent2])

    team_attack = sum(clubs['spurs'][play])
    team_attack2 = sum(clubs['spurs'][play2])
    def __repr__(self):
        return 'Xavi     '



class Grealish(Fpl):
    #10
    play = 'a'
    player = [1.08, 0.20, 0.06, 0.71, 0.39, 0.15, 0.49, 0.24] if play == 'h' else [0.04, 0.56, 0.63, 0.41, 0.31, 0.46, 0.87, 0.11]
    point = [9, 2, 2, 11, 3, 2, 10, 2] if play == 'h' else [2, 8, 2, 2, 1, 2, 10, 1]
    last = [10, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def sunderland'][opponent])

    #11
    play2 = 'h'
    player2 = [1.08, 0.20, 0.06, 0.71, 0.39, 0.15, 0.49, 0.24] if play2 == 'h' else [0.03, 0.01, 0.25, 0.43, 0.79, 0.46, 0.87, 0.11]
    point2 = [9, 2, 2, 11, 3, 2, 10, 2] if play2 == 'h' else [2, 2, 9, 2, 8, 2, 10, 1]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def fulham'][opponent2])

    team_attack = sum(clubs['everton'][play])
    team_attack2 = sum(clubs['everton'][play2])
    def __repr__(self):
        return 'Greal    '


class Cunha(Fpl):
    #10
    play = 'a'
    player = [0.69, 0.44, 0.69, 0.27, 0.46, 0.45, 0.39, 0.39] if play == 'h' else [0.50, 0.53, 0.95, 0.14, 0.18, 0.41, 0.38, 0.12]
    point = [7, 2, 7, 2, 2, 2, 2, 8] if play == 'h' else [2, 9, 9, 8, 2, 2, 2, 2]
    last = [2, 8]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def nottingham'][opponent])

    #11
    play2 = 'a'
    player2 = [0.69, 0.44, 0.69, 0.27, 0.46, 0.45, 0.39, 0.39] if play2 == 'h' else [0.50, 0.53, 0.95, 0.14, 0.18, 0.41, 0.38, 0.12]
    point2 = [7, 2, 7, 2, 2, 2, 2, 8] if play2 == 'h' else [2, 9, 9, 8, 2, 2, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def spurs'][opponent2])

    team_attack = sum(clubs['manu'][play])
    team_attack2 = sum(clubs['manu'][play2])
    def __repr__(self):
        return 'Cunha    '


class Sesko(Fpl):
    #10
    play = 'a'
    player = [0.27, 0.46, 0.61, 0.27, 0.01, 0.90, 0.30, 0.22] if play == 'h' else [0.50, 0.53, 0.95, 0.14, 0.18, 0.04, 0.03, 0.03]
    point = [2, 2, 2, 1, 1, 8, 9, 4] if play == 'h' else [2, 9, 9, 8, 2, 2, 2, 2]
    last = [2, 4]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def nottingham'][opponent])

    #11
    play2 = 'a'
    player2 = [0.27, 0.46, 0.61, 0.27, 0.01, 0.90, 0.30, 0.22] if play2 == 'h' else [0.50, 0.53, 0.95, 0.14, 0.18, 0.04, 0.03, 0.03]
    point2 = [2, 2, 2, 1, 1, 8, 9, 4] if play2 == 'h' else [2, 9, 9, 8, 2, 2, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def spurs'][opponent2])

    team_attack = sum(clubs['manu'][play])
    team_attack2 = sum(clubs['manu'][play2])
    def __repr__(self):
        return 'Sesko    '


class Arias(Fpl):
    #06
    play = 'a'
    player = [0.47, 0.49, 0.44, 0.49, 0.47, 0.46, 0.06, 0.06] if play == 'h' else [0.49, 0.40, 0.43, 0.45, 0.44, 0.48, 0.14, 0.04]
    point = [2, 7, 2, 7, 2, 2, 2, 2] if play == 'h' else [2, 2, 9, 5, 8, 2, 1, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def spurs'][opponent])

    #07
    play2 = 'h'
    player2 = [0.17, 0.69, 0.44, 0.69, 0.27, 0.46, 0.06, 0.06] if play2 == 'h' else [0.49, 0.40, 0.43, 0.45, 0.44, 0.48, 0.14, 0.04]
    point2 = [2, 7, 2, 7, 2, 2, 2, 2] if play2 == 'h' else [2, 2, 9, 5, 8, 2, 1, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def brighton'][opponent2])

    team_attack = sum(clubs['wolves'][play])
    team_attack2 = sum(clubs['wolves'][play2])
    def __repr__(self):
        return 'Arias    '


class Elanga(Fpl):
    #09
    play = 'h'
    player = [0.03, 0.16, 0.11, 0.01, 0.37, 0.24, 0.07, 0.03] if play == 'h' else [0.18, 0.08, 0.26, 0.62, 0.65, 0.01, 0.00, 0.02]
    point = [3, 3, 11, 1, 7, 2, 2, 2] if play == 'h' else [2, 4, 2, 5, 3, 2, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def fulham'][opponent])

    #10
    play2 = 'a'
    player2 = [0.03, 0.16, 0.11, 0.01, 0.37, 0.24, 0.07, 0.03] if play2 == 'h' else  [0.18, 0.08, 0.26, 0.62, 0.65, 0.01, 0.00, 0.02]
    point2 = [3, 3, 11, 1, 7, 2, 2, 2] if play2 == 'h' else [2, 4, 2, 5, 2, 2, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def west ham'][opponent2])

    team_attack = sum(clubs['newcastle'][play])
    team_attack2 = sum(clubs['newcastle'][play2])
    def __repr__(self):
        return 'Elanga   '



class Woltemade(Fpl):
    #10
    play = 'a'
    player = [0.40, 0.40, 0.40, 0.40, 0.28, 0.31, 0.70, 0.40] if play == 'h' else [0.30, 0.30, 0.30, 0.30, 0.30, 0.30, 0.02, 0.78]
    point = [4, 4, 4, 4, 9, 7, 6, 2] if play == 'h' else [3, 3, 3, 3, 3, 3, 2, 8]
    last = [8, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def west ham'][opponent])

    #11
    play2 = 'a'
    player2 = [0.40, 0.40, 0.40, 0.40, 0.28, 0.31, 0.70, 0.40] if play2 == 'h' else  [0.30, 0.30, 0.30, 0.30, 0.30, 0.30, 0.02, 0.78]
    point2 = [4, 4, 4, 4, 9, 7, 6, 2] if play2 == 'h' else [3, 3, 3, 3, 3, 3, 2, 8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def brentford'][opponent2])

    team_attack = sum(clubs['newcastle'][play])
    team_attack2 = sum(clubs['newcastle'][play2])
    def __repr__(self):
        return 'Woltemade'


class Gibbs(Fpl):
    #10
    play = 'h'
    player = [0.10, 0.11, 0.41, 0.01, 0.66, 0.23, 0.16, 0.70] if play == 'h' else [0.33, 0.03, 1.37, 0.21, 0.05, 0.13, 0.20, 0.15]
    point = [2, 2, 13, 2, 5, 2, 2, 2] if play == 'h' else  [2, 2, 11, 2, 2, 2, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def manu'][opponent])

    #11
    play2 = 'h'
    player2 = [0.10, 0.11, 0.41, 0.01, 0.66, 0.23, 0.16, 0.70] if play2 == 'h' else  [0.33, 0.03, 1.37, 0.21, 0.05, 0.13, 0.20, 0.15]
    point2 = [2, 2, 13, 2, 5, 2, 2, 2] if play2 == 'h' else [2, 2, 11, 2, 2, 2, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def leeds'][opponent2])

    team_attack = sum(clubs['nottingham'][play])
    team_attack2 = sum(clubs['nottingham'][play2])
    def __repr__(self):
        return 'Gibbs    '


class Hudson(Fpl):
    #34
    play = 'h'
    player = [0.26, 0.10, 0.08, 0.09, 0.13, 0.08, 0.19, 0.00] if play == 'h' else [0.04, 0.20, 0.66, 0.09, 0.29, 0.27, 0.18, 0.02]
    point = [3, 2, 3, 2, 6, 3, 10, 0] if play == 'h' else [5, 3, 6, 8, 3, 2, 2, 2]
    last = [0, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def brentford'][opponent])

    #35
    play2 = 'a'
    player2 = [0.26, 0.10, 0.08, 0.09, 0.13, 0.08, 0.19, 0.00] if play2 == 'h' else [0.04, 0.20, 0.66, 0.09, 0.29, 0.27, 0.18, 0.02]
    point2 = [3, 2, 3, 2, 6, 3, 10, 0] if play2 == 'h' else [2, 5, 3, 6, 8, 3, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def crystal p'][opponent2])

    team_attack = sum(clubs['nottingham'][play])
    team_attack2 = sum(clubs['nottingham'][play2])
    def __repr__(self):
        return 'Hudson   '


class Wood(Fpl):
    #10
    play = 'h'
    player = [1.42, 0.16, 0.26, 0.74, 0.96, 0.96, 0.41, 0.78] + [1.13] if play == 'h' else [0.17, 0.36, 0.29, 0.33, 0.29, 0.04, 0.41, 0.00] + [1.13]
    point = [13, 2, 2, 8, 2, 13, 2, 2] + [8] if play == 'h' else [2, 8, 2, 2, 2, 2, 2, 2] + [8]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def manu'][opponent])

    #11
    play2 = 'h'
    player2 = [1.42, 0.16, 0.26, 0.74, 0.96, 0.96, 0.41, 0.78] + [1.13] if play2 == 'h' else [0.17, 0.36, 0.29, 0.33, 0.29, 0.04, 0.41, 0.00] + [1.13]
    point2 = [13, 2, 2, 8, 2, 13, 2, 2] + [8] if play2 == 'h' else [2, 8, 2, 2, 2, 2, 2, 2] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def leeds'][opponent2])

    team_attack = sum(clubs['nottingham'][play])
    team_attack2 = sum(clubs['nottingham'][play2])
    def __repr__(self):
        return 'Wood     '


class Larsen(Fpl):
    #08
    play = 'a'
    player = [0.54, 0.69, 0.04, 0.25, 0.48, 0.15, 0.32, 0.06] if play == 'h' else [0.24, 0.12, 0.76, 0.00, 0.00, 0.22, 0.11, 0.09]
    point = [2, 9, 8, 2, 11, 2, 2, 2] if play == 'h' else [1, 5, 2, 2, 2, 6, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'


    team_defence = sum(defence['def sunderland'][opponent])

    #09
    play2 = 'h'
    player2 = [0.54, 0.69, 0.04, 0.25, 0.48, 0.15, 0.32, 0.06] if play2 == 'h' else [0.24, 0.12, 0.76, 0.00, 0.00, 0.22, 0.11, 0.09]
    point2 = [2, 9, 8, 2, 11, 2, 2, 2] if play2 == 'h' else [2, 6, 1, 5, 2, 2, 2, 6]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def burnley'][opponent2])

    team_attack = sum(clubs['wolves'][play])
    team_attack2 = sum(clubs['wolves'][play2])
    def __repr__(self):
        return 'Larsen   '


class Mitoma(Fpl):
    #10
    play = 'h'
    player = [0.23, 0.71, 0.05, 0.29, 0.65, 0.11, 0.12, 0.16] if play == 'h' else [0.96, 0.46, 0.04, 0.72, 0.67, 0.24, 0.40, 0.02]
    point = [10, 2, 2, 2, 7, 2, 2, 2] if play == 'h' else [8, 1, 2, 6, 7, 2, 7, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def leeds'][opponent])

    #11
    play2 = 'a'
    player2 = [0.23, 0.71, 0.05, 0.29, 0.65, 0.11, 0.12, 0.16] if play2 == 'h' else [0.96, 0.46, 0.04, 0.72, 0.67, 0.24, 0.40, 0.02]
    point2 = [10, 2, 2, 2, 7, 2, 2, 2] if play2 == 'h' else [8, 1, 2, 6, 7, 2, 7, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def crystal p'][opponent2])

    team_attack = sum(clubs['brighton'][play])
    team_attack2 = sum(clubs['brighton'][play2])
    def __repr__(self):
        return 'Mitoma   '

class Rutter(Fpl):
    #10
    play = 'h'
    player = [0.23, 0.71, 0.05, 0.29, 0.65, 0.06, 0.02, 0.33] if play == 'h' else [0.46, 0.04, 0.72, 0.67, 0.01, 0.35, 0.21, 0.07]
    point = [10, 2, 2, 2, 7, 6, 5, 7] if play == 'h' else [8, 2, 2, 6, 7, 2, 2, 2]
    last = [2, 7]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def leeds'][opponent])

    #11
    play2 = 'a'
    player2 = [0.23, 0.71, 0.05, 0.29, 0.65, 0.06, 0.02, 0.33] if play2 == 'h' else [0.46, 0.04, 0.72, 0.67, 0.01, 0.35, 0.21, 0.07]
    point2 = [10, 2, 2, 2, 7, 6, 5, 7] if play2 == 'h' else [8, 2, 2, 6, 7, 2, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def crystal p'][opponent2])

    team_attack = sum(clubs['brighton'][play])
    team_attack2 = sum(clubs['brighton'][play2])
    def __repr__(self):
        return 'Rutter   '

class Minteh(Fpl):
    #10
    play = 'h'
    player = [0.22, 0.09, 0.00, 0.77, 0.11, 0.23, 0.74, 0.38] if play == 'h' else [0.10, 0.54, 0.24, 0.63, 0.29, 0.60, 0.25, 0.05]
    point = [2, 2, 2, 2, 3, 4, 9, 2] if play == 'h' else [2, 5, 2, 2, 6, 5, 2, 5]
    last = [2, 5]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def leeds'][opponent])

    #11
    play2 = 'a'
    player2 = [0.22, 0.09, 0.00, 0.77, 0.11, 0.23, 0.74, 0.38] if play2 == 'h' else [0.10, 0.54, 0.24, 0.63, 0.29, 0.60, 0.25, 0.05]
    point2 = [2, 2, 0, 2, 3, 4, 9, 2] if play2 == 'h' else [2, 5, 2, 2, 6, 5, 2, 5]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def crystal p'][opponent2])

    team_attack = sum(clubs['brighton'][play])
    team_attack2 = sum(clubs['brighton'][play2])
    def __repr__(self):
        return 'Minteh   '

class Pedro(Fpl):
    #10
    play = 'a'
    player = [0.81, 0.63, 0.12, 1.21, 0.32, 0.68, 0.03, 0.02] if play == 'h' else [0.59, 0.40, 0.03, 0.23, 0.52, 0.17, 0.03, 0.25]
    point = [5, 2, 8, 2, 9, 2, 2, 2] if play == 'h' else [12, 2, 2, 1, 15, 7, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def spurs'][opponent])

    #11
    play2 = 'h'
    player2 = [0.81, 0.63, 0.12, 1.21, 0.32, 0.68, 0.03, 0.02] if play2 == 'h' else [0.59, 0.40, 0.03, 0.23, 0.52, 0.17, 0.03, 0.25]
    point2 = [5, 2, 8, 2, 9, 2, 2, 2] if play2 == 'h' else [12, 2, 2, 1, 15, 7, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def wolves'][opponent2])

    team_attack = sum(clubs['chelsea'][play])
    team_attack2 = sum(clubs['chelsea'][play2])
    def __repr__(self):
        return 'Pedro    '

class Gordon(Fpl):
    #10
    play = 'a'
    player = [0.71, 0.48, 0.25, 0.49, 0.02, 0.07, 0.15, 0.42] + [1.13] if play == 'h' else [0.67, 0.27, 0.01, 0.15, 0.31, 0.15, 0.58, 0.22] + [1.13]
    point = [9, 2, 2, 2, 2, 3, 2, 2] + [8] if play == 'h' else [7, 5, 2, 2, 2, 2, 3, 2] + [8]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def west ham'][opponent])

    #11
    play2 = 'a'
    player2 = [0.71, 0.48, 0.25, 0.49, 0.02, 0.07, 0.15, 0.42] + [1.13] if play2 == 'h' else [0.67, 0.27, 0.01, 0.15, 0.31, 0.15, 0.58, 0.22] + [1.13]
    point2 = [10, 9, 2, 2, 2, 3, 2, 2] + [8] if play2 == 'h' else [7, 5, 2, 2, 2, 2, 3, 2] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def brentford'][opponent2])

    team_attack = sum(clubs['newcastle'][play])
    team_attack2 = sum(clubs['newcastle'][play2])
    def __repr__(self):
        return 'Gordon   '


class Barnes(Fpl):
    #07
    play = 'h'
    player = [0.40, 0.46, 1.01, 0.23, 0.51, 0.10, 0.46, 0.20] if play == 'h' else [0.86, 1.31, 0.24, 0.48, 0.24, 0.56, 0.05, 0.00]
    point = [4, 4, 15, 12, 3, 2, 3, 3] if play == 'h' else [6, 8, 5, 2, 2, 3, 1, 1]
    last = [3, 1]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def nottingham'][opponent])

    #08
    play2 = 'a'
    player2 =  [0.40, 0.46, 1.01, 0.23, 0.51, 0.10, 0.46, 0.20] if play2 == 'h' else [0.86, 1.31, 0.24, 0.48, 0.24, 0.56, 0.05, 0.00]
    point2 = [4, 4, 15, 12, 3, 2, 3, 3] if play2 == 'h' else [6, 8, 5, 2, 2, 3, 1, 1]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def brighton'][opponent2])

    team_attack = sum(clubs['newcastle'][play])
    team_attack2 = sum(clubs['newcastle'][play2])
    def __repr__(self):
        return 'Barnes   '


class Sarr(Fpl):
    #10
    play = 'h'
    player = [1.81, 0.01, 0.39, 1.01, 0.66, 0.59, 0.90, 0.31] if play == 'h' else [0.04, 0.35, 0.96, 0.78, 0.02, 1.45, 0.26, 0.03]
    point = [11, 2, 2, 2, 5, 8, 11, 2] if play == 'h' else [2, 2, 6, 9, 3, 7, 7, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def brentford'][opponent])

    #11
    play2 = 'h'
    player2 = [1.81, 0.01, 0.39, 1.01, 0.66, 0.59, 0.90, 0.31] if play2 == 'h' else [0.04, 0.35, 0.96, 0.78, 0.02, 1.45, 0.26, 0.03]
    point2 =  [11, 2, 2, 2, 5, 8, 11, 2] if play2 == 'h' else [2, 2, 6, 9, 3, 7, 7, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def brighton'][opponent2])

    team_attack = sum(clubs['crystal p'][play])
    team_attack2 = sum(clubs['crystal p'][play2])
    def __repr__(self):
        return 'Sarr     '


class Eze(Fpl):
    #10
    play = 'a'
    player = [0.10, 0.09, 1.05, 0.70, 0.50, 0.37, 0.54, 0.10] if play == 'h' else [0.66, 0.80, 0.58, 0.61, 0.59, 0.33, 0.51, 0.04]
    point = [9, 1, 10, 8, 6, 4, 6, 11] if play == 'h' else [7, 2, 9, 11, 2, 3, 2, 2]
    last = [2, 11]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def burnley'][opponent])

    #11
    play2 = 'a'
    player2 = [0.10, 0.09, 1.05, 0.70, 0.50, 0.37, 0.54, 0.10] if play2 == 'h' else [0.66, 0.80, 0.58, 0.61, 0.59, 0.33, 0.51, 0.04]
    point2 =  [9, 1, 10, 8, 6, 5, 6, 11] if play2 == 'h' else [7, 2, 9, 11, 2, 3, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def sunderland'][opponent2])

    team_attack = sum(clubs['arsenal'][play])
    team_attack2 = sum(clubs['arsenal'][play2])
    def __repr__(self):
        return 'Eze      '

class Mateta(Fpl):
    #10
    play = 'h'
    player = [0.96, 0.44, 0.10, 0.05, 0.16, 0.60, 1.02, 2.95] + [1.13] if play == 'h' else [0.13, 0.60, 0.68, 0.29, 0.37, 0.84, 0.59, 0.15] + [1.13]
    point = [7, 8, 8, 2, 2, 2, 2, 17] + [8] if play == 'h' else [8, 2, 2, 2, 2, 6, 2, 2] + [8]
    last = [17, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def brentford'][opponent])

    #11
    play2 = 'h'
    player2 = [0.96, 0.44, 0.10, 0.05, 0.16, 0.60, 1.02, 2.95] + [1.13] if play2 == 'h' else [0.13, 0.60, 0.68, 0.29, 0.37, 0.84, 0.59, 0.15] + [1.13]
    point2 =  [7, 8, 8, 2, 2, 2, 2, 17] + [8] if play2 == 'h' else [8, 2, 2, 2, 5, 6, 2, 2] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def brighton'][opponent2])

    team_attack = sum(clubs['crystal p'][play])
    team_attack2 = sum(clubs['crystal p'][play2])
    def __repr__(self):
        return 'Mateta   '


class Wissa(Fpl):
    #09
    play = 'h'
    player = [0.47, 0.83, 1.02, 0.39, 0.75, 0.63, 1.21, 1.31] if play == 'h' else [0.54, 0.31, 0.78, 0.25, 0.24, 0.14, 0.63, 0.41]
    point = [2, 2, 9, 2, 2, 11, 7, 10] if play == 'h' else [11, 2, 8, 8, 5, 9, 1, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def fulham'][opponent])

    #10
    play2 = 'a'
    player2 = [0.47, 0.83, 1.02, 0.39, 0.75, 0.63, 1.22, 1.31] if play2 == 'h' else [0.54, 0.31, 0.78, 0.25, 0.24, 0.14, 0.63, 0.41]
    point2 = [6, 2, 2, 9, 2, 2, 11, 7] if play2 == 'h' else [2, 11, 2, 8, 5, 9, 1, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def west ham'][opponent2])

    team_attack = sum(clubs['newcastle'][play])
    team_attack2 = sum(clubs['newcastle'][play2])
    def __repr__(self):
        return 'Wissa    '


class Vardy(Fpl):
    #23
    play = 'a'
    player = [0.61, 0.01, 0.65, 0.86, 0.71, 1.25, 0.86, 0.03] if play == 'h' else [0.00, 0.69, 0.01, 1.03, 0.49, 0.52, 0.06, 0.15]
    point = [2, 4, 12, 2, 2, 2, 2, 2] if play == 'h' else [2, 8, 1, 6, 5, 5, 1, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def spurs'][opponent])

    #24
    play2 = 'a'
    player2 = [0.61, 0.01, 0.65, 0.86, 0.71, 1.25, 0.86, 0.03] if play2 == 'h' else [0.00, 0.69, 0.01, 1.03, 0.49, 0.52, 0.06, 0.15]
    point2 = [2, 4, 12, 2, 2, 2, 2, 2] if play2 == 'h' else [2, 8, 1, 6, 5, 5, 1, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def everton'][opponent2])

    team_attack = sum(clubs['burnley'][play])
    team_attack2 = sum(clubs['burnley'][play2])
    def __repr__(self):
        return 'Vardy  '


class Saka(Fpl):
    #10
    play = 'a'
    player = [0.53, 0.29, 0.89, 0.89, 0.54, 0.34, 1.20, 0.03] + [1.13] if play == 'h' else [1.23, 0.20, 1.39, 0.56, 0.49, 0.17, 0.09, 0.62] + [1.13]
    point = [13, 3, 3, 8, 2, 3, 8, 2] + [8] if play == 'h' else [2, 13, 2, 2, 2, 2, 2, 7] + [8]
    last = [8, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def burnley'][opponent])

    #11
    play2 = 'a'
    player2 = [0.53, 0.29, 0.89, 0.89, 0.54, 0.34, 1.20, 0.03] + [1.13] if play2 == 'h' else [1.23, 0.20, 1.39, 0.56, 0.49, 0.17, 0.09, 0.62] + [1.13]
    point2 = [13, 3, 3, 8, 2, 3, 8, 2] + [8] if play2 == 'h' else [2, 13, 2, 2, 2, 2, 2, 7] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def sunderland'][opponent2])

    team_attack = sum(clubs['arsenal'][play])
    team_attack2 = sum(clubs['arsenal'][play2])
    def __repr__(self):
        return 'Saka     '


class Havertz(Fpl):
    #09
    play = 'h'
    player = [0.81, 0.64, 0.27, 0.15, 1.16, 0.34, 0.28, 0.75] if play == 'h' else [0.06, 0.42, 0.01, 0.67, 0.35, 0.94, 0.52, 0.01]
    point = [8, 6, 8, 2, 2, 1, 7, 12] if play == 'h' else [2, 2, 1, 1, 6, 5, 6, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def crystal p'][opponent])

    #10
    play2 = 'a'
    player2 = [0.81, 0.64, 0.27, 0.15, 1.16, 0.34, 0.28, 0.75] if play2 == 'h' else [0.06, 0.42, 0.01, 0.67, 0.35, 0.94, 0.52, 0.01]
    point2 = [8, 6, 8, 2, 2, 1, 7, 12] if play2 == 'h' else [2, 2, 1, 1, 6, 5, 6, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def burnley'][opponent2])

    team_attack = sum(clubs['arsenal'][play])
    team_attack2 = sum(clubs['arsenal'][play2])
    def __repr__(self):
        return 'Havertz  '


class Gyokeres(Fpl):
    #10
    play = 'a'
    player = [0.34, 0.28, 0.75, 0.56, 0.84, 0.01, 0.68, 0.19] if play == 'h' else [0.67, 0.35, 0.94, 0.52, 0.06, 0.16, 0.38, 0.42]
    point = [2, 7, 12, 8, 6, 2, 2, 2] if play == 'h' else [2, 6, 5, 6, 2, 2, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def burnley'][opponent])

    #11
    play2 = 'a'
    player2 = [0.34, 0.28, 0.75, 0.56, 0.84, 0.01, 0.68, 0.19] if play2 == 'h' else [0.67, 0.35, 0.94, 0.52, 0.06, 0.16, 0.38, 0.42] + [1.13]
    point2 = [2, 1, 7, 12, 8, 6, 2, 2] if play2 == 'h' else [2, 6, 5, 6, 2, 2, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def sunderland'][opponent2])

    team_attack = sum(clubs['arsenal'][play])
    team_attack2 = sum(clubs['arsenal'][play2])
    def __repr__(self):
        return 'Gykoeres '



class Martinelli(Fpl):
    #09
    play = 'h'
    player = [0.33, 0.25, 0.45, 0.17, 0.00, 0.00, 0.16, 0.06] if play == 'h' else [0.06, 0.69, 0.43, 0.97, 0.05, 0.00, 0.06, 0.52]
    point = [2, 2, 2, 2, 2, 2, 7, 2] if play == 'h' else [2, 8, 7, 2, 2, 3, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def crystal p'][opponent])

    #10
    play2 = 'a'
    player2 = [0.33, 0.25, 0.45, 0.17, 0.00, 0.00, 0.16, 0.06] if play2 == 'h' else [0.06, 0.69, 0.43, 0.97, 0.05, 0.03, 0.06, 0.52]
    point2 = [5, 2, 2, 2, 2, 2, 7, 2] if play2 == 'h' else [2, 8, 7, 2, 2, 3, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def burnley'][opponent2])

    team_attack = sum(clubs['arsenal'][play])
    team_attack2 = sum(clubs['arsenal'][play2])
    def __repr__(self):
        return 'Martinell'

class Merino(Fpl):
    #36
    play = 'a'
    player = [0.40, 0.40, 0.41, 0.21, 0.13, 0.06, 0.00, 0.01] if play == 'h' else [0.40, 0.40, 0.40, 0.85, 0.36, 0.13, 0.17, 0.48]
    point = [4, 7, 2, 9, 10, 1, 0, 1] if play == 'h' else [4, 4, 4, 14, 3, 2, 2, 4]
    last = [0, 1]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def liverpool'][opponent])

    #37
    play2 = 'h'
    player2 = [0.40, 0.40, 0.41, 0.21, 0.13, 0.06, 0.00, 0.01] if play2 == 'h' else [0.40, 0.40, 0.40, 0.85, 0.36, 0.13, 0.17, 0.48]
    point2 = [4, 7, 2, 9, 10, 1, 0, 1] if play2 == 'h' else [4, 4, 4, 14, 3, 2, 2, 4]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def newcastle'][opponent2])

    team_attack = sum(clubs['arsenal'][play])
    team_attack2 = sum(clubs['arsenal'][play2])
    def __repr__(self):
        return 'Merino   '


class Nwaneri(Fpl):
    #29
    play = 'h'
    player = [0.77, 0.12, 0.77, 0.40, 0.40, 0.40, 0.40, 0.12] if play == 'h' else [0.13, 0.40, 0.40, 0.40, 0.40, 0.77, 0.13, 0.03]
    point = [8, 2, 7, 4, 4, 4, 7, 2] if play == 'h' else [2, 7, 4, 4, 4, 8, 3, 1]
    last = [2, 3]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def chelsea'][opponent])

    #30
    play2 = 'h'
    player2 = [0.77, 0.12, 0.77, 0.40, 0.40, 0.40, 0.40, 0.12]  if play2 == 'h' else [0.13, 0.40, 0.40, 0.40, 0.40, 0.77, 0.13, 0.13]
    point2 = [8, 2, 7, 4, 4, 4, 7, 2] if play2 == 'h' else [2, 7, 4, 4, 4, 8, 3, 1]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def fulham'][opponent2])

    team_attack = sum(clubs['arsenal'][play])
    team_attack2 = sum(clubs['arsenal'][play2])
    def __repr__(self):
        return 'Nwaneri  '


class Trossard(Fpl):
    #38
    play = 'a'
    player = [0.01, 0.53, 0.28, 0.00, 0.24, 0.66, 0.33, 0.10] if play == 'h' else [0.46, 0.11, 0.73, 0.34, 0.08, 0.64, 0.67, 0.12]
    point = [2, 2, 3, 1, 2, 8, 2, 3] if play == 'h' else [6, 3, 2, 9, 6, 16, 7, 4]
    last = [2, 3]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def sunderland'][opponent])

    #38
    play2 = 'a'
    player2 = [0.01, 0.53, 0.28, 0.00, 0.24, 0.66, 0.33, 0.10]  if play2 == 'h' else [0.23, 0.46, 0.11, 0.73, 0.34, 0.64, 0.67, 0.12]
    point2 = [2, 2, 3, 1, 2, 8, 2, 3] if play2 == 'h' else [3, 6, 3, 2, 9, 16, 7, 4]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def sunderland'][opponent2])

    team_attack = sum(clubs['arsenal'][play])
    team_attack2 = sum(clubs['arsenal'][play2])
    def __repr__(self):
        return 'Trossard '


class Jesus(Fpl):
    #20
    play = 'h'
    player = [0.40, 0.81, 0.64, 0.76, 0.76, 0.76, 0.10] if play == 'h' else [0.67, 0.35, 0.40, 0.76, 0.76, 0.76, 0.89, 0.62]
    point = [6, 8, 2, 2, 16, 10, 7, 2] if play == 'h' else [1, 2, 6, 16, 10, 7, 12, 2]
    last = [12, 2]
    opponent = 'def h' if play == 'a' else 'def a'
    team_defence = sum(defence['def spurs'][opponent])

    #21
    play2 = 'h'
    player2 = [0.40, 0.81, 0.64, 0.76, 0.76, 0.76, 0.10] if play2 == 'h' else [0.67, 0.35, 0.40, 0.76, 0.76, 0.76, 0.89, 0.62]
    point2 = [6, 8, 2, 2, 16, 10, 7, 2] if play2 == 'h' else [1, 2, 6, 16, 10, 7, 12, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'
    team_defence2 = sum(defence['def aston villa'][opponent2])

    team_attack = sum(clubs['arsenal'][play])
    team_attack2 = sum(clubs['arsenal'][play2])
    def __repr__(self):
        return 'Jesus    '


class Isak(Fpl):
    #10
    play = 'h'
    player = [0.24, 0.98, 0.57, 0.55, 0.90, 0.35, 0.20, 0.34] if play == 'h' else [1.01, 0.04, 0.39, 0.21, 0.06, 0.95, 0.43, 0.19]
    point = [2, 13, 8, 5, 6, 2, 2, 2] if play == 'h' else [8, 2, 2, 2, 2, 9, 2, 5]
    last = [5, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def aston villa'][opponent])

    #11
    play2 = 'a'
    player2 = [0.24, 0.98, 0.57, 0.55, 0.90, 0.35, 0.20, 0.34] if play2 == 'h' else [1.01, 0.04, 0.39, 0.21, 0.06, 0.95, 0.43, 0.19]
    point2 = [2, 13, 8, 5, 6, 2, 2, 2] if play2 == 'h' else [8, 2, 2, 2, 2, 9, 2, 5]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def man city'][opponent])

    team_attack = sum(clubs['liverpool'][play])
    team_attack2 = sum(clubs['liverpool'][play2])
    def __repr__(self):
        return 'Isak     '



class Mbeumo(Fpl):
    #10
    play = 'a'
    player = [0.47, 0.18, 1.08, 0.52, 1.32, 0.17, 0.24, 0.80] if play == 'h' else [0.44, 0.36, 0.26, 0.41, 0.38, 0.31, 0.85, 0.10, 0.70]
    point = [11, 5, 5, 2, 10, 3, 6, 15] if play == 'h' else [8, 2, 6, 8, 2, 2, 2, 9]
    last = [6, 15]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def nottingham'][opponent])

    #11
    play2 = 'a'
    player2 = [0.47, 0.18, 1.08, 0.52, 1.32, 0.17, 0.24, 0.80] if play2 == 'h' else [0.44, 0.36, 0.26, 0.41, 0.38, 0.31, 0.85, 0.10, 0.70]
    point2 = [11, 5, 5, 2, 10, 3, 6, 15] if play2 == 'h' else [8, 2, 6, 8, 2, 2, 2, 9]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def spurs'][opponent2])

    team_attack = sum(clubs['manu'][play])
    team_attack2 = sum(clubs['manu'][play2])
    def __repr__(self):
        return 'Mbeumo   '


class Thiago(Fpl):
    #10
    play = 'a'
    player = [0.40, 0.40, 0.23, 0.03, 0.70, 0.67, 0.86, 0.36] + [1.13] if play == 'h' else [0.30, 0.30, 0.30, 0.30, 0.30, 0.17, 0.22, 0.11] + [1.13]
    point = [4, 4, 2, 1, 13, 2, 8, 2] + [8] if play == 'h' else [3, 3, 3, 3, 3, 6, 6, 2] + [8]
    last = [8, 8]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def crystal p'][opponent])

    #11
    play2 = 'h'
    player2 = [0.40, 0.40, 0.23, 0.03, 0.70, 0.67, 0.86, 0.36] + [1.13] if play2 == 'h' else [0.30, 0.30, 0.30, 0.30, 0.30, 0.17, 0.22, 0.11] + [1.13]
    point2 = [4, 4, 2, 1, 13, 2, 8, 2] + [8] if play2 == 'h' else [3, 3, 3, 3, 3, 6, 6, 2] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def newcastle'][opponent2])

    team_attack = sum(clubs['brentford'][play])
    team_attack2 = sum(clubs['brentford'][play2])
    def __repr__(self):
        return 'Thiago   '


class Schade(Fpl):
    #10
    play = 'a'
    player = [0.40, 0.40, 0.40, 0.12, 0.64, 0.10, 0.03, 0.85] if play == 'h' else [0.30, 0.30, 0.30, 0.30, 0.30, 0.30, 0.20, 0.26, 0.46]
    point = [4, 4, 4, 2, 7, 5, 2, 7] if play == 'h' else [3, 3, 3, 3, 3, 3, 2, 6]
    last = [6, 7]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def crystal p'][opponent])

    #11
    play2 = 'h'
    player2 = [0.40, 0.40, 0.40, 0.12, 0.64, 0.10, 0.03, 0.85] if play2 == 'h' else [0.30, 0.30, 0.30, 0.30, 0.30, 0.30, 0.20, 0.26, 0.46]
    point2 = [4, 4, 4, 2, 7, 5, 2, 7] if play2 == 'h' else [3, 3, 3, 3, 3, 3, 2, 6]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def newcastle'][opponent2])

    team_attack = sum(clubs['brentford'][play])
    team_attack2 = sum(clubs['brentford'][play2])
    def __repr__(self):
        return 'Schade   '


class Anthony(Fpl):
    #10
    play = 'h'
    player = [0.51, 1.05, 0.20, 0.34, 0.79, 0.11, 0.50, 0.00] if play == 'h' else [0.77, 0.60, 0.05, 0.80, 0.39, 0.18, 0.01, 0.10]
    point = [3, 11, 2, 2, 13, 3, 10, 2] if play == 'h' else [7, 2, 2, 2, 6, 6, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def arsenal'][opponent])

    #11
    play2 = 'a'
    player2 = [0.51, 1.05, 0.20, 0.34, 0.79, 0.11, 0.50, 0.00]  if play2 == 'h' else [0.77, 0.60, 0.05, 0.80, 0.39, 0.18, 0.01, 0.10]
    point2 = [3, 11, 2, 2, 13, 3, 10, 2] if play2 == 'h' else [7, 2, 2, 2, 6, 6, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def west ham'][opponent2])

    team_attack = sum(clubs['burnley'][play])
    team_attack2 = sum(clubs['burnley'][play2])
    def __repr__(self):
        return 'Anthony  '



class Dango(Fpl):
    #10
    play = 'a'
    player = [0.51, 0.60, 0.20, 0.34, 0.79, 0.68, 0.00, 0.69] if play == 'h' else [0.08, 0.47, 0.77, 0.60, 0.05, 0.08, 0.12, 0.53]
    point = [3, 8, 2, 2, 13, 2, 2, 11] if play == 'h' else [2, 4, 7, 2, 2, 2, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def crystal p'][opponent])

    #11
    play2 = 'h'
    player2 = [0.51, 0.60, 0.20, 0.34, 0.79, 0.68, 0.00, 0.69]  if play2 == 'h' else [0.08, 0.47, 0.77, 0.60, 0.05, 0.08, 0.12, 0.53]
    point2 = [3, 8, 2, 2, 13, 2, 2, 11] if play2 == 'h' else [2, 4, 7, 2, 2, 2, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def newcastle'][opponent2])

    team_attack = sum(clubs['brentford'][play])
    team_attack2 = sum(clubs['brentford'][play2])
    def __repr__(self):
        return 'Dango    '



class Semenyo(Fpl):
    #10
    play = 'a'
    player = [0.18, 0.20, 0.56, 0.75, 0.73, 0.16, 0.72, 0.07] if play == 'h' else [0.25, 0.23, 0.06, 0.09, 0.93, 0.27, 0.26, 0.16]
    point = [10, 2, 16, 6, 11, 5, 18, 2] if play == 'h' else [6, 3, 2, 2, 15, 2, 7, 4]
    last = [4, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def man city'][opponent])

    #11
    play2 = 'a'
    player2 = [0.18, 0.20, 0.56, 0.75, 0.73, 0.16, 0.72, 0.07] if play2 == 'h' else [0.25, 0.23, 0.06, 0.09, 0.93, 0.27, 0.26, 0.16]
    point2 = [10, 2, 16, 6, 11, 5, 18, 2] if play2 == 'h' else [6, 3, 2, 2, 15, 2, 7, 4]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def aston villa'][opponent2])

    team_attack = sum(clubs['bournemouth'][play])
    team_attack2 = sum(clubs['bournemouth'][play2])
    def __repr__(self):
        return 'Semenyo  '


class Evanilson(Fpl):
    #10
    play = 'a'
    player = [0.73, 0.54, 0.13, 0.45, 0.02, 0.18, 0.12, 0.31] if play == 'h' else [0.90, 1.73, 0.23, 0.60, 0.44, 0.29, 0.56, 0.14]
    point = [8, 2, 2, 2, 2, 5, 2, 2] if play == 'h' else [2, 8, 8, 13, 2, 6, 8, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def man city'][opponent])

    #11
    play2 = 'a'
    player2 = [0.73, 0.54, 0.13, 0.45, 0.02, 0.18, 0.12, 0.31] if play2 == 'h' else [0.90, 1.73, 0.23, 0.60, 0.44, 0.29, 0.56, 0.14]
    point2 = [8, 2, 2, 2, 2, 5, 2, 2] if play2 == 'h' else [2, 8, 8, 13, 2, 6, 8, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def aston villa'][opponent2])

    team_attack = sum(clubs['bournemouth'][play])
    team_attack2 = sum(clubs['bournemouth'][play2])
    def __repr__(self):
        return 'Eva      '

class Kluivert(Fpl):
    #10
    play = 'a'
    player = [0.71, 0.54, 0.48, 0.03, 0.28, 0.41, 0.03, 0.15] + [1.13] if play == 'h' else [0.10, 0.48, 0.70, 0.19, 0.13, 0.27, 0.05, 0.23] + [1.13]
    point = [2, 2, 2, 1, 3, 2, 7, 2] if play == 'h' else [5, 10, 5, 2, 2, 2, 2, 2] + [8]
    last = [7, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def man city'][opponent])

    #11
    play2 = 'a'
    player2 = [0.71, 0.54, 0.48, 0.03, 0.28, 0.41, 0.03, 0.15] + [1.13] if play2 == 'h' else [0.10, 0.48, 0.70, 0.19, 0.13, 0.27, 0.05, 0.23] + [1.13]
    point2 = [2, 2, 2, 2, 3, 2, 7, 2] + [8] if play2 == 'h' else [5, 10, 5, 2, 2, 2, 2, 2] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def aston villa'][opponent2])

    team_attack = sum(clubs['bournemouth'][play])
    team_attack2 = sum(clubs['bournemouth'][play2])
    def __repr__(self):
        return 'Kluivert '

class Wirtz(Fpl):
    #10
    play = 'h'
    player = [0.40, 0.51, 0.49, 0.43, 0.42, 0.24, 0.03, 0.10] if play == 'h' else [0.46, 0.48, 0.40, 0.14, 0.41, 0.52, 0.10, 0.31]
    point = [7, 8, 1, 10, 2, 3, 2, 2] if play == 'h' else [2, 10, 6, 2, 3, 2, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def aston villa'][opponent])

    #11
    play2 = 'a'
    player2 = [0.40, 0.51, 0.49, 0.43, 0.42, 0.24, 0.03, 0.10] if play2 == 'h' else [0.46, 0.48, 0.40, 0.14, 0.41, 0.52, 0.10, 0.31]
    point2 = [7, 8, 2, 10, 2, 3, 2, 2] if play2 == 'h' else [2, 10, 6, 2, 3, 2, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def man city'][opponent2])

    team_attack = sum(clubs['liverpool'][play])
    team_attack2 = sum(clubs['liverpool'][play2])

    def __repr__(self):
        return 'Wirtz    '



class Jackson(Fpl):
    #38
    play = 'a'
    player = [0.37, 1.22, 0.20, 1.43, 0.19, 0.08, 0.41, 0.13] if play == 'h' else [0.59, 0.36, 0.26, 0.03, 0.38, 0.72, 0.23, 0.00]
    point = [6, 8, 2, 4, 2, 1, 1, 2] if play == 'h' else [12, 2, 2, 1, 2, 5, 2, 2]
    last = [1, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def nottingham'][opponent])

    #38
    play2 = 'a'
    player2 = [0.37, 1.22, 0.20, 1.43, 0.19, 0.08, 0.41, 0.13] if play2 == 'h' else [0.59, 0.36, 0.26, 0.03, 0.38, 0.72, 0.23, 0.00]
    point2 = [6, 8, 2, 4, 2, 1, 1, 2] if play2 == 'h' else [12, 2, 2, 1, 2, 5, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def nottingham'][opponent2])

    team_attack = sum(clubs['chelsea'][play])
    team_attack2 = sum(clubs['chelsea'][play2])
    def __repr__(self):
        return 'Jackson'

class Enzo(Fpl):
    #10
    play = 'a'
    player = [0.43, 0.49, 0.08, 0.41, 0.13, 0.53, 1.50, 0.56] + [1.13] if play == 'h' else [0.43, 0.38, 0.42, 0.23, 0.40, 1.05, 0.17, 0.04] + [1.13]
    point = [4, 2, 2, 2, 2, 7, 9, 2] + [8] if play == 'h' else [2, 2, 5, 2, 2, 10, 2, 2] + [8]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def spurs'][opponent])

    #11
    play2 = 'h'
    player2 = [0.43, 0.49, 0.08, 0.41, 0.13, 0.53, 1.50, 0.56] + [1.13] if play2 == 'h' else [0.43, 0.38, 0.42, 0.23, 0.40, 1.05, 0.17, 0.04] + [1.13]
    point2 = [4, 2, 2, 2, 2, 7, 9, 2] if play2 == 'h' else [2, 2, 5, 2, 2, 10, 2, 2] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def wolves'][opponent2])

    team_attack = sum(clubs['chelsea'][play])
    team_attack2 = sum(clubs['chelsea'][play2])
    def __repr__(self):
        return 'Enzo     '


class Szloboszlai(Fpl):
    #34
    play = 'h'
    player = [0.04, 0.18, 0.32, 0.71, 0.07, 0.44, 0.11, 0.01] if play == 'h' else [0.45, 0.47, 0.79, 0.05, 0.74, 0.40, 0.05, 0.27]
    point = [2, 1, 3, 13, 2, 11, 3, 1] if play == 'h' else [2, 3, 2, 2, 13, 2, 1, 3]
    last = [1, 1]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def spurs'][opponent])

    #35
    play2 = 'a'
    player2 = [0.04, 0.18, 0.32, 0.71, 0.07, 0.44, 0.11, 0.01] if play2 == 'h' else [0.45, 0.47, 0.79, 0.05, 0.74, 0.40, 0.05, 0.27]
    point2 = [2, 1, 3, 13, 2, 11, 3, 1] if play2 == 'h' else [2, 2, 3, 2, 2, 13, 1, 3]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def chelsea'][opponent2])

    team_attack = sum(clubs['liverpool'][play])
    team_attack2 = sum(clubs['liverpool'][play2])
    def __repr__(self):
        return 'Szlobo   '

class Salah(Fpl):
    #10
    play = 'h'
    player = [0.17, 0.37, 0.39, 0.85, 0.37, 0.08, 0.31, 0.55] + [1.13] if play == 'h' else [1.15, 0.40, 0.89, 0.21, 0.24, 0.53, 0.53, 0.74] + [1.13]
    point = [3, 6, 2, 10, 8, 3, 5, 2] + [8] if play == 'h' else [3, 2, 2, 5, 4, 2, 2, 6] + [8]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def aston villa'][opponent])

    #11
    play2 = 'a'
    player2 = [0.17, 0.37, 0.39, 0.85, 0.37, 0.08, 0.31, 0.55] + [1.13] if play2 == 'h' else [1.15, 0.40, 0.89, 0.21, 0.94, 0.53, 0.53, 0.74] + [1.13]
    point2 = [10, 6, 2, 10, 8, 3, 5, 2] + [8] if play2 == 'h' else [3, 2, 2, 5, 4, 2, 2, 6] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def man city'][opponent2])

    team_attack = sum(clubs['liverpool'][play])
    team_attack2 = sum(clubs['liverpool'][play2])
    def __repr__(self):
        return 'Salah    '



class Ekitike(Fpl):
    #10
    play = 'h'
    player = [0.37, 0.37, 0.39, 0.45, 1.14, 0.00, 0.38, 0.07] if play == 'h' else [0.54, 0.45, 0.40, 0.89, 0.27, 0.16, 0.16, 0.36]
    point = [7, 6, 2, 10, 11, 2, 8, 2] if play == 'h' else [2, 3, 2, 2, 9, 2, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def aston villa'][opponent])

    #11
    play2 = 'a'
    player2 = [0.37, 0.37, 0.39, 0.35, 1.14, 0.00, 0.38, 0.07] if play2 == 'h' else [0.54, 0.45, 0.40, 0.89, 0.27, 0.16, 0.16, 0.36]
    point2 = [7, 6, 2, 10, 11, 2, 8, 2] if play2 == 'h' else [2, 3, 2, 2, 9, 2, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def man city'][opponent2])

    team_attack = sum(clubs['liverpool'][play])
    team_attack2 = sum(clubs['liverpool'][play2])
    def __repr__(self):
        return 'Ekitike  '


class Diaz(Fpl):
    #38
    play = 'h'
    player = [0.17, 0.03, 0.27, 0.60, 1.02, 0.54, 1.20, 1.32, 0.77] if play == 'h' else [0.07, 1.03, 0.77, 0.06, 0.00, 0.05, 0.35, 0.50]
    point = [1, 3, 12, 8, 6, 9, 9, 8, 2] if play == 'h' else [1, 3, 3, 2, 1, 3, 6, 3]
    last = [8, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def crystal p'][opponent])

    #38
    play2 = 'h'
    player2 = [0.17, 0.03, 0.27, 0.60, 1.02, 0.54, 1.20, 1.32, 0.77] if play2 == 'h' else [0.07, 1.03, 0.77, 0.06, 0.00, 0.05, 0.35, 0.50]
    point2 = [1, 3, 12, 8, 6, 9, 9, 8, 2]  if play2 == 'h' else  [1, 3, 3, 2, 1, 3, 6, 3]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def crystal p'][opponent2])

    team_attack = sum(clubs['liverpool'][play])
    team_attack2 = sum(clubs['liverpool'][play2])
    def __repr__(self):
        return 'Diaz     '


class Gakpo(Fpl):
    #10
    play = 'h'
    player = [0.40, 0.02, 0.58, 0.26, 0.64, 0.06, 0.18, 1.56] if play == 'h' else [0.40, 0.31, 0.46, 0.13, 0.53, 0.17, 0.93, 0.52]
    point = [2, 2, 9, 2, 7, 3, 2, 7] if play == 'h' else [2, 2, 2, 10, 3, 2, 7, 2]
    last = [7, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def aston villa'][opponent])

    #11
    play2 = 'a'
    player2 = [0.40, 0.02, 0.58, 0.26, 0.54, 0.06, 0.18, 1.56]  if play2 == 'h' else [0.40, 0.31, 0.46, 0.13, 0.53, 0.17, 0.93, 0.52]
    point2 = [16, 2, 2, 9, 7, 3, 2, 7] if play2 == 'h' else [2, 2, 2, 10, 3, 2, 7, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def man city'][opponent2])

    team_attack = sum(clubs['liverpool'][play])
    team_attack2 = sum(clubs['liverpool'][play2])
    def __repr__(self):
        return 'Gapko    '



class Solanke(Fpl):
    #06
    play = 'h'
    player = [0.64, 0.18, 0.51, 0.13, 0.23, 0.40, 0.79, 0.00] if play == 'h' else [0.22, 0.28, 0.20, 0.25, 0.61, 0.01, 0.48, 0.12]
    point = [7, 9, 9, 2, 2, 1, 7, 0] if play == 'h' else [2, 5, 2, 2, 2, 2, 2, 1]
    last = [0, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def wolves'][opponent])

    #07
    play2 = 'a'
    player2 = [0.64, 0.18, 0.51, 0.13, 0.23, 0.40, 0.79, 0.00] if play2 == 'h' else [0.22, 0.28, 0.20, 0.25, 0.61, 0.01, 0.48, 0.12]
    point2 = [7, 9, 9, 2, 2, 1, 7, 0] if play2 == 'h' else [2, 5, 2, 2, 2, 2, 2, 1]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def leeds'][opponent2])

    team_attack = sum(clubs['spurs'][play])
    team_attack2 = sum(clubs['spurs'][play2])
    def __repr__(self):
        return 'Solanke  '


class Kudus(Fpl):
    #10
    play = 'h'
    player = [0.51, 0.13, 0.23, 0.40, 0.64, 0.08, 0.46, 0.07] if play == 'h' else [0.61, 0.01, 0.48, 0.09, 0.58, 0.27, 0.31, 0.15]
    point = [9, 2, 2, 2, 10, 2, 2, 2] if play == 'h' else [2, 2, 2, 2, 2, 7, 12, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def chelsea'][opponent])

    #11
    play2 = 'h'
    player2 = [0.51, 0.13, 0.23, 0.40, 0.64, 0.08, 0.46, 0.07] if play2 == 'h' else [0.61, 0.01, 0.48, 0.09, 0.58, 0.27, 0.31, 0.15]
    point2 = [9, 2, 2, 2, 10, 2, 2, 2] if play2 == 'h' else [2, 2, 2, 2, 2, 7, 12, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def manu'][opponent2])

    team_attack = sum(clubs['spurs'][play])
    team_attack2 = sum(clubs['spurs'][play2])
    def __repr__(self):
        return 'Kudus    '


class Johnson(Fpl):
    #08
    play = 'h'
    player = [0.51, 0.43, 0.23, 0.40, 0.64, 0.56, 0.01, 0.00] if play == 'h' else [0.20, 0.45, 0.41, 0.01, 0.48, 0.43, 0.00, 0.00]
    point = [9, 2, 2, 1, 10, 8, 2, 1] if play == 'h' else [2, 2, 2, 2, 6, 9, 2, 2]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def aston villa'][opponent])

    #09
    play2 = 'a'
    player2 = [0.51, 0.43, 0.23, 0.40, 0.64, 0.56, 0.01, 0.00] if play2 == 'h' else [0.20, 0.45, 0.41, 0.01, 0.48, 0.43, 0.00, 0.00]
    point2 = [9, 2, 2, 1, 10, 8, 2, 1] if play2 == 'h' else [2, 2, 2, 2, 6, 9, 2, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def everton'][opponent2])

    team_attack = sum(clubs['spurs'][play])
    team_attack2 = sum(clubs['spurs'][play2])
    def __repr__(self):
        return 'Johnson  '


class Richarlison(Fpl):
    #10
    play = 'h'
    player = [0.40, 0.40, 0.40, 0.40, 0.79, 0.01, 0.03, 0.11] if play == 'h' else [0.30, 0.30, 0.30, 0.30, 0.21, 0.81, 0.03, 0.63]
    point = [4, 4, 4, 4, 13, 2, 2, 2] if play == 'h' else [3, 3, 3, 3, 4, 9, 2, 4]
    last = [2, 4]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def chelsea'][opponent])

    #11
    play2 = 'h'
    player2 = [0.40, 0.40, 0.40, 0.40, 0.79, 0.01, 0.03, 0.11] if play2 == 'h' else [0.30, 0.30, 0.30, 0.30, 0.21, 0.81, 0.03, 0.63]
    point2 = [4, 4, 4, 4, 13, 2, 2, 2] if play2 == 'h' else [3, 3, 3, 3, 4, 9, 2, 4]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def manu'][opponent2])

    team_attack = sum(clubs['spurs'][play])
    team_attack2 = sum(clubs['spurs'][play2])
    def __repr__(self):
        return 'Ri       '


class Nkunku(Fpl):
    #30
    play = 'h'
    player = [0.40, 0.40, 0.40, 0.40, 0.40, 0.40, 0.57, 0.25] if play == 'h' else [0.40, 0.40, 0.40, 0.40, 0.40, 0.12, 0.24, 0.12]
    point = [6, 6, 6, 6, 6, 6, 12, 3] if play == 'h' else [6, 6, 6, 6, 6, 2, 1, 2]
    last = [2, 3]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def spurs'][opponent])

    #31
    play2 = 'a'
    player2 = [0.40, 0.40, 0.40, 0.40, 0.40, 0.40, 0.57, 0.25] if play2 == 'h' else [0.40, 0.40, 0.40, 0.40, 0.40, 0.12, 0.24, 0.12]
    point2 = [6, 6, 6, 6, 6, 6, 12, 3] if play2 == 'h' else [6, 6, 6, 6, 6, 2, 1, 2]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def brentford'][opponent2])

    team_attack = sum(clubs['chelsea'][play])
    team_attack2 = sum(clubs['chelsea'][play2])
    def __repr__(self):
        return 'Nkunku   '

class Palmer(Fpl):
    #10
    play = 'a'
    player = [0.71, 1.40, 1.22, 0.42, 0.43, 0.92, 0.33, 0.24] + [1.13] if play == 'h' else [0.20, 0.32, 0.70, 0.23, 0.10, 0.27, 0.48, 0.77] + [1.13]
    point = [6, 3, 2, 6, 4, 5, 3, 3] + [8] if play == 'h' else [2, 2, 2, 1, 2, 2, 3, 9] + [8]
    last = [2, 2]
    opponent = 'def h' if play == 'a' else 'def a'

    team_defence = sum(defence['def spurs'][opponent])

    #11
    play2 = 'h'
    player2 = [0.71, 1.40, 1.22, 0.42, 0.43, 0.92, 0.33, 0.24] + [1.13] if play2 == 'h' else [0.20, 0.32, 0.70, 0.23, 0.10, 0.27, 0.48, 0.77] + [1.13]
    point2 = [6, 3, 2, 6, 4, 5, 3, 3] + [8] if play2 == 'h' else [2, 2, 2, 1, 2, 2, 3, 9] + [8]
    opponent2 = 'def h' if play2 == 'a' else 'def a'

    team_defence2 = sum(defence['def wolves'][opponent2])

    team_attack = sum(clubs['chelsea'][play])
    team_attack2 = sum(clubs['chelsea'][play2])
    def __repr__(self):
        return 'Palmer   '

def get_defenders():
    #05
    defenders ={
        'Arsenal     ': (sum(defence['def arsenal']['def h']) * 1.2 + sum(clubs['man city']['a']))/15,

        'Aston Villa ': (sum(defence['def aston villa']['def a']) * 1.2 + sum(clubs['sunderland']['h']))/15,

        'Bournemouth ': (sum(defence['def bournemouth']['def h']) * 1.2 + sum(clubs['newcastle']['a']))/15,

        'Brentford   ': (sum(defence['def brentford']['def a']) * 1.2 + sum(clubs['fulham']['h']))/15,

        'Brighton    ': (sum(defence['def brighton']['def h']) * 1.2 + sum(clubs['spurs']['a']))/15,

        'Chelsea     ': (sum(defence['def chelsea']['def a']) * 1.2 + sum(clubs['manu']['h']))/15,

        'Crystal P   ': (sum(defence['def crystal p']['def a']) * 1.2 + sum(clubs['west ham']['a']))/15,

        'Everton     ': (sum(defence['def everton']['def a']) * 1.2 + sum(clubs['liverpool']['h']))/15,

        'Fulham      ': (sum(defence['def fulham']['def h']) * 1.2 + sum(clubs['brentford']['a']))/15,

        'Leeds       ': (sum(defence['def leeds']['def a']) * 1.2 + sum(clubs['wolves']['h']))/15,

        'Burnley     ': (sum(defence['def burnley']['def h']) * 1.2 + sum(clubs['nottingham']['a']))/15,

        'Liverpool   ': (sum(defence['def liverpool']['def h']) * 1.2 + sum(clubs['everton']['a']))/15,

        'Man City    ': (sum(defence['def man city']['def a']) * 1.2 + sum(clubs['arsenal']['h']))/15,

        'ManU        ': (sum(defence['def manu']['def h']) * 1.2 + sum(clubs['chelsea']['a']))/15,

        'Newcastle   ': (sum(defence['def newcastle']['def a']) * 1.2 + sum(clubs['bournemouth']['h']))/15,

        'Nottingham  ': (sum(defence['def nottingham']['def a']) * 1.2 + sum(clubs['burnley']['h']))/15,

        'Sunderland  ': (sum(defence['def sunderland']['def h']) * 1.2 + sum(clubs['aston villa']['a']))/15,

        'Spurs       ': (sum(defence['def spurs']['def a']) * 1.2 + sum(clubs['brighton']['h']))/15,

        'West Ham    ': (sum(defence['def west ham']['def h']) * 1.2 + sum(clubs['crystal p']['a']))/15,

        'Wolves      ': (sum(defence['def wolves']['def h']) * 1.2 + sum(clubs['leeds']['a']))/15

        }

    return defenders

