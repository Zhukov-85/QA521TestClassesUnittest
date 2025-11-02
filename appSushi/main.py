from classes.ClassSushi import make_sushi, SushiError, TooFewRiceError, TooMuchRiceError

if __name__ == '__main__':
    menu = ['california', 'philadelphia', 'yamato']
    orders_data = [
        [menu, 'bismark', 70],
        [menu, 'california', 40],
        [menu, 'philadelphia', 110],
        [menu, 'yamato', 70]
    ]

    for menu, sushi, rice in orders_data:
        try:
            print(make_sushi(menu, sushi, rice))
        except TooFewRiceError as TFRE:
            print(f'{TFRE}: {TFRE.sushi}, {TFRE.rice}')
        except TooMuchRiceError as TMRE:
            print(f'{TMRE}: {TMRE.sushi}, {TMRE.rice}')
        except SushiError as SE:
            print(f'{SE}: {SE.sushi}')
        except Exception as Ex:
            print(Ex)
