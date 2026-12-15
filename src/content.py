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
    'The Big Market in <i>Val&eacute;rian</i> is a bazaar of countless stalls in another dimension, laid over an empty desert and entered with a headset. '
    'I think it&rsquo;s the most interesting thing left to build in consumer computing. '
    'It needs a shared map of the world, precise to the centimetre, and hardware light enough to wear all day. ' +
    a('https://devpost.com/software/oasis-labs', 'Oasis Labs') + ' was my attempt at the software. '
    'For the hardware, the answer may be metamaterials: lenses far thinner than glass, and the same principles applied to sound, so that more than sight can be augmented. '
    'What happens to cities when a shop no longer needs land?')

interest('simulation', 'Simulation',
    'We can now simulate people reasonably well. We can&rsquo;t yet simulate the systems they live in (supply chains, power grids, markets, institutions), each with its own rules and delays. '
    'Most important decisions still get made without any rehearsal. '
    'How much of a system has to be modelled before a simulation can be trusted with a real decision? ' +
    a('https://foresightmachines.com', 'Foresight Machines') + ' is working on this.')

interest('planetary-engineering', 'Planetary engineering',
    'We&rsquo;re already engineering the planet, just inadvertently. '
    'Rain can be induced, carbon turned to stone within two years, and clouds brightened, all at small scale. '
    'What would it take to do this deliberately and reversibly? And who should get to decide?')

interest('planetary-aesthetics', 'Planetary aesthetics',
    'How the Earth looks, by day and by night, is mostly an accident of what we build and how we light it. '
    'Brunelleschi treated beauty as an engineering problem: the dome of Florence took four million bricks and no supporting frame, '
    'and people have protected it for nearly six centuries. Our nights get no such care. We light them with wire and glass, while much of the deep sea lights itself. '
    '(Bioluminescence evolved independently dozens of times, almost always in the ocean.) What would a city look like if its light grew? ' +
    LAURELIN + ' is my attempt to find out.')

interest('space-economy', 'Space economy',
    'Launch costs have fallen roughly twentyfold since the Shuttle. '
    'Past drops in freight costs, from railways to shipping containers, created industries nobody planned. '
    'Which will cheap orbit create first: power, manufacturing, mining, or something we haven&rsquo;t thought of yet?')

interest('space-sustainability', 'Space sustainability',
    'Low Earth orbit is a commons with no one responsible for it. '
    'Past a certain density, collisions make debris that causes more collisions, and whole altitudes can become unusable for decades. '
    'Tracking is a data problem; removal is an incentive problem. '
    '(In my last year of school I used machine learning to track orbital debris, and the project won the NASA Space Apps Challenge.)')

interest('capital', 'Capital',
    'Financial instruments get invented to fit the shape of the work. Medieval Venice funded trade one voyage at a time through the <i>commenda</i>. '
    'When voyages to Asia began taking years, the Dutch East India Company (1602) created permanent capital and tradable shares. '
    'Venture capital is the instrument shaped for software: ten-year funds, power-law returns, fast feedback. Seen from inside ' + a('https://m13.co', 'M13') +
    ', the result is predictable: the category of the moment gets funded many times over, while companies building reactors, materials or medicines, '
    'whose first proof can outlast the fund, struggle to raise. What is the 1602 for work on a thirty-year clock?')

interest('strategy-games', 'Strategy games',
    '<i>The Battle of Polytopia</i> has a small map and a short tech tree, yet very deep play; '
    'I&rsquo;ve spent thousands of hours on it and been in the global top 10 several times. '
    'How much complexity can a game carry before skill turns into bookkeeping? '
    'I built a version of Azad, the game from Iain M. Banks&rsquo;s <i>The Player of Games</i>, partly to find out.')
