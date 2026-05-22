import math
import random

CHANGE_RATE = 32
CONSIDER_TIME = 10

PRAYER_SIGMA = 200


consider_s = (1/2)**(1/CONSIDER_TIME)
consider_b = 1000*(1 - consider_s)

def expect_rate(a, b):
    if a - b > 4000:
        return 1
    elif b - a > 4000:
        return 0
    else:
        return 1 / (1 + 10**((b - a)/400))


def next_rate(a, b, game, n):
    if n >  CONSIDER_TIME**2:
        return int(a + CHANGE_RATE*(game - expect_rate(a, b)))
    return int(a + (CHANGE_RATE + consider_b*consider_s**n)*(game - expect_rate(a, b)))


def main():

    times = 30
    player_num = 200

    player_plus = 20

    def print_rate():
        for force, rate, n in players:
            print(f"{rate}, ", end="")
        print()
    
    def buttle():

        for i in range(times):
            for j in range(player_num):
                for k in range(j):

                # jから見た結果
                    if random.gauss(mu=players[j][0], sigma=PRAYER_SIGMA) >= random.gauss(mu=players[k][0], sigma=PRAYER_SIGMA):
                        result = 1
                    else:
                        result = 0

                    players[j][1] = next_rate(players[j][1], players[k][1], result, min(players[j][2], players[k][2]))
                    players[k][1] = next_rate(players[k][1], players[j][1], 1 - result, min(players[j][2], players[k][2]))
                    players[j][2] += 1
                    players[k][2] += 1

            print_rate()

    def buttle2():

        for i in range(times):
            for j in range(player_num):
                for k in range(j):

                    if j % 2 == 0 or k % 2 == 0:
                        continue

                # jから見た結果
                    if random.gauss(mu=players[j][0], sigma=PRAYER_SIGMA) >= random.gauss(mu=players[k][0], sigma=PRAYER_SIGMA):
                        result = 1
                    else:
                        result = 0

                    players[j][1] = next_rate(players[j][1], players[k][1], result)
                    players[k][1] = next_rate(players[k][1], players[j][1], 1 - result)
                    players[j][2] += 1
                    players[k][2] += 1

            print_rate()

    
    
    players = [[20*i, 0, 0] for i in range(player_num)]  # (実力, レート, 何回目)
    
    for force, rate, n in players:
        print(f"{force}, ", end="")
    print()

    buttle()


    for _ in range(10):

        player_num += player_plus
        for i in range(player_plus):
            players.append([200*i, 0, 0])

        buttle()

    for force, rate, n in players:
        print(f"{force}, ", end="")
    print()


if __name__ == "__main__":
    main()
