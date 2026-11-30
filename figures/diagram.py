from math import cos, sin, pi
from itertools import product
subtitle='Gaussian fourth moments'
title='Four edges with an even incidence pattern'
formula='Four triples, six labels'
alt='Rows are the four triples 123, 145, 246 and 356. Columns are labels. Each raised point is an incidence. Every column occurs twice, so this term survives Gaussian averaging.'
notes=['Rows are the four triples 123, 145, 246 and 356.', 'Columns are labels. Each raised point is an', 'incidence. Every column occurs twice, so this', 'term survives Gaussian averaging.']
lines=[]
dots=[]
labels=[]
for row,edge in enumerate([(1,2,3),(1,4,5),(2,4,6),(3,5,6)]):
    y=(row-1.5)*.49
    lines.append(('grid',[(-1.25,y,0),(1.25,y,0)]))
    for col in edge:
        x=(col-3.5)*.46
        lines.append(('curve',[(x,y,0),(x,y,.7)]))
        dots.append(('focus',(x,y,.7)))
