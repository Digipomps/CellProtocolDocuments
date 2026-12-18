#!/usr/bin/env python3
"""Lager kjernefigurene for HAVEN og CellProtocol (2026-12-18). Stil som Website/assets/contextual-trust.svg.
Kjør: python3 lag_figurer.py  (skriver *.svg i samme mappe). Innholdet er hentet fra Book-kapitlene som står i hver figur."""
import os, html
HER = os.path.dirname(os.path.abspath(__file__))
INK, GRA, PAPIR = '#181716', '#5c5954', '#ebeae5'
FARGE = {'gul': ('#f7efd9', '#a87518', '#6f4b00'), 'rod': ('#f2ded7', '#b84e37', '#7a2c1b'), 'gronn': ('#e1efe6', '#2f7a52', '#1d4f34'),
         'bla': ('#dfeaf3', '#2f6a9a', '#1b4467'), 'gra': (PAPIR, INK, INK), 'lilla': ('#ebe3f2', '#6d4a91', '#45295f')}
def e(t): return html.escape(t, quote=True)
class Fig:
    def __init__(s, navn, tittel, desc, kilde): s.navn, s.tittel, s.desc, s.kilde, s.d = navn, tittel, desc, kilde, []
    def boks(s, x, y, w, h, farge='gra', overskrift=None, linjer=(), str_=20, midt=False, rx=18):
        f, k, t = FARGE[farge]
        s.d.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{k}" stroke-width="3"/>')
        ty = y + 30; ax = x + w / 2 if midt else x + 18; anc = ' text-anchor="middle"' if midt else ''
        if overskrift:
            s.d.append(f'<text x="{ax}" y="{ty}" fill="{t}" font-size="15" font-weight="800" letter-spacing="1.5"{anc}>{e(overskrift.upper())}</text>'); ty += 28
        for l in linjer:
            s.d.append(f'<text x="{ax}" y="{ty}" fill="{INK}" font-size="{str_}" xml:space="preserve"{anc}>{e(l)}</text>'); ty += str_ + 8
    def pil(s, x1, y1, x2, y2, tekst=None, farge=INK, stiplet=False, tx=None, ty=None):
        da = ' stroke-dasharray="8 7"' if stiplet else ''
        s.d.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{farge}" stroke-width="3"{da} marker-end="url(#pil)"/>')
        if tekst: s.d.append(f'<text x="{tx if tx is not None else (x1+x2)/2}" y="{ty if ty is not None else (y1+y2)/2 - 8}" fill="{GRA}" font-size="16" text-anchor="middle">{e(tekst)}</text>')
    def tekst(s, x, y, t, str_=18, farge=GRA, vekt='400', anc='start'):
        s.d.append(f'<text x="{x}" y="{y}" fill="{farge}" font-size="{str_}" font-weight="{vekt}" text-anchor="{anc}">{e(t)}</text>')
    def lagre(s):
        svg = (f'<svg width="920" height="560" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 560" role="img" aria-labelledby="title description">\n'
               f'  <title id="title">{e(s.tittel)}</title>\n  <desc id="description">{e(s.desc)}</desc>\n'
               '  <defs><marker id="pil" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="context-stroke"/></marker></defs>\n'
               '  <rect width="920" height="560" rx="28" fill="#ffffff"/>\n  <g font-family="system-ui, sans-serif">\n'
               f'    <text x="40" y="52" fill="{INK}" font-size="26" font-weight="800">{e(s.tittel)}</text>\n'
               + '\n'.join('    ' + x for x in s.d) +
               f'\n    <text x="880" y="540" fill="{GRA}" font-size="13" text-anchor="end">Kilde: {e(s.kilde)}</text>\n  </g>\n</svg>\n')
        open(os.path.join(HER, s.navn + '.svg'), 'w').write(svg)

# 1 Cellen og de fire grensesnittene
f = Fig('celle-grensesnitt', 'En celle og de fire grensesnittene', 'En celle i midten med egen tilstand. Emit sender hendelser ut, Absorb tar imot abonnementsforespørsler og svarer med ConnectState, Meddle gir eksplisitt get og set, Explore beskriver cellen uten å endre noe.', 'Book 02 Cell Interfaces')
f.boks(330, 190, 260, 170, 'gronn', 'Celle', ['egen tilstand', 'isolert som standard'], midt=True)
f.boks(620, 90, 270, 120, 'bla', 'Emit · ut', ['hendelser (FlowElement)', 'i den rekkefølgen de skjer'], str_=17)
f.boks(30, 90, 270, 120, 'gul', 'Absorb · inn', ['forespørsel om abonnement', 'svar: ConnectState'], str_=17)
f.boks(30, 360, 270, 120, 'rod', 'Meddle · get/set', ['navngitte handlinger', 'krever tilgang'], str_=17)
f.boks(620, 360, 270, 120, 'lilla', 'Explore · beskriv', ['handlinger, skjema, formål', 'ingen sideeffekter'], str_=17)
f.pil(590, 240, 640, 210); f.pil(300, 170, 350, 215); f.pil(300, 400, 350, 335); f.pil(590, 335, 640, 380, stiplet=True)
f.tekst(460, 515, 'Ikke alle celler har alle fire. Tilgang avgjøres av bevis, aldri av at en forespørsel finnes.', 16, anc='middle')
f.lagre()

# 2 Entitet og identiteter
f = Fig('identitet-domener', 'Én person, mange identiteter, ingen felles ID', 'En entitet, for eksempel en person, har flere identiteter. Hver identitet hører til ett domene, som personlige notater, et prosjektteam eller et nabolag. Identitetene er ikke koblet sammen; bare personens eget hvelv vet at de hører til samme person.', 'Book 03 Identity Model')
f.boks(40, 200, 220, 150, 'gra', 'Entitet', ['en person,', 'organisasjon', 'eller enhet'], midt=True)
f.boks(40, 400, 220, 110, 'gul', 'Identitetshvelv', ['vet hvilken identitet', 'hører til hvilket domene'], str_=15)
for i, (dom, ex) in enumerate([('domain:personal:notes', 'egne notater'), ('domain:team:projectX', 'prosjektteamet'), ('domain:community:aid', 'nabohjelpen')]):
    y = 90 + i * 140
    f.boks(400, y, 460, 110, 'bla', dom, [f'identitet: egen nøkkel og UUID · {ex}'], str_=17)
    f.pil(260, 275, 395, y + 55)
f.tekst(630, 512, 'Domenene ser ikke at det er samme person. Gjenbrukt nøkkel eller ID kan likevel kobles.', 14, anc='middle')
f.lagre()

# 3 Avtale -> kontrakt
f = Fig('avtale-kontrakt', 'Fra avtale til kontrakt', 'En identitet sender en avtale som ber om bestemte rettigheter, med formål og bevis. Cellen vurderer vilkårene og svarer med ConnectState: tilkoblet, må signeres eller avslått. En kontrakt gir smale rettigheter skrevet som rwxs: lese, skrive, utføre, lagre.', 'Book 04 Agreements and Contracts')
f.boks(30, 90, 260, 210, 'gul', 'Avtale (forespørsel)', ['hvem spør', 'hvilke rettigheter', 'formål (valgfritt)', 'bevis (valgfritt)'], str_=17)
f.boks(330, 120, 250, 150, 'gra', 'Cellen vurderer', ['vilkår og bevis', 'gir ingen tilgang', 'av seg selv'], str_=17, midt=True)
f.pil(290, 195, 325, 195)
for i, (t, farge) in enumerate([('connected · kontrakt godtatt', 'gronn'), ('signContract · må godkjennes', 'gul'), ('denied · avslått med grunn', 'rod')]):
    f.boks(620, 80 + i * 78, 270, 60, farge, None, [t], str_=16); f.pil(580, 195, 615, 110 + i * 78)
f.boks(30, 340, 860, 150, 'bla', 'Kontrakt: rettigheter skrevet som rwxs', ['r = lese   w = skrive   x = utføre   s = lagre det man har fått', 'r---  bare lese        r--s  lese og ta vare på        ----  ingen tilgang', 'gjelder én identitet, med vilkår, varighet og domene'], str_=18)
f.lagre()

# 4 Resolveren som portvakt
f = Fig('resolver-portvakt', 'Resolveren slipper bare inn det som er bevist', 'En forespørsel går gjennom resolveren. Den slipper inn bare ved bevist eierskap, gyldig kontrakt eller en smal regel cellen selv har. Ellers avslag. Kapsel, visning eller transport er ikke tilgang.', 'Book 01 Core, Book 06 CellResolver')
f.boks(30, 200, 200, 120, 'gra', 'Forespørsel', ['fra en identitet'], midt=True)
f.boks(290, 110, 300, 300, 'gul', 'Resolver', ['1  bevist eier?', '2  gyldig kontrakt', '    eller grant?', '3  smal regel i cellen?', '', 'ingen av dem: avslag'], str_=18)
f.boks(660, 120, 230, 120, 'gronn', 'Cellen', ['handlingen skjer,', 'beslutningen kan ses'], str_=17)
f.boks(660, 290, 230, 110, 'rod', 'Avslag', ['ingenting skjer'], str_=17)
f.pil(230, 260, 285, 260); f.pil(590, 200, 655, 180, 'ja'); f.pil(590, 330, 655, 345, 'nei')
f.boks(30, 440, 860, 70, 'gra', None, ['Ikke tilgang: en kapsel, en visning (renderer), transporten eller et navn uten bevis.'], str_=18)
f.lagre()

# 5 Flow
f = Fig('flow-hendelser', 'Hendelser som strøm (Flow)', 'En celle sender ordnede hendelser, FlowElement, til dem som har fått abonnere gjennom Absorb. Over nettet pakkes hver hendelse i en konvolutt med nummer, type, innhold, avsender, signatur og domene, og ingen transport kan endre den.', 'Book 02, Book 05 Flows, Book 08 Bridging')
f.boks(30, 170, 200, 140, 'gronn', 'Celle', ['Emit'], midt=True)
for i in range(4):
    x = 270 + i * 95; f.boks(x, 215, 80, 50, 'bla', None, [f'#{41+i}'], str_=16, midt=True, rx=12)
f.pil(232, 240, 265, 240); f.pil(645, 240, 690, 160); f.pil(645, 240, 690, 300)
f.boks(695, 115, 195, 90, 'gul', 'Abonnent', ['tilkoblet via Absorb'], str_=15)
f.boks(695, 260, 195, 90, 'gul', 'Abonnent', ['tilkoblet via Absorb'], str_=15)
f.boks(30, 370, 860, 130, 'gra', 'Konvolutten rundt hver hendelse over nettet', ['nummer · type · innhold · avsenderidentitet · signatur · domene', 'uforanderlig og i rekkefølge; avspilling bare når historikken lagres'], str_=18)
f.lagre()

# 6 Bro og transport
f = Fig('bro-transport', 'Broen flytter bytes, ikke regler', 'To scaffolds, for eksempel en Mac og en server, kjører hver sine celler. En celle kan nås som cell://vert/Navn over en WebSocket-bro. Broen bærer konvolutter uendret; tilgangsreglene sjekkes i cellene på begge sider.', 'Book 06 §8, Book 07 Scaffold, Book 08 Bridging')
f.boks(30, 100, 300, 300, 'gronn', 'Scaffold A', ['f.eks. agenten på Mac', '', 'celler', 'resolver', 'lagring'], str_=18)
f.boks(590, 100, 300, 300, 'gronn', 'Scaffold B', ['f.eks. haven.digipomps.org', '', 'celler', 'resolver', 'lagring'], str_=18)
f.boks(360, 200, 200, 100, 'bla', 'Bro', ['WebSocket', 'konvolutter'], midt=True, str_=17)
f.pil(330, 250, 355, 250); f.pil(560, 250, 585, 250)
f.tekst(460, 140, 'adresse:', 15, GRA, '400', 'middle'); f.tekst(460, 165, 'cell://vert/ChatCell', 17, INK, '700', 'middle')
f.boks(30, 430, 860, 80, 'gra', None, ['Samme betydning lokalt, offline eller over nett. Tilgang sjekkes i cellen, ikke i broen.'], str_=18)
f.lagre()

# 7 Skeleton
f = Fig('skeleton-flater', 'Én beskrivelse, flere skjermer', 'En CellConfiguration peker på celler og har et skjelett i JSON. Feltene i skjelettet er bundet til nøkkelstier i cellene, som Explore beskriver. Den samme beskrivelsen tegnes av nettleseren (Porthole) og av appen (Binding).', 'Book 12 Skeleton Spec, Book 22 Explore Contracts')
f.boks(30, 90, 300, 260, 'gul', 'CellConfiguration', ['cellereferanser', 'skjelett (JSON):', '  tekst, knapp, liste,', '  felt, faner …', 'bundet til nøkkelstier'], str_=17)
f.boks(380, 90, 220, 120, 'lilla', 'Explore', ['sjekker at', 'nøkkelstiene finnes'], str_=16)
f.boks(380, 240, 220, 110, 'gronn', 'Cellene', ['get / set', 'via resolveren'], str_=16)
f.boks(650, 90, 240, 110, 'bla', 'Nettleser', ['Porthole'], str_=17)
f.boks(650, 240, 240, 110, 'bla', 'App', ['Binding (SwiftUI)'], str_=17)
f.pil(330, 150, 375, 150); f.pil(330, 295, 375, 295); f.pil(600, 150, 645, 145); f.pil(600, 150, 645, 290)
f.boks(30, 400, 860, 100, 'gra', None, ['Endre flaten = endre skjelettet, uten å bygge appen på nytt.', 'Hver flate skal ha en vei tilbake til eierens egen entitet.'], str_=18)
f.lagre()

# 8 Formål
f = Fig('formaal-maal', 'Formål, mål og interesser', 'Et formål er en uttalt hensikt, for eksempel undervisning. Hvert formål kan ha mål som kan måles, og bevis viser om målet nås. Interesser grupperer formål etter tema. Et formål gir aldri tilgang i seg selv.', 'Book 09 Purpose and Interests, Book 23 Purpose Knowledge Base')
f.boks(30, 90, 260, 150, 'gul', 'Formål', ['uttalt hensikt', 'f.eks. «education»'], str_=17)
f.boks(330, 90, 260, 150, 'gronn', 'Mål', ['målbar suksess', '«fullføre modulen»'], str_=17)
f.boks(630, 90, 260, 150, 'bla', 'Bevis', ['viser om målet', 'er nådd'], str_=17)
f.pil(290, 165, 325, 165); f.pil(590, 165, 625, 165)
f.boks(30, 280, 560, 110, 'lilla', 'Interesser', ['tema som samler formål: sikkerhet, læring, samarbeid …'], str_=17)
f.pil(160, 280, 160, 245, stiplet=True)
f.boks(630, 280, 260, 110, 'rod', 'Ikke tilgang', ['formål er aldri', 'tillatelse alene'], str_=17)
f.boks(30, 420, 860, 80, 'gra', None, ['Book 23 er treet av kjente formål. Uten overvåking eller poengsum på personer.'], str_=18)
f.lagre()

# 9 EntityData
f = Fig('entitydata', 'Dine egne data: EntityData', 'EntityData er dataene en entitet holder under egen kontroll, lagret og betjent av EntityAnchorCell. Treet har røtter for person, formål, relasjoner, bevis og signerte avtaler. Hvem som eier dem står i cellen og kontraktene, ikke i dataene.', 'Book 37 EntityData')
f.boks(330, 90, 260, 110, 'gronn', 'EntityAnchorCell', ['lagrer og betjener treet'], str_=16, midt=True)
for i, (rot, t, farge) in enumerate([('person', 'profil, kontakt, språk', 'gul'), ('purposes', 'egne formål', 'bla'), ('relations', 'relasjoner', 'lilla'), ('proofs', 'bevis, medlemskap', 'rod'), ('signedAgreementEntity', 'signerte avtaler', 'gra')]):
    x = 30 + i * 174; f.boks(x, 260, 162, 120, farge, rot if len(rot) < 12 else 'avtaler', [t], str_=14); f.pil(460, 200, x + 81, 255)
f.boks(30, 420, 860, 80, 'gra', None, ['Eieren står i cellen og avtalene, ikke i JSON-en. Andre får bare det en kontrakt gir dem.'], str_=18)
f.lagre()
print('ok')
