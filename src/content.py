# -*- coding: utf-8 -*-
# Site copy, v2: short, personal, notes-style.

def a(url, text):
    return f'<a href="{url}">{text}</a>'

def wiki(page, text):
    return a('https://en.wikipedia.org/wiki/' + page, text)

LAURELIN = a('https://laurelin.bio', 'Laurelin.bio')

def notes(*items):
    return '<ol class="notes">' + ''.join(f'<li>{t}</li>' for t in items) + '</ol>'

def img(key, caption):
    # replaced at build time with the embedded image and its credit
    return f'{{IMG:{key}|{caption}}}'

ABOUT_PARAS = [
    ('lead', 'I am Mahean. I was raised on a farm in the Global South. The internet reached it at the end of 2020.'),
    ('', 'I founded ' + a('https://foresightmachines.com', 'Foresight Machines') + '.'),
    ('', 'I study computational sciences at ' + a('https://www.minerva.edu', 'Minerva University') + ', a new school backed by ' +
         a('https://www.benchmark.com', 'Benchmark') + ', which moves its students to another country every semester. '
         'When I am not abroad I live in the great city of San Francisco.'),
    ('', 'Before that I served a year on the core investment team of ' + a('https://m13.co', 'M13') +
         ', investing in frontier technology startups and building software for automation.'),
    ('', 'My primal instincts are to engineer foresight, to engineer light in all its forms, and to build our way further into space.'),
]

INTERESTS = []

# Each entry: (slug, title, paragraphs, unused). Interests live only on the About page.
def interest(slug, title, *paras):
    INTERESTS.append((slug, title, list(paras), ''))

interest('cross-dimensional-bazaar', 'Cross-dimensional bazaar',
    'In <i>Val&eacute;rian</i> there is a vast market standing on an empty desert. It exists in another dimension, and one enters by putting on a helmet. '
    'I have wanted to build it since I first saw it. ' + a('https://devpost.com/software/oasis-labs', 'Oasis Labs') +
    ' was my attempt at the part that is software, a map of the world that every device agrees on. '
    'The part that is physics is the lens, which must be thin enough to wear all day, and that led me to metamaterials.')

interest('simulation', 'Simulation of systems',
    'A machine can now answer for a thousand people nearly as they would answer for themselves, so imitating a population is largely done. A system is harder. '
    'A port, a grid and a market each keep their own rules and delays, and a decision taken in one is felt in another months later, when no one remembers the cause. '
    'I want to run the whole forward before the decision is made and see where it breaks. A forecast is then one number the simulation produces. ' +
    a('https://foresightmachines.com', 'Foresight Machines') + ' is that work.')

interest('planetary-engineering', 'Planetary engineering',
    'The Earth receives 173,000 terawatts from the Sun and mankind uses about 20, so the planet&rsquo;s budget is barely touched. '
    'One part in a hundred of the sunlight it reflects outweighs all the carbon we have burned. '
    'Rain has been made to fall, carbon turned to stone and clouds whitened, each on a small scale. '
    'What interests me is the step after: who may turn such a dial, on what evidence, and how it is turned back.')

interest('planetary-aesthetics', 'Planetary aesthetics',
    'How the Earth looks is mostly decided by accident. At night the sea glows with living things and the land is lit by wire. '
    'Life found the method of making light ninety-four times, nearly always under water, and ' + LAURELIN +
    ' is my effort to bring it ashore, bright enough to use. By day the question is buildings. '
    'Brunelleschi closed the dome of Florence with four million bricks and no centring, and the city has kept it for six hundred years, because what is built beautifully is defended.')

interest('space-economy', 'Space economy',
    'To carry a kilogram to orbit cost $54,000 on the Shuttle and costs under $3,000 now. '
    'Trade has always followed the freight rate: grain followed the ship, and cities followed the railway. '
    'The open matter is which cargo pays first, whether power sent down, materials made in weightlessness or metals taken from asteroids. I do not know the order yet.')

interest('space-sustainability', 'Space sustainability',
    'Orbit fills. Some forty thousand objects are tracked above us and a million more are too small to see, all moving at seven kilometres a second. '
    'Past a certain number the collisions feed themselves and an altitude is lost for a century. '
    'I first met the problem at school, tracking debris with machine learning for NASA&rsquo;s Space Apps Challenge, which the project won. '
    'The engineering can be done. The law is missing, since no one is charged for what he leaves behind.')

interest('capital', 'Capital',
    'Money decides which things exist. A venture fund lives ten years and is saved by one or two companies in thirty. '
    'That arrangement builds software well, and reactors, materials and medicines poorly, since those take ten years merely to prove. '
    'I saw this from inside during a year at ' + a('https://m13.co', 'M13') +
    '. The instrument that funds a thirty-year project as readily as a three-year one has not been invented.')

interest('strategy-games', 'Strategy games',
    '<i>The Battle of Polytopia</i> is a small game: a square map, a few technologies, turns of seconds. '
    'It is also exact, and a city founded two turns early wins twenty turns later. '
    'I have played it for thousands of hours and stood several times among the first ten in the world. '
    'Wanting to know how much depth a game can carry, I built Azad, the game from Banks&rsquo;s <i>The Player of Games</i>.')
