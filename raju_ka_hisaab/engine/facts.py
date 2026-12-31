# SPDX-License-Identifier: GPL-3.0-or-later
"""python facts.py   - every figure of the nine episodes, calculated once with decimal numbers and checked against the brief. Labels, props and tests use these values."""
from decimal import Decimal as D
from types import SimpleNamespace as N
RATE = D(8)                                     # rupees per unit, example
def e02():
    f = N(bill=D(4000), units=D(200), pct=D(6) * 2); f.wrong = f.bill * f.pct / 100; f.ac = f.units * RATE; f.saved_units = f.units * f.pct / 100; f.saved = f.saved_units * RATE; f.half_units = f.units / 2; f.half_saved_units = f.saved_units / 2; f.half = f.half_saved_units * RATE
    assert (f.wrong, f.ac, f.saved_units, f.saved, f.half) == (480, 1600, 24, 192, 96); return f
def e03():
    f = N(petrol=D(1000000), ev=D(1300000), fuel=D(100), kmpl=D(20), kwh100=D(15), public=D(20), months=60); f.gap = f.ev - f.petrol; f.p100 = f.fuel * 100 / f.kmpl; f.e100 = f.kwh100 * RATE; f.pub100 = f.kwh100 * f.public; f.per_km = (f.p100 - f.e100) / 100; f.pub_km = (f.p100 - f.pub100) / 100
    f.km_a = 800 * f.months; f.km_b = 1600 * f.months; f.save_a = f.per_km * f.km_a; f.save_b = f.per_km * f.km_b; f.save_pub = f.pub_km * f.km_b; f.even = f.gap / f.per_km; f.even_month = f.even / f.months
    assert (f.p100, f.e100, f.per_km, f.save_a, f.save_b, f.save_pub, f.pub100) == (500, 120, D('3.8'), 182400, 364800, 192000, 300) and round(f.even, 2) == D('78947.37') and round(f.even_month, 2) == D('1315.79') and f.gap - f.save_a == 117600 and f.save_b - f.gap == 64800; return f
def e04():
    f = N(kwh=D(10), fast=D(60), slow=D(20)); f.t_fast = f.kwh / f.fast * 60; f.t_slow = f.kwh / f.slow * 60; assert round(f.t_fast, 9) == 10 and f.t_slow == 30; return f
def e05():
    f = N(pa=D(25000), pb=D(30000), ua=D(250), ub=D(170), off=D(2000)); f.gap = f.pb - f.pa; f.year = (f.ua - f.ub) * RATE; f.years = f.gap / f.year; f.years2 = (f.gap - f.off) / f.year
    assert (f.ua * RATE, f.ub * RATE, f.year, f.years, f.years2) == (2000, 1360, 640, D('7.8125'), D('4.6875')) and f.gap - 5 * f.year == 1800 and 8 * f.year - f.gap == 120 and round(f.year / 12) == 53; return f
def e06():
    f = N(new=D(3), now=D('2.4'), km=D('1.5'), pack=D(60000)); f.health = f.now / f.new * 100; f.s40 = f.km * 40000; f.s60 = f.km * 60000; assert (f.health, f.s40, f.s60, f.s40 - f.pack, f.s60 - f.pack) == (80, 60000, 90000, 0, 30000); return f
def e07():
    f = N(supplied=100, billed=90, late=2, heat=4, theft=4, target=6); f.right = f.billed + f.late; f.loss = f.supplied - f.right; assert f.right == 92 and f.right + f.heat + f.theft == 100 and f.loss == 8 and f.loss - f.target == 2 and D(900) / D(1000) * 100 == 90; return f
def e08():
    f = N(made=10, used=4, night=5); f.out = f.made - f.used; f.credit = f.out - f.night; assert (f.out, f.credit, f.used + f.night) == (6, 1, 9); return f
def e09():
    f = N(fans=2, fan=50, leds=4, led=10, hours=4); f.watts = f.fans * f.fan + f.leds * f.led; f.wh = f.watts * f.hours; assert (f.watts, f.wh, D(f.wh) / 1000) == (140, 560, D('.56')); return f
def e10():
    f = N(a=D('1.6'), b=D('.6'), ua=1100, ub=900, gap=D(8000), room=D(80)); f.ka = f.a / 2; f.kb = f.b; f.year = (f.ua - f.ub) * RATE; f.years = f.gap / f.year; f.years_room = f.gap / (f.room * RATE); assert (f.ka, f.kb, f.year, f.years, f.years_room, f.room * RATE) == (D('.8'), D('.6'), 1600, 5, D('12.5'), 640); return f
def e11():                                      # what Sarvam's free credit is worth (Dec 2026: 100 rupees at signup, bulbul:v3 at 30 rupees per 10,000 characters)
    f = N(credit=D(100), price=D(30) / 10000, short=1350); f.cost = f.short * f.price; f.shorts = int(f.credit / f.cost); assert (f.cost, f.shorts) == (D('4.05'), 24); return f
ALL = {i: globals()[f'e{i:02d}'] for i in range(2, 12)}
if __name__ == '__main__': [f() for f in ALL.values()]; print('all', len(ALL), 'episodes: the numbers agree with the brief')
