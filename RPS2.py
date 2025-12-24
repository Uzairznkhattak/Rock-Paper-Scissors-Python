import random, sys, time
print('This is the guess the Rock, Paper, Scissors Game')
wins = 0
losses = 0
ties = 0
while True:
    print('Losses%s, Wins%s, Ties%s ' %(losses,wins,ties))
    print('(R)ock, (P)aper, (S)cissors, or (E)xit')
    while True:
        ans = input()
        if ans == 'E':
            print('Exitting')
            time.sleep(1)
            print('Exitted')
            sys.exit()
        if ans == 'R' or ans == 'P' or ans == 'S':
            break
        else:
            print('Please choose from (R)ock, (P)aper, (S)cissors, or (E)xit')
    if ans == 'R':
        print('Rock versus...')
    elif ans== 'P':
        print('Paper versus...')
    elif ans == 'S':
        print('Scissors versus...')
    #computer
    comp = random.randint(1,3)
    if comp == 1:
        comp = 'R'
        print('Rock')
    elif comp == 2:
        comp = 'P'
        print("Paper")
    elif comp == 3:
        comp ='S'
        print('Scissors')
    #gamelogic
    if comp == ans:
        print('Tie')
        ties = ties + 1
    elif ans == 'P' and comp == 'R':
        print('You won!')
        wins = wins + 1
    elif ans == 'R' and comp == 'S':
        print('You won!')
        wins = wins + 1
    elif ans == 'S' and comp == 'P':
        print('You won!')
        wins = wins + 1
    elif comp == 'P' and ans == 'R':
        print('You Loose!')
        losses = losses + 1
    elif comp == 'R' and ans == 'S':
        print('You Loose!')
        losses = losses + 1
    elif comp == 'S' and ans == 'P':
        print('You Loose!')
        losses = losses + 1