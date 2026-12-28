"""GG125, one of the frozen-statue stories, Evan's script. Everything is in gg_freeze.py. python3 gg125.py sheet"""
from gg_freeze import *
L, TOTAL, PLAN, DEEP = setup('gg125', dict(place='hosp', pose='sit', vis=NURSE, col=('8A1F2F', 'F06A6A'), door='7FC8C0', other=SURGEON, trim=lambda H_: put('soft', H_ @ T(0, -.10, .19) @ S(.30, .17, .10), rgb('BFE6F0')), year='2016', hrs=(7, 12), plate=('CLINICALLY', 'CONSTIPATED', '& HOPELESS'), hot=('SH*T', 'HOSPITAL', 'CODE', 'STAFF', 'NURSE', 'NUMB.', 'DOCTORS'),
    shots=[[wide], [alarm, (.55, passers)], [freeze], [visit, (.6, stare)], [quote, (.34, label)], [order], [leave], [hours], [passers, (.5, shakes)], [numb], [passers], [turn], [since, (.62, year)], [warn], [pair]], **{'pass': [NURSE, dict(SURGEON, top='FBF7EE', hat=None), SURGEON]}))
if __name__ == '__main__': main('gg125')
