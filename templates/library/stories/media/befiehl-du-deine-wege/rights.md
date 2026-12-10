# Befiehl du deine Wege: image rights evidence

Checked 2026-12-10. Originals in raw/, downloaded with plain curl, one request at a time, from the BSB IIIF image
server (api.digitale-sammlungen.de), iiif.archive.org and the Rijksmuseum (id.rijksmuseum.nl, iiif.micr.io). Finals
made with sips only (BMP round trip strips metadata), long side 1600 px, JPEG quality 82; crops noted per file. Every
printed word on each final was read; nothing demeans anyone. No person is the subject of any final; 4.jpg shows
houses and a church from above, with no figures large enough to make out. No file is used on another song page: the
sister page o-sacred-head-now-wounded uses the 1662 Praxis (p. 287) and BG vol. 4 p. 214; this page uses the 1653
Berlin Praxis and BG p. 186, and the 1653 Praxis page used on now-thank-we-all-our-god (image 240) is a different page.
No BSB "non-commercial" copy is used.

SHA-1 of the raw files (shasum raw/*.jpg):
- ppm1653_bsb00065813_0315_p610-611.jpg 65dbee0f4d3e70aeb65adfcd39ff1c8e6dfc6ded
- ppm1653_bsb00065813_0430_p840-841.jpg a3b20e477f6b2e1784b67e1f5398bdd00610eb51
- bga_community_band04_0223.jpg d142a30e3f210d837cd8a402aa71ed4480a2690b
- rijks_RP-F-F13386_full.jpg cdbd6b4e48bd4bc001345f9816e2897afbec4183

Metadata saved in raw/: ppm1653_bsb00065813_manifest_v3.json (BSB IIIF manifest), bga_community_meta.json (Internet
Archive item record), rijks_RP-F-F13386_record.json (Rijksmuseum Linked Art record) and rijks_stiehm_person.json
(the museum's record of the photographer).

## Makers' death years (life+100 check)
- Paul Gerhardt, words: 12 March 1607 to 27 May 1676 (Wikipedia, "Paul Gerhardt").
- Johann Crüger, compiler of the Praxis: 1598 to 1662 (BSB manifest heading "Crüger, Johann, 1598-1662").
- Hans Leo Hassler, tune: died 8 June 1612 (arranger's NOTES.md; Wikipedia "Hans Leo Hassler").
- Christoph Knoll, words of "Herzlich tut mich verlangen" on 2.jpg: 1563 to 1621 (German Wikipedia "O Haupt voll
  Blut und Wunden", quoted in the sister page's rights.md).
- Johann Sebastian Bach, harmony: died 28 July 1750 (NOTES.md; Wikipedia).
- Julius Rietz, editor of BG vol. 4: 28 December 1812 to 12 September 1877 (NOTES.md; Wikipedia "Julius Rietz").
- Johann Friedrich Stiehm, photographer of 4.jpg: born 22 February 1826, died 20 July 1902 (Rijksmuseum person
  record, raw/rijks_stiehm_person.json).
All died before 1926, so every file is out of copyright under life+100 (Mexico) as well as life+70 (EU, Israel), and
all were published before 1931 (US).

## 1.jpg: Praxis pietatis melica, Berlin 1653, p. 610, No. 322

- Item: Johann Crüger, PRAXIS PIETATIS MELICA. Das ist: Vbung der Gottseligkeit in Christlichen und trostreichen
  Gesängen (Berlin: Christoph Runge, 1653; note "Gedruckt zu Berlin, und verleget von Christoff Runge, Anno 1653."),
  18°. Holding institution "München, Bayerische Staatsbibliothek", call number "Res/Liturg. 1374 a#Mikroform" (the
  scan was made from a microform), VD17 12:121769R, RISM DKL 1653,04, WorldCat 166075572,
  URN urn:nbn:de:bvb:12-bsb00065813-1. Manifest https://api.digitale-sammlungen.de/iiif/presentation/v3/bsb00065813/manifest
- Manifest "rights": "https://creativecommons.org/publicdomain/mark/1.0/"; requiredStatement "Holding institution:
  München, Bayerische Staatsbibliothek; Digitized by: Bayerische Staatsbibliothek".
- Page: canvas 315 (label "(0315)"), a two-page opening, pp. 610 and 611; file
  https://api.digitale-sammlungen.de/iiif/image/v2/bsb00065813_00315/full/full/0/default.jpg (1607 x 1753). Found
  with the BSB IIIF full-text search (q=wolcken: canvas 315, "Deß/der den himmel lenckt wolcken/lufft und winden").
- Crop: x 128 to 818, y 35 to 1725, to the left-hand page (p. 610); the facing page and the dark book edge are cut
  away. Some words at the gutter are cut by the binding in the scan itself.
- What it shows: running head "610 Vom Christlichen"; verses 16 to 18 of the previous hymn, signed "Paul. Gerhard.";
  "322. Mel. Lobet GOtt unsern HErren."; "BEfiehl du deine wege/ Vnd was dein hertze kränckt/ Der allertreusten
  pflege Deß/der den himmel lenckt/ Der wolcken/ lufft und winden Gibt wege/ lauf und bahn/ Der wird auch wege finden/
  Da dein fuß gehen kan."; verse 2 "Dem HErren must du trauen ... Es muß erbäten seyn."; catchword "3. Dein". Type only.
- Caption facts: first printing 1653 in Crüger's Praxis (NOTES.md, from Wikipedia "Befiehl du deine Wege": "first
  published 1653 in Crüger's Praxis pietatis melica"); this is that 1653 Berlin edition. The "Mel." line is on the
  page. That Bach used Hassler's tune and not the 1603 tune "Lobet Gott unsern Herren": NOTES.md, "The tune".

## 2.jpg: Praxis pietatis melica, Berlin 1653, pp. 840 and 841, No. 436

- Same item and manifest as 1.jpg. Canvas 430 (label "(0430)"), pp. 840 and 841; file
  https://api.digitale-sammlungen.de/iiif/image/v2/bsb00065813_00430/full/full/0/default.jpg (1607 x 1772). Found
  with the full-text search (q=verlangen: canvas 430, "Herklich thut mich verlangen Nach einem felign end").
- Crop: x 148 to 1553, y 30 to 1730, to the two pages; the dark book edges at both sides are cut away. Both pages are
  kept because the melody starts at the foot of p. 840 and ends at the top of p. 841.
- What it shows: running heads "Sterbelieder."; the end of a hymn (verses 2 to 6, "Ewiglich preisen/ Amen."); "436.",
  melody over figured bass in two systems, label "Hertzlich thut mich."; on p. 841 "HErtzlich thut mich verlangen
  Nach einem selign end / Weil ich hie bin umbfangen Mit trübsal und elend" and verses 2 to 4; catchwords "Nn" and
  "5. Ob". Type and music only.
- Caption facts: that Hassler's melody became known by this hymn's name, and that Bach sets Befiehl du deine Wege to
  it: NOTES.md ("Bach sets this hymn to Hassler's tune ('Herzlich tut mich verlangen', the Passion Chorale)"); German
  Wikipedia "O Haupt voll Blut und Wunden" (quoted in the sister page's rights.md): Hassler's melody "Bereits 1613 ...
  dem 1599 entstandenen Text von Christoph Knoll ... 'Herzlich tut mich verlangen nach einem sel'gen End' zugeordnet".
  "Songs for dying" translates the running head.

## 3.jpg: Bach-Gesellschaft, Jahrgang 4 (1854), p. 186, the chorale

- Item: Internet Archive bach-gesellschaft-ausgabe ("Bach-Gesellschaft Ausgabe"), file "BGA Band 04" (Johann
  Sebastian Bach's Werke, Jahrgang 4, Passionsmusik nach dem Evangelisten Matthäus, ed. Julius Rietz, Leipzig:
  Breitkopf & Härtel, 1854), leaf 223 = printed p. 186. Image
  https://iiif.archive.org/image/iiif/2/bach-gesellschaft-ausgabe%2FBGA%20Band%2004_jp2.zip%2FBGA%20Band%2004_jp2%2FBGA%20Band%2004_0223.jp2/full/full/0/default.jpg
  (2488 x 3351, bitonal). This is the arranger's own source scan (NOTES.md). Whole page, resized to 1600 high.
- Plainly: this is a community upload, not a library scan. The IA record (raw/bga_community_meta.json) has
  "collection": "opensource", "community"; "uploader" a private person; "scanner": "Internet Archive HTML5 Uploader
  1.7.0"; "licenseurl": "https://creativecommons.org/publicdomain/mark/1.0/". It names no holding library or call number.
- Why it is still public domain: the page is the Bach-Gesellschaft edition printed in Leipzig in 1854; the music is
  Bach's (died 1750) and the editor Julius Rietz died in 1877; nothing on the page is by anyone later. A faithful
  scan of a flat public domain page adds no new copyright (US Bridgeman v. Corel; EU Art. 14 DSM Directive 2019).
  The BSB copies of BG vol. 4 are all "No Copyright - Non-Commercial Use Only", so not used (see the sister page's
  rights.md for that search).
- What it shows: "186", "CHORAL. CORO I. II.", five staves (Soprano with Flauto traverso I. II., Oboe I. II.,
  Violino I; Alto with Violino II; Tenore with Viola; Basso; Organo e Continuo), two sharps, words of verse 1 in two
  lines ("Befiehl du deine Wege und was dein Herze kränkt" / "Der allertreusten Pflege dess, der den Himmel lenkt;"),
  the second system to "kann."; then "RECITATIVO. CORO I." for Evangelist, Pilati Weib, Pilatus and Continuo, "Auf
  das Fest aber hatte der Landpfleger Gewohnheit, dem Volk einen Gefangenen loszu-". Footer "B. W. IV.".
- Caption facts: No. 44 in today's numbering, our notes from this page, Bach's key, first half written once with a
  repeat: NOTES.md ("What our file sings", "Source"). The recitative's subject is on the page.

## 4.jpg (card): Johann Friedrich Stiehm, Berlin from the palace, 1868 to 1870

- Record: Rijksmuseum RP-F-F13386, https://id.rijksmuseum.nl/200349967 (raw/rijks_RP-F-F13386_record.json). Titles
  "Gezicht op Berlijn vanuit het Berliner Stadtschloss, met links het Rotes Rathaus en rechts de Nikolaikirche"; on
  the object "Berlin, v. Schloss n. d. Königs-Str."; series "Ansichten von Deutschland / Berlin und Potsdam"; printed
  number "No. 178."; "photographer: Johann Friedrich Stiehm (mentioned on object), Berlin"; albumen print
  ("albuminedruk"), stereograph, mount 87 x 177 mm; date "1868 - 1870".
- Rights: the record's digital object carries "https://creativecommons.org/publicdomain/mark/1.0/" (the metadata is
  CC0).
- File: https://iiif.micr.io/Qalpp/full/max/0/default.jpg (3760 x 2442, the whole stereo card), via the record's
  VisualItem 202349967 and digital object 500496690791031115068.
- Crop: x 1 to 2251, y 1 to 1261: the upper part of the left half of the stereo pair, landscape. Cut away: the right
  half, the orange label strip, and the lower part with the Lange Brücke and the Great Elector's equestrian statue
  (a sculpted figure), so no figure of a person is in the final.
- Photographer: Johann Friedrich Stiehm, 22 February 1826 to 20 July 1902 (Rijksmuseum person record, with VIAF
  137961693 and Wikidata Q55072913).
- What it shows: the Rotes Rathaus tower on the left with the building still in scaffolding (consistent with the
  museum's date), the single west spire of St Nicholas' Church on the right, rooftops,
  and a row of houses and shops in front. The church's identity is the museum's title.
- Caption facts: Crüger "the cantor and organist at the Nicolaikirche in Berlin"; Gerhardt called in 1657 "to serve
  as a Deacon (Associate Pastor) to the Nikolaikirche of Berlin" and "removed from his position in 1666" (Wikipedia,
  "Paul Gerhardt", read 2026-12-10). The caption does not claim the church looked this way in Gerhardt's day.

## Not used
- Hassler, Lustgarten neuer teutscher Gesäng (Nuremberg, 1601): no scan found with a clean licence (as on the sister
  page); 2.jpg carries the tune instead.
- Berlin card candidates: Albrecht Meydenbauer's Lichtdrucke of the Nikolaikirche (Architekturmuseum TU Berlin, Inv.
  46216 to 46218, CC0): undated and portrait-shaped. Otto Stiehl's 1897/98 photographs (Inv. 57197,001 and ,002, CC0):
  Stiehl died 1940, so not life+100. Johann Heinrich Hintze's 1827 painting (Märkisches Museum): portrait-shaped,
  and the Commons file names no licence from the museum. KU Leuven glass slide: dated 1910 to 1939.

2.jpg re-saved with sips at quality 58 (from raw/2-q82.jpg) to meet the story check's 600 KB cap (2026-12-11).
