# SPDX-License-Identifier: GPL-3.0-or-later
"""Every rupee shown in the video is computed here. `python finance.py` prints the table and checks it against official examples.

Sources are listed in SOURCES.md. Simple payback = what you pay / what you gain in a year; no interest, upkeep or tariff change."""

UNITS = 500                                     # average monthly use of Raju's home (example)
LOAD = 4                                        # sanctioned load in kW, as in the Power Department's 500-unit example
GEN = 100                                       # units per kW per month (BSES: 100-120; the lower end is used)
APPC, APPC_LOW = 6.5, 3.0                       # Rs per surplus unit: example in the Delhi policy; a cautious what-if
SLABS = ((200, 3.0), (400, 4.5), (800, 6.5), (1200, 7.0), (10 ** 9, 8.0))       # DERC domestic energy charge, Rs/unit
# Surcharges and tax, worked out from the department's own bills (they are not listed there one by one):
#   Rs 3,236 for 500 units and Rs 1,094 for 200 units at a 4 kW load give 1.382 on energy and 1.324 on the fixed charge.
F_ENERGY = (3236 - 1094) / 1550; F_FIXED = (1094 - 600 * F_ENERGY) / 200

def energy(u):
    s = lo = 0
    for hi, r in SLABS: s += max(0, min(u, hi) - lo) * r; lo = hi
    return s
def fixed(kw): return kw * (20 if kw <= 2 else 50 if kw <= 5 else 100 if kw <= 15 else 200 if kw <= 25 else 250)
def bill(units, load=LOAD): return energy(units) * F_ENERGY + fixed(load) * F_FIXED
def cost(kw): return kw * (60000 if kw <= 5 else 55000 if kw <= 10 else 50000)                      # Delhi portal calculator
def central(kw): return min(kw, 2) * 30000 + max(0, min(kw, 3) - 2) * 18000                          # maximum
def state(kw): return min(26000 * min(kw, 3), 78000, cost(kw) - central(kw))                          # maximum

def case(kw, appc=APPC, delhi=True, load=None):
    """load: sanctioned load after installation. Default: raised to the plant size if that is larger (DERC 2024 amendment)."""
    load = max(LOAD, kw) if load is None else load
    gen = kw * GEN; surplus = max(0, gen - UNITS); after = bill(max(0, UNITS - gen), load)
    sub = central(kw) + (state(kw) if delhi else 0); own = cost(kw) - sub
    gain = 12 * (bill(UNITS) - after + surplus * appc)
    return dict(kw=kw, cost=cost(kw), subsidy=sub, own=own, after=after, export=12 * surplus * appc, gain=gain, years=own / gain)

USE = (330, 290, 330, 480, 680, 800, 780, 720, 620, 390, 270, 310)      # January to December, as on the table in scene 5; average 500
def by_month(kw, start=3):
    """The same sum month by month (year from April): surplus units are carried forward, what is left in March is paid at APPC."""
    bank = before = after = 0; load = max(LOAD, kw)
    for m in range(12):
        u = USE[(start + m) % 12]; before += bill(u); net = u - kw * GEN - bank; bank = max(0, -net); after += bill(max(0, net), load)
    gain = before - after + bank * APPC; own = cost(kw) - central(kw) - state(kw); return dict(before=before / 12, after=after / 12, left=bank, gain=gain, years=own / gain)

OFFICIAL = ((500, 4, 3236), (200, 4, 1094), (600, 4, 4135), (300, 4, 1716), (450, 3, 2721), (150, 3, 820))    # units, load, Rs
def check():
    for u, l, r in OFFICIAL: assert abs(bill(u, l) - r) < 2, (u, l, r, bill(u, l))
    a, b, c = case(3), case(5), case(10)
    near = lambda x, y, tol: abs(x - y) <= tol
    # what the narration and the labels say, against the model
    assert near(bill(UNITS), 3240, 5) and a['cost'] == 180000 and b['cost'] == 300000 and c['cost'] == 550000
    assert a['subsidy'] == b['subsidy'] == c['subsidy'] == 156000
    assert (a['own'], b['own'], c['own']) == (24000, 144000, 394000)
    assert near(a['gain'], 25700, 50) and near(b['gain'], 34900, 50) and near(c['gain'], 62000, 100)
    assert near(b['after'], 330, 5) and a['years'] < 1 and near(b['years'], 4, .2) and near(c['years'], 6.25, .15)
    assert near(case(10, APPC_LOW)['years'], 9.5, .2) and near(case(3, delhi=False)['years'], 4, .1) and near(case(5, delhi=False)['years'], 6.25, .15)
    assert near((b['own'] - a['own']) / (b['gain'] - a['gain']), 13, .3) and near(b['gain'] - a['gain'], 9200, 100)

if __name__ == '__main__':
    check()
    for n, k in (('base', {}), ('no Delhi subsidy', dict(delhi=False)), (f'export at Rs {APPC_LOW:g}', dict(appc=APPC_LOW)), ('load stays 4 kW', dict(load=4))):
        print(n)
        for kw in (3, 5, 10): print('  ', ' '.join(f'{a}={v:,.2f}' if a == 'years' else f'{a}={v:,.0f}' for a, v in case(kw, **k).items()))
    print('month by month instead of averages')
    for kw in (3, 5, 10): print('  ', kw, 'kW', ' '.join(f'{a}={v:,.2f}' if a == 'years' else f'{a}={v:,.0f}' for a, v in by_month(kw).items()))
    print('official bills reproduced:', ', '.join(f'{u} units/{l} kW: {bill(u, l):,.0f} (official {r:,})' for u, l, r in OFFICIAL))
