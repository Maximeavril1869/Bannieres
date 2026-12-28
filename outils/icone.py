"""Icône : une bannière devant un château."""
from lieux import *
import os
RAC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
s = scene('royaume').crop((114, 20, 234, 140)).resize((64, 64), 0); I = Img(64, 64); C = R('#b5343e', '#2a0c28', '#ffc890'); I.cap(20, 62, 20, 5, 1.8, 1.8, BOIS); I.ell(20, 4, 3, 3, OR); I.cap(17, 9, 55, 9, 1.6, 1.6, BOIS); I.poly([(22, 10), (53, 10), (53, 44), (45, 38), (37, 47), (30, 38), (22, 44)], C, .1, (-.4, -.1), motif=lambda X, Y: .3 * np.sin(X * .45)); I.rect(35, 15, 5, 20, OR[6]); I.rect(28, 21, 19, 5, OR[6]); I.rect(35, 15, 1, 20, OR[7]); I.rect(28, 21, 19, 1, OR[7]); I.contour(.35); q = I.image(); s = s.convert('RGBA'); s.alpha_composite(q)
for n, t in (('icon-512', 512), ('icon-192', 192), ('apple-touch-icon', 180)): s.convert('RGB').resize((t, t), 0 if t % 64 == 0 else 1).save(f'{RAC}/icons/{n}.png')
