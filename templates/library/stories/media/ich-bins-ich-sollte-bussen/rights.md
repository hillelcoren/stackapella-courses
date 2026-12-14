# Ich bin's, ich sollte büßen: image rights evidence

Checked 2026-12-14. Originals in raw/, downloaded with plain curl, one request at a time, from the BSB IIIF image
server (api.digitale-sammlungen.de), archive.org's IIIF server and the TU Berlin Architekturmuseum's public image link.
Finals made with sips only (BMP round trip strips metadata), long side 1600 px; JPEG quality 82 for 1.jpg and 2.jpg,
72 for 3.jpg (to stay under 600 KB); crops noted per file. Sizes: 1.jpg 441 KB, 2.jpg 517 KB, 3.jpg 526 KB, 1.48 MB in
all. Every printed word on each final was read; nothing demeans anyone. No drawn, painted, engraved or photographed
human figure is the subject of any final; 3.jpg has one man in a bowler hat standing small by the railing at the
right, incidental to the church. 3.jpg is the card (placement "card"); it is not tagged in the story.

No subject or file is used on another song page: checked every
/Users/hillel/Code/content-chorales/templates/library/stories/media/*/media.json (2026-12-14). Forster's 1539
songbook, St Nicholas' Church in Berlin and p. 42 of BG vol. 4 appear nowhere else. (Other pages use other pages of
BG vol. 4, the 1653 and 1662 Praxis pietatis melica, and an Innsbruck city photograph for Wer hat dich
so geschlagen; none of those is used here.)

SHA-1 of the raw files (shasum raw/*.jpg):
- bga_band04_0079.jpg 2b64c1c22c273b54eaa8cfa3fe433174f9e80c1b
- forster1539_bsb00031637_0044.jpg d5e5a888e8dc72813d1a0f8ec9833ad7472b68f8
- tu_architekturmuseum_57197-002_stiehl_nikolaikirche.jpg e5f65ef43fd5478addaf74dbf19b438604dba1b3
- considered/lyra2_1858_n48.jpg 7df207b3e2faadbecdc22ab9d7017fe5c1935fe7 (not used; see below)
- considered/lyra2_1858_n49.jpg a078069683c92303e1c2f27ca95feedbdb713eae (not used; see below)

Metadata saved in raw/: forster1539_bsb00031637_manifest_v2.json (BSB IIIF manifest), bga_community_meta.json
(archive.org item metadata; the uploader's address replaced with "(redacted: a private person)"),
tu_57197-002_europeana.json (the TU record as Europeana serves it); in raw/considered/ the Lyra Germanica item
metadata and the Staatsbibliothek zu Berlin METS for Bach's autograph score.

## Makers' death years
- Heinrich Isaac, the setting on 1.jpg: died Florence, 26 March 1517 (Canterbury Dictionary of Hymnology, "Henricus
  Isaac"; Bach Cantatas Website melody page, after Grove).
- Georg Forster, editor of the 1539 songbook: 1510 to 1568 (BSB record, "Forster, Georg, 1510-1568").
- Johann Sebastian Bach, music on 2.jpg: 1685 to 1750 (Bach Digital, source record P 25).
- Julius Rietz, editor of BG vol. 4: died 1877 (as in the O Sacred Head evidence; makers list of the song file).
- Otto Stiehl, photographer of 3.jpg: 24 June 1860 to 1940 (GND 124025285 as given in the Europeana agent record).
All the works on 1.jpg and 2.jpg were published before 1931 (US) and their makers died more than 100 years ago, so
they are out of copyright under life+70 (EU, Israel) and life+100 as well. For 3.jpg see its section: life+70 has run
(EU, Israel), but not life+100.

## 1.jpg: Forster, Ein außzug ... Teutscher liedlein (Nuremberg, 1539), No. 36, "H. Isaac"

- Item: Georg Forster, ed., "Ein außzug guter alter vñ newer Teutscher liedlein, einer rechten Teutschen art, auff
  allerley Instrumenten zubrauchen, außerlesen" (Nürnberg: Johannes Petreius, 1539; colophon "Getruckt zu Nürnberg bey
  Johan Petreio anno M.D.XXXIX."; "4 Stb.: D (68 Bl.), A (68 Bl.), T (81 Bl.), B (68 Bl.)"; RISM B I 1539/27; VD16 ZV
  18759). Holding institution "München, Bayerische Staatsbibliothek", call number "4 Mus.pr. 167#Mikroform", digital
  object bsb00031637, URN urn:nbn:de:bvb:12-bsb00031637-8. Manifest
  https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00031637/manifest
- Manifest "license": "https://creativecommons.org/publicdomain/mark/1.0/"; attribution "München, Bayerische
  Staatsbibliothek". (The Wer hat dich so geschlagen researcher recorded this scan as CC BY-NC-SA on 2026-12-10; the
  manifest read on 2026-12-14 says Public Domain Mark 1.0, and that is what is saved in raw/.)
- Page: canvas 44, inside the structure range "Stimme: D" (canvases 4 to 143), so the discantus partbook. File
  https://api.digitale-sammlungen.de/iiif/image/v2/bsb00031637_00044/full/full/0/default.jpg (1831 x 1317, from the
  microfilm). Whole image, resized to 1600 wide; no crop.
- What it shows: "XXXVI." and "H. Isaac.", a large ornamental capital I, three staves of the top voice with one flat,
  the words "[I]nßbruck ich muß dich lassen / ich far do hin mein strassen / in fremde lãd do hin / mein freud ist mir
  genomen / die ich nit weiß bekummẽ / wo ich im elend bin" with the last line repeated, and an empty staff. Type and
  music only.
- Caption facts: No. 36, "H. Isaac", Nuremberg 1539 (the scan; BSB record; Julian, "Hesse, Johann": "G. Forster's
  Ausszug ... Nürnberg, 1539, in a four-part setting by Heinrich Isaak"). Earliest known printing (Julian; the Wer hat
  dich so geschlagen story, reviewed). Sacred words later: Julian and the Canterbury Dictionary, "O Welt, ich muss dich
  lassen" (Nuremberg leaflet about 1555, book 1569). The caption does not say this partbook carries the tune.

## 2.jpg: Bach-Gesellschaft, Jahrgang 4 (1854), p. 42, the chorale

- Item: Internet Archive bach-gesellschaft-ausgabe ("Bach-Gesellschaft Ausgabe"), file "BGA Band 04" (Johann
  Sebastian Bach's Werke, Jahrgang 4, Passionsmusik nach dem Evangelisten Matthäus, ed. Julius Rietz, Leipzig:
  Breitkopf & Härtel, 1854), leaf 79 = printed p. 42. Image
  https://iiif.archive.org/image/iiif/2/bach-gesellschaft-ausgabe%2FBGA%20Band%2004_jp2.zip%2FBGA%20Band%2004_jp2%2FBGA%20Band%2004_0079.jp2/full/full/0/default.jpg
  (2488 x 3351, bitonal). This is the arranger's own source page (song file licence.source; DIFFS.md). Whole page,
  resized to 1600 high.
- As for the O Sacred Head page from the same file: a community upload, not a library scan. The IA record
  (raw/bga_community_meta.json) has "collection": "opensource", "community"; the uploader is a private person;
  "licenseurl": "https://creativecommons.org/publicdomain/mark/1.0/"; no holding library, call number or scanning
  institution.
- Why it is public domain: printed in Leipzig in 1854; the music is Bach's (died 1750) and the editor Julius Rietz
  died in 1877; nothing on the page is by anyone later. Out of copyright everywhere (US: published before 1931; EU,
  Israel life+70 and life+100 long past). A faithful scan of a flat public domain page adds no new copyright (US
  Bridgeman v. Corel; EU Art. 14 DSM Directive 2019). The BSB copies of BG vol. 4 are labelled NoC-NC and were not
  used (see the O Sacred Head evidence).
- What it shows: "CHORAL. CORO I. II.", five staves (Soprano with "Oboe I. II. Violino I. col Soprano"; Alto with
  "Violino II coll'Alto"; Tenore with "Viola col Tenore"; Basso; Organo e Continuo, figured), four flats, C, the one
  stanza under every voice, fermatas at line ends, footer "B. W. IV." No figures.
- Caption facts: No. 10 (Netherlands Bach Society list; Bach Digital BWV 244/10); both choirs ("Coro I. II.") after
  the Coro I "Herr, bin ich's?" on p. 41 (scan, leaf 78; contents, leaf 34); A flat (four flats; song file key Ab).

## 3.jpg (card): Otto Stiehl, St Nicholas' Church, Berlin, south side, 1897 to 1898

- Record: Architekturmuseum der TU Berlin, Inv. Nr. 57197,002, "Nikolaikirche, Berlin: Ansicht von Süden (aus: Skizzen-
  und Fotoalbum 12)"; creator GND 124025285 (Europeana agent: "Stiehl, Otto", born 1860-06-24, died 1940);
  "1897-1898 (Herstellung)"; "Foto auf Papier"; description "Architekturmuseum der TU Berlin, Inv. Nr. 57197,002. Werk
  und Digitalisat sind gemeinfrei, aber wir freuen uns über einen Bildnachweis."; edmRights
  "http://creativecommons.org/publicdomain/zero/1.0/"; isShownAt https://doi.org/10.25645/9738-x3yx. Read through the
  Europeana API (record /08535/item_GS5OEKJKXYMHPN3JTUDBOOWUWQPCJK2Q, saved as raw/tu_57197-002_europeana.json).
- File: https://architekturmuseum.ub.tu-berlin.de/index.php?BEX=21334899 (3000 x 2067, the mounted album leaf, with
  the handwriting "Berlin S. Nicolai" and "Südseite" on the mount). Crop: y 250 to 1765, x 485 to 2525 (sips
  --cropOffset 250 485, 1515 x 2040), the photograph alone inside the mount, so the handwriting is left out; resized
  to 1600 x 1188.
- Public domain: the museum states that the work and the scan are in the public domain and marks them CC0 1.0. Stiehl
  died in 1940, so the photograph is out of copyright under life+70 in the EU (since 2011) and Israel; in the US an
  unpublished photograph by a known author is protected for life+70, which has also run (and if it was published
  before 1931 it is PD there anyway). It is NOT out of copyright under life+100 (Mexico) until 2041. The guide asks
  for US, EU and Israel; the lead may prefer to swap it if life+100 is wanted for cards (see "Considered" below).
- What it shows: the south side of the church through bare trees, a stepped gable, tall pointed windows, a side
  aisle with a pointed doorway, a pale Baroque stone front with a curved top behind an iron railing on the right; one
  man in a bowler hat stands small behind the railing. Not a map, not a bird's-eye view; landscape (1.35 to 1).
- Caption facts: date and photographer from the record. Crüger cantor of St Nicholas' from 1622 (Julian, "Crüger,
  Johann", pp. 271 to 272: "In 1622 he was appointed Cantor of St. Nicholas's Church at Berlin"; ADB: "schon 1622
  eine Berufung nach Berlin als Cantor an der Nicolaikirche"). Crüger printed the first of Gerhardt's hymns (Canterbury
  Dictionary, "Paul Gerhardt"; NDB "Crüger, Johannes": Praxis pietatis melica, Berlin 1647, first prints 15 texts of
  his friend Gerhardt). Gerhardt a minister there (Julian, "Gerhardt, Paulus", p. 409: "In July, 1657, he returned to
  Berlin as third diaconus of St. Nicholas's church"; Canterbury: "third deacon of St Nicholas' Church, Berlin
  (1657-67)"). The caption does not claim the church looked this way in their day.

## Considered and not used

- Bach's own score, Staatsbibliothek zu Berlin, Mus.ms. Bach P 25, page 32 (No. 9e and No. 10): the SBB METS
  (raw/considered/sbb_PPN845642332_mets.xml) marks the digitization "Public Domain Mark 1.0", so it would be clean. Not
  used because the brief allows 3 pictures and the Forster page carries the tune's own story. Also, SBB's image server
  answered 500 and 429 to every request for image 36 on 2026-12-14; the only file reached was Bach Digital's copy
  (BachDigitalSource_derivate_00056712, db_bachp0025_page032.jpg, kept in research/ only), whose site-wide default
  licence is CC BY-NC 4.0, so it is not offered. If the lead wants it later, take
  https://content.staatsbibliothek-berlin.de/dc/PPN845642332-00000036/full/full/0/default.jpg (2871 x 4340) from SBB.
- Catherine Winkworth, Lyra Germanica, Second Series (London, 1858), pp. 29 and 30 (University of California Libraries,
  IA lyragermanicasec00bunsrich, "NOT_IN_COPYRIGHT"; Winkworth died 1878): clean, with her English of our stanza at the
  top of p. 30, but the same book (another page) is already on the Now Thank We All Our God page, and three pictures is
  the limit. Kept in raw/considered/.
- Meydenbauer's photogrammetric view of St Nicholas' from the north-east (TU Inv. 46218, Meydenbauer died 1921, CC0):
  passes life+100, but portrait-shaped; every card in the library is landscape.
- KU Leuven glass slide of St Nicholas', west front (Public Domain Mark, photographer unknown, 1910 to 1939): maker
  and date too vague to show the reasoning.
- Paul Wittig's measured drawing of the west front (TU Inv. 46216; Wittig 1853 to 1943): a drawing, and fails life+100.
