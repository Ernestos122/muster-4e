import subprocess, sys, os, glob
U='/mnt/user-data/uploads'
role={  # slug prefix -> (role, note)
 'core-rulebook-4e':('core','4th edition rulebook (c) 2004; rules pp.2-90 = PDF pp.21-109 (offset +19)'),
 'codex-space-marines-4e':('codex','4th edition codex; primary Space Marine source'),
 'codex-space-marines-4e-partial':('duplicate','pages 20-52 only, blurrier scan of the same book'),
 'codex-space-marines-3e':('codex-version','3rd edition codex, kept as its own list (space-marines-3e); the book the Blood Angels, Dark Angels, Space Wolves and Armageddon supplements were written for'),
 'codex-imperial-guard-3e':('codex-version','1999 codex, kept as its own list (imperial-guard-3e); parent book for Catachans'),
 'codex-imperial-guard-4e':('codex','2003 Imperial Guard codex (doctrines)'),
 'codex-chaos-space-marines-a':('codex-version','1999 codex, kept as its own list (chaos-space-marines-3e)'),
 'codex-chaos-space-marines-b':('codex','84-page codex, (c) 2002'),
 'codex-dark-eldar':('codex-version','(c) 1998 first printing, list dark-eldar; printed pp. 36-39 missing from the scan'),
 'codex-dark-eldar-rev':('codex','second printing, (c) 1998, 2001 (file name says 3.5); a different list from the first printing (changed points, Wych army); not yet extracted. Supplies pp. 36-39 for the 1998 list'),
 'codex-eldar':('codex-version','3rd edition codex, kept as its own list (eldar)'),
 'codex-eldar-4e':('codex','4th edition codex (2006), list eldar-4e'),
 'codex-tau-empire':('codex','4th edition codex (2005)'),
 'codex-space-wolves':('codex-supplement','needs Codex Space Marines'),
 'codex-daemonhunters-alt':('second-scan','low-resolution second scan of Codex Daemonhunters; supplies printed p. 16 (armoury), missing from the main scan'),
 'citadel-journal-41':('magazine','Citadel Journal 41, 52 pages. Genestealer Cults part two on printed pp. 2-13 (PDF pp. 4-15): errata to part one, Invasion Force variant list, modelling guide, two missions, special characters Janos Armistadt and Manos the Mad. Extracted 2026-12-22'),
 'white-dwarf-270-uk':('magazine','White Dwarf 270, UK edition, June 2002, 118 pages (PDF page = printed page + 4). Chapter Approved on printed pp. 86-93: Dark Eldar revisions (the changes of the second printing), Kult of Speed Warboss on a warbike (p. 89, extracted), Space Wolves Q&A (pp. 90-91), Q&A introduction and Emperor\'s Champion (pp. 92-93), not yet extracted'),
 'white-dwarf-266':('magazine','White Dwarf 266, US edition, March 2002, 90 pages. It does NOT hold the Dark Angels amendments the Q&A cites (those are in the UK edition, February 2002). 40k content: Index Astartes Thousand Sons (PDF pp. 39-46), Chapter Approved psychic powers preview (PDF pp. 55-58), a battle report'),
 'codex-orks-4e':('codex','Codex Orks 4th edition (2008); list orks-4e. 73 PDF pages, no cover'),
 'codex-tyranids-4e':('codex','Codex Tyranids 4th edition (2005); list tyranids-4e. Low-resolution scan, pages out of printed order'),
 'codex-black-templars-4e':('codex','Codex Black Templars (2005); list black-templars-4e. 300 dpi with a scanner text layer'),
 'codex-chaos-space-marines-4e':('codex','Codex Chaos Space Marines 4th edition (2007); list chaos-space-marines-4e'),
 'codex-chaos-daemons-4e':('codex','Codex Chaos Daemons (2008); list chaos-daemons'),
 'codex-dark-angels-4e':('codex','Codex Dark Angels 4th edition (2007); list dark-angels-4e'),
 'codex-blood-angels-4e':('codex','Codex Blood Angels, White Dwarf June-July 2007, official PDF marked as revised for 5th edition; list blood-angels-4e. Born-digital text layer'),
 'imperial-armour-3':('imperial-armour','Imperial Armour Volume Three: The Taros Campaign (313 PDF pages, scan). Not yet extracted'),
 'imperial-armour-4':('imperial-armour','Imperial Armour Volume Four: The Anphelion Project (177 PDF pages, with a text layer). Not yet extracted'),
 'codex-armageddon-complete':('codex','complete scan of Codex Armageddon, covers included (36 pages; PDF page = printed page + 2). Supplies printed pp. 30-31, which the first scan lacks; use this file as the full book'),
 'core-rulebook-3e-complete':('reference','complete 3rd edition rulebook, 292 pages, including the army lists the first scan lacks. Lists are bound out of printed order (Space Marines PDF 170-182, Dark Eldar 183-189, Tyranids 190-196, Eldar 197-209, Chaos 211-221, Imperial Guard 222-231, Orks 232-240, Sisters of Battle 241-245, Heroes of the Imperium 246-249). Only PDF pp. 160-292 are in the text cache'),
 'core-rulebook-3e':('reference','3rd edition rulebook, pp. 1-163 only (rules and scenarios; the army lists at the back are not in the scan). Used for weapon profiles the codexes do not print'),
 'codex-craftworld-eldar':('codex-supplement','(c) 2000; needs Codex Eldar'),
 'codex-blood-angels':('codex-supplement','needs Codex Space Marines'),
 'codex-dark-angels':('codex-supplement','(c) 1999; needs Codex Space Marines'),
 'codex-armageddon':('codex-supplement','Black Templars, Salamanders, Steel Legion, Speed Freeks'),
 'codex-catachans':('codex-supplement','needs Codex Imperial Guard'),
 'codex-assassins':('codex-supplement',''),
 'codex-eye-of-terror':('codex-supplement','(c) 2003; Lost and the Damned, 13th Company, Cadians, Ulthwe'),
 'trial-':('superseded','3rd-edition trial rules, folded into the 4th edition rulebook'),
 'qa-':('qa','Chapter Approved Q&A compilation'),
 'errata-carnage':('scenario','single-page scenario'),
 'errata-heroes-villains':('article','White Dwarf character article'),
 'chapter-approved':('annual','Chapter Approved compilation'),
 'index-astartes':('articles','Index Astartes compilation'),
 'imperial-armour':('vehicles','Imperial Armour book'),
 'battlezone-cityfight':('expansion','3rd-edition Cityfight'),
 'feral-orks-list':('army-list','Chapter Approved army list'),
 'grey-knights-deathwatch':('article','Index Astartes article'),
 'genestealer-cult':('army-list','magazine army list'),
 'harlequins':('army-list','magazine army list'),
 'adeptus-titanicus':('army-list','Titan rules'),
 'emperor-titans':('army-list','Titan rules'),
}
def lookup(slug):
    best=None
    for k,v in role.items():
        if slug==k or slug.startswith(k):
            if best is None or len(k)>len(best[0]): best=(k,v)
    return best[1] if best else ('codex','')
out=['# BOK source index. One entry per uploaded file.','# text: how the page text was obtained. status: text extraction progress.','sources:']
for man in ('manifest.tsv','manifest23.tsv','manifest4.tsv','manifest5.tsv','manifest6.tsv','manifest7.tsv','manifest8.tsv','manifest9.tsv','manifest10.tsv'):
    for line in open(f'/home/claude/bok/scripts/{man}'):
        slug,file=line.rstrip('\n').split('\t')
        n=int(subprocess.run(['pdfinfo',f'{U}/{file}'],capture_output=True,text=True).stdout.split('Pages:')[1].split()[0])
        done=len(glob.glob(f'/home/claude/bok/text/{slug}/p*.txt'))
        fonts=len(subprocess.run(['pdffonts',f'{U}/{file}'],capture_output=True,text=True).stdout.splitlines())-2
        r,note=lookup(slug)
        out.append(f'  - id: {slug}')
        out.append(f'    file: "{file}"')
        out.append(f'    pages: {n}')
        out.append(f'    role: {r}')
        out.append(f'    text: {"text-layer" if fonts>0 and slug!="imperial-armour-1" else "ocr"}')
        out.append(f'    status: {"done" if done>=n else f"{done}/{n} pages"}')
        if note: out.append(f'    note: "{note}"')
out.append('duplicates_ignored:')
out.append('  - "24cf5815-Warhammer_40k_-_Codex_-_Errata_-_Heros__Villains_1.pdf  # byte-identical to errata-heroes-villains"')
out.append('  - "688a1956-Witch_Hunters_3rd.pdf  # byte-identical to codex-witch-hunters"')
out.append('  - "Warhammer_40k_-_Codex_-_Dark_Eldar_1.pdf  # byte-identical to codex-dark-eldar"')
out.append('  - "Dark_Eldar__3ed_.pdf  # same scan as codex-dark-eldar, re-saved (identical page images)"')
out.append('  - "Download_-_MEGA_Dark_eldar.pdf  # second scan of codex-dark-eldar-rev (second printing), 150 dpi: use this one for page images"')
out.append('  - "ea97cd9c-image.png, 0bdfb860-image.png  # owner\'s photographs of Codex Eldar 3rd ed. printed pp. 36 and 37 (missing from the scan)"')
out.append('collated_copies:   # built by scripts/collate.py from the owner\'s scans; pages copied unchanged; kept outside this archive')
out.append('  - {file: "Codex Eldar 3rd ed complete.pdf", pages: 48, from: "codex-eldar PDF pp. 1-35, the two photographs (printed pp. 36-37), codex-eldar PDF pp. 36-46"}')
out.append('  - {file: "Codex Daemonhunters complete.pdf", pages: 67, from: "codex-daemonhunters PDF pp. 1-16, codex-daemonhunters-alt PDF p. 17 (printed p. 16), codex-daemonhunters PDF pp. 17-66"}')
out.append('  - {file: "Codex Dark Eldar 1998 with pp 36-39 from 2nd printing.pdf", pages: 48, from: "codex-dark-eldar PDF pp. 1-35, Download_-_MEGA_Dark_eldar.pdf PDF pp. 39-42 (printed pp. 36-39, second printing), codex-dark-eldar PDF pp. 36-44", note: "Mixed printings: the four inserted pages are the 2001 text"}')
out.append('  - {file: "bc2aa96a-40k_3e_-_Expansion_-_Armageddon.pdf", pages: 36, from: "codex-armageddon-complete as uploaded; already complete, nothing to collate"}')
open('/home/claude/bok/bok/sources.yaml','w').write('\n'.join(out)+'\n')
