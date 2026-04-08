icons = {
    'good': {
        'delete': 'Delete.png',
        'antivirus_delete': 'Antivirus-delete.png',
        'antivirus_hp': 'Antivirus-HP.png',
        'antivirus_treatment': 'Antivirus-treatment.png'
    },
    'bad': {
        'yandex': 'Yandex.png',
        'pc_virus': 'PC-virus.png',
        'keyboard': 'Keyboard.png',
        'miner': 'Miner.png',
        'wot': 'WoT.png',
        'wow': 'WoW.png',
    },
    'neutral': {
        'brick': 'Brick.png'
    },
}

abilities = {
    'delete': 'destroy',
    'antivirus_delete': 'destroy',
    'antivirus_hp': 'armor',
    'antivirus_treatment': 'heal',
    'yandex': 'infect',
    'pc_virus': 'infect',
    'keyboard': 'shuffle',
    'miner': 'damage',
    'wot': 'heavy',
    'wow': 'slow',
    'brick': 'block'
}

figures = {
    'one_cell': [
        ['X']
    ],
    'I': [
        ['X', 'X', 'X', 'X']
    ],
    'O': [
        ['X', 'X'],
        ['X', 'X']
    ],
    'T': [
        ['X', 'X', 'X'],
        ['0', 'X', '0']
    ],
    'L': [
        ['X', '0'],
        ['X', '0'],
        ['X', 'X']
    ],
    'J': [
        ['0', 'X'],
        ['0', 'X'],
        ['X', 'X']
    ],
    'S': [
        ['0', 'X', 'X'],
        ['X', 'X', '0']
    ],
    'Z': [
        ['X', 'X', '0'],
        ['0', 'X', 'X']
    ]
}

colors = {
    'good': (0, 255, 0, 70),
    'bad': (255, 0, 0, 70),
    'neutral': (0, 0, 0, 70)
}

type_weights = {
    'good': 40,
    'bad': 50,
    'neutral': 10
}