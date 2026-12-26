# SPDX-License-Identifier: GPL-3.0-or-later
"""The seven "Var som Magnus" films of one week: one interview question a day.
python vecka_manus.py   prints one text per voice. Each voice is recorded in one go and cut into lines afterwards."""
#   key: who, text.  q question, h hook, x the other candidate, s Magnus's answer, t the three steps, u last question, p punchline, m moral, k question to the viewers
DAGAR = {
 1: dict(slug='beratta_om_dig', q='Så, Magnus. Berätta om dig själv!', h='Den enklaste frågan! Och ändå kraschar folk här.',
         x='Jag föddes en regnig tisdag. Min mormor hette Gunvor.', s='Jag leder projekt. Förra året fick jag sex personer att bli klara i tid. Nu vill jag göra samma sak hos er.',
         t='Ett: vad du gör nu. Två: något du har lyckats med. Tre: varför du vill just hit.', u='Och vad gör du på fritiden?', p='Vilar.',
         m='Magnus börjar inte med barndomen. Magnus börjar med jobbet.', k='Hur börjar DU ditt svar? Skriv!'),
 2: dict(slug='varfor_just_dig', q='Varför ska vi anställa just dig?', h='Nu måste du skryta! Utan att bli odräglig.',
         x='För att jag är bäst! På allt!', s='Ni söker någon som får ordning på sena projekt. Jag tog över ett som låg två månader efter. Vi blev klara i tid.',
         t='Ett: välj ett krav ur annonsen. Två: ge ett riktigt exempel. Tre: visa vad de får ut av det.', u='Vi har femtio andra sökande.', p='Då har ni bråttom.',
         m='Magnus säger inte att han är bäst. Magnus bevisar det.', k='Vad är DU riktigt bra på? Skriv en sak!'),
 3: dict(slug='varfor_slutade_du', q='Varför slutade du på ditt förra jobb?', h='Det här är en fälla! Och många kliver rakt i den.',
         x='Min chef var en idiot!', s='Jag lärde mig mycket där. Men jag ville ha större ansvar. Och det finns här.',
         t='Ett: prata aldrig illa om gamla chefen. Två: håll det kort och sant. Tre: prata om vart du är på väg.', u='Så din förra chef var bra?', p='Hon lärde mig tålamod.',
         m='Magnus snackar inte skit. Magnus går vidare.', k='Varför slutade DU? Var snäll nu!'),
 4: dict(slug='loneansprak', q='Vad har du för löneanspråk?', h='Säg fel siffra nu, och du ångrar dig varje månad!',
         x='Öh, vad som helst går bra!', s='Jag har kollat lönestatistiken. För den här rollen tänker jag mig fyrtiofem tusen. Vad har ni tänkt er?',
         t='Ett: kolla lönestatistik hos facket eller SCB. Två: motivera med det du kan. Tre: fråga vad de har tänkt sig.', u='Det är mycket pengar.', p='Ja. Det är därför jag vill ha dem.',
         m='Magnus gissar inte. Magnus har räknat.', k='Vem ska säga siffran först? Du eller chefen?'),
 5: dict(slug='om_fem_ar', q='Var ser du dig själv om fem år?', h='Ingen vet svaret! Men alla måste svara.',
         x='På din stol!', s='Först vill jag bli riktigt vass på det här jobbet. Om fem år vill jag leda större projekt. Gärna här.',
         t='Ett: visa att du vill lära dig. Två: säg ett rimligt mål. Tre: koppla målet till jobbet du söker.', u='Och om tio år?', p='På semester.',
         m='Magnus spår inte framtiden. Magnus har en riktning.', k='Var är DU om fem år? Skriv!'),
 6: dict(slug='konflikt', q='Berätta om en konflikt på jobbet!', h='Säg inte att du aldrig har haft en! Ingen tror dig.',
         x='Jag bråkar aldrig! Det är alla ANDRA som bråkar!', s='En kollega och jag var oense om en deadline. Jag bjöd på kaffe och lyssnade först. Sen delade vi upp jobbet, och blev klara.',
         t='Ett: beskriv läget utan att skylla på någon. Två: berätta vad DU gjorde. Tre: berätta hur det slutade.', u='Och om jag inte håller med dig?', p='Då bjuder jag på kaffe.',
         m='Magnus vinner inte bråket. Magnus löser det.', k='Vad bråkar ni om på DITT jobb?'),
 7: dict(slug='fragor_till_oss', q='Har du några frågor till oss?', h='Sista frågan! Och svaret är ALDRIG nej.',
         x='Nej. Får jag gå nu?', s='Ja, tre stycken. Hur ser en vanlig dag ut? Vad är svårast med jobbet? Och när hör ni av er?',
         t='Ett: fråga om själva jobbet. Två: fråga vad som är svårt. Tre: fråga vad som händer sen.', u='Bra frågor! Har du en till?', p='Ja. Finns det fika?',
         m='Magnus väntar inte på svar. Magnus ställer frågor.', k='Vad brukar DU fråga? Skriv!')}
RÖST = dict(q='elin', u='elin', h='bertil', m='bertil', x='filip', s='magnus', t='magnus', p='magnus', k='magnus')
VOICE_ID = dict(elin='qR801wfGbt4yozOoeFIY', bertil='1YQIr4lPAfxMwOCTwqAb', filip='ISDDl0xPNLMD73L5PQj4', magnus='xLSuMqE8lY6L2H1GZA74')
TAG = dict(h='[dramatically] ', m='[deadpan] ', s='[calm] ', k='[excited] ')
XTAG = {1: '[warmly] ', 2: '[smug] ', 3: '[angry] ', 4: '[nervous] ', 5: '[smug] ', 6: '[angry] ', 7: '[bored] '}
def lines(voice): return [(f'{d}{k}', DAGAR[d][k]) for d in DAGAR for k in 'qhxstupmk' if RÖST[k] == voice]
def prompt(voice): return '\n\n'.join((XTAG[int(k[0])] if k[1] == 'x' else TAG.get(k[1], '')) + x for k, x in lines(voice))
if __name__ == '__main__':
    for v in VOICE_ID: print(f'=== {v}: {len(prompt(v))} characters\n{prompt(v)}\n')
    print('total', sum(len(prompt(v)) for v in VOICE_ID))
