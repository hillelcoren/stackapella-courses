# Wenn ich einmal soll scheiden: image rights evidence

Checked 2026-12-10. Originals in raw/, downloaded with plain curl, one request at a time, from the BSB IIIF image
server (api.digitale-sammlungen.de), iiif.archive.org and museum-digital (berlin.museum-digital.de). Finals made with
sips only (BMP round trip strips metadata), long side 1600 px, JPEG quality 82; crops noted per file. 4.jpg is kept
at its cropped size (1245 px wide), as the archive serves no larger file. Every printed word on each final was read;
nothing demeans anyone. No person is the subject of any final; 4.jpg has a rider, a carter and two walkers as tiny
staffage figures on the road, incidental to the town view. No file is used on another song page: the sister page
o-sacred-head-now-wounded uses the same 1662 Praxis copy but its p. 287 (canvas 339); this page uses p. 288 (canvas
340, the hymn's verse 9) and p. 782 (canvas 864). No BSB "non-commercial" copy is used.

SHA-1 of the raw files (shasum raw/*.jpg):
- ppm1662_bsb00096636_0340_p288.jpg 3f7774bd018827c40fb6b710babf778aa65dc66d
- ppm1662_bsb00096636_0864_p782.jpg 7c1fd35ffbd290bbc83c01fa06b2a5401f565869
- bga_community_band04_0285.jpg 422b8ffb376d9b70b798e5832ec783a43b374544
- museumdigital_66988_luebben_blatt51.jpg 3369dab749991caa75d7549bcf3cd9040df405a1

Metadata saved in raw/: ppm1662_bsb00096636_manifest_v3.json (BSB IIIF manifest), bga_community_meta.json (Internet
Archive item record), museumdigital_66988.json (museum-digital object record, with the image rights).

## Makers' death years (life+100 check)
- Paul Gerhardt, words: 12 March 1607 to 27 May 1676 (Wikipedia, "Paul Gerhardt").
- Johann Crüger, compiler of the Praxis: 1598 to 1662 (BSB manifest heading "Crüger, Johann, 1598-1662").
- Hans Leo Hassler, tune: died 1612 (NOTES.md; Wikipedia "Hans Leo Hassler").
- Christoph Knoll, words of "Herzlich tut mich verlangen" on 2.jpg: 1563 to 1621 (German Wikipedia "O Haupt voll
  Blut und Wunden", quoted in the sister page's rights.md).
- Johann Sebastian Bach: died 1750; Julius Rietz, editor of BG vol. 4: died 12 September 1877 (NOTES.md; Wikipedia).
- Julius Gottheil, draftsman of 4.jpg: 1810 to 1868; Johann Gabriel Ludwig Poppel, engraver: 1807 to 1882; Georg
  Michael Kurz, engraver: 1815 to 1883 (museum-digital record's people, raw/museumdigital_66988.json).
All died before 1926, so every file is out of copyright under life+100 (Mexico) as well as life+70 (EU, Israel), and
all were published before 1931 (US).

## 1.jpg: Praxis pietatis melica, Frankfurt 1662, p. 288, No. 199, verses 7 to 10

- Item: Johann Crüger, PRAXIS PIETATIS MELICA. Das ist: Vbung der Gottseligkeit, Jn Christlichen und trostreichen
  Gesängen (Franckfurt am Mayn: Balthasar Christoph Wust, 1662), 12°. Holding institution "München, Bayerische
  Staatsbibliothek", call number "Liturg. 1374 b", VD17 12:120252Z, RISM DKL 1662,07, WorldCat 166075574,
  URN urn:nbn:de:bvb:12-bsb00096636-7. Manifest https://api.digitale-sammlungen.de/iiif/presentation/v3/bsb00096636/manifest
- Manifest "rights": "https://creativecommons.org/publicdomain/mark/1.0/"; requiredStatement "Holding institution:
  München, Bayerische Staatsbibliothek; Digitized by: Bayerische Staatsbibliothek". (The twin copy bsb10592557,
  labeled NoC-NC, is not used.)
- Page: canvas 340, label "288 (0340)"; file
  https://api.digitale-sammlungen.de/iiif/image/v2/bsb00096636_00340/full/full/0/default.jpg (1017 x 2057). Found
  with the BSB IIIF full-text search (q=scheiden: canvas 340, "9. Wann ich einmal sol scheiden").
- Crop: x 168 to 980, y 40 to 1940, to the page alone: the glass page weight on the left, the facing page's edge on
  the right and the bookmark ribbon at the foot are cut away.
- What it shows: running head "288 Vom Leiden und Sterben"; the end of verse 6 ("stoß / Alsdann wil ich dich fassen In
  meinen arm und schoos."); verses 7 to 10, verse 9 "Wann ich einmal sol scheiden / So scheide mich von mir : Wann ich
  den tod sol leiden/So tritt du dann herfür: Wann mir am allerbängsten Wird umb das hertze seyn / So reiß mich aus den
  ängsten Krafft deiner angst und pein."; "P. Gerhard."; then "200. Das 63.Cap.Esaiä:Nach der Melod. HErr/ich habe
  mißgehandelt." and "WEr ist dieser / so herspringet ..." with verse 2. Type only.
- Note for the lead: the second line reads "So scheide mich von mir" in this copy where Bach's page (3.jpg) has "so
  scheide nicht von mir" (checked at full size: "mich", no "t"). Probably a misprint in this edition; the alt text
  quotes only the first line, and the caption does not quote it.
- Caption facts: verse 9 of O Haupt voll Blut und Wunden is Bach's No. 62 (NOTES.md: "Stanza 9 in No. 62", from
  Wikipedia "St Matthew Passion structure"); first in the Praxis in 1656 (NOTES.md, from Wikipedia); the start of the
  hymn, No. 199, is on p. 287 (the sister page's 1.jpg).

## 2.jpg: Praxis pietatis melica, Frankfurt 1662, p. 782, No. 536

- Same item and manifest as 1.jpg. Canvas 864, label "782 (0864)"; file
  https://api.digitale-sammlungen.de/iiif/image/v2/bsb00096636_00864/full/full/0/default.jpg (1017 x 2028). Found
  with the full-text search (q=abzuscheiden: canvas 865, "abzuscheiden Von dieser argen welt"; the hymn starts on the
  page before).
- Crop: x 108 to 988, y 40 to 1990, to the page alone (the glass page weight's edge on the left and the facing page
  cut away).
- What it shows: running head "782 Sterbelieder."; the end of verse 1 and verses 2 to 6 of a hymn, "Ewiglich preisen/
  Amen."; "536."; a melody over figured bass in three short systems, label "Hertzlich thut."; "HErtzlich thut mich
  verlangen Nach einem selign end/Weil ich hie bin umfan-". Type and music only.
- Caption facts: Hassler's melody known as "Herzlich tut mich verlangen" from Knoll's 1599 text (German Wikipedia "O
  Haupt voll Blut und Wunden", quoted in the sister page's rights.md); the book names that melody over O Haupt voll
  Blut und Wunden: p. 287 "199. Mel. Hertzlich thut mich verlangen." (the sister page's 1.jpg); Bach's No. 62 uses
  Hassler's tune (NOTES.md for befiehl-du-deine-wege and o-haupt: "the tune of O Haupt voll Blut und Wunden and Wenn
  ich einmal soll scheiden"). The English of the first line is ours. "Songs for dying" translates the running head.

## 3.jpg: Bach-Gesellschaft, Jahrgang 4 (1854), p. 248, the chorale

- Item: Internet Archive bach-gesellschaft-ausgabe, file "BGA Band 04" (ed. Julius Rietz, Leipzig: Breitkopf &
  Härtel, 1854), leaf 285 = printed p. 248. Image
  https://iiif.archive.org/image/iiif/2/bach-gesellschaft-ausgabe%2FBGA%20Band%2004_jp2.zip%2FBGA%20Band%2004_jp2%2FBGA%20Band%2004_0285.jp2/full/full/0/default.jpg
  (2488 x 3351, bitonal). The arranger's own source scan (NOTES.md). Whole page, resized to 1600 high.
- Plainly: a community upload, not a library scan ("collection": "opensource", "community"; uploader a private
  person; "licenseurl": "https://creativecommons.org/publicdomain/mark/1.0/"; no holding library named). Public domain
  all the same: an 1854 page of Bach (died 1750) edited by Rietz (died 1877); a faithful scan of a flat public domain
  page adds no new copyright (US Bridgeman v. Corel; EU Art. 14 DSM Directive 2019). The BSB copies of BG vol. 4 are
  "No Copyright - Non-Commercial Use Only", so not used.
- What it shows: "248"; the end of a recitative, "Jesus schriee abermal laut, und verschied." over the continuo;
  "CHORAL. CORO I. II.", five staves as on p. 186, no key signature, words "Wenn ich einmal soll scheiden, so scheide
  nicht von mir!" / "Wenn ich den Tod soll leiden, so tritt du dann herfür!", the second system to "Pein!". Footer
  "B. W. IV.".
- Caption facts: No. 62, our notes from this page, Bach's key: NOTES.md. "Jesus cried out once more and died" is our
  English for the recitative's last words on the page (Matthew 27:50).

## 4.jpg (card): Lübben, steel engraving, Brandenburgisches Album, sheet 51

- Record: museum-digital:berlin object 66988, https://berlin.museum-digital.de/object/66988 (JSON saved as
  raw/museumdigital_66988.json). Inventory "LGV-Archiv, C 12 G-3-074", Landesgeschichtliche Vereinigung für die Mark
  Brandenburg e.V., Archiv; "Stahlstich auf Tiefdruckpapier"; sheet 27.4 x 37 cm, image 13.8 x 20.8 cm; made
  ("Hergestellt") by B. S. Berendsohn, Hamburg, 1850 to 1856; drawing by Julius Gottheil (1810-1868); plate by Johann
  Gabriel Ludwig Poppel (1807-1882) and Georg Michael Kurz (1815-1883). Inscriptions per the record and the sheet: "J.
  Gottheil del.", "Poppel u. Kurz sc.", "51.", "LÜBBEN.", "Verlag u. Eigenthum v. B. S. Berendsohn in Hamburg."
- File: https://berlin.museum-digital.de/data/berlin/images/202007/luebben-stadtansicht-von-sueden-brandenburgisches-album-blatt-51-66988.jpg
  (1500 x 1077).
- Rights, plainly: the record's image entry says "rights": "CC BY", "owner": "Landesgeschichtliche Vereinigung für die
  Mark Brandenburg e.V., Archiv", "creator": "Thomas Voßbeck, 2020" (the photographer of the sheet). The engraving
  itself is public domain by age (all three makers died by 1883; published 1850 to 1856). A faithful photograph of a
  flat public domain print has no copyright of its own in Germany (UrhG section 68, in force since June 2021) or the
  EU (Art. 14 DSM Directive), nor in the US (Bridgeman v. Corel). The credit line names the archive and the
  photographer anyway, which meets CC BY whichever view is taken. This is not a "non-commercial" label.
- Crop: x 122 to 1367, y 94 to 912, inside the plate's image border: the margins, the artists' names, "51.", the title
  and the publisher's line are cut away. Not enlarged.
- What it shows: Lübben from the south across fields with haystacks; St Nicholas' church tower (domed, with lantern)
  in the middle; other towers and houses among poplars; on the road at left a horse and cart, a rider with a dog and
  two walkers, all tiny.
- Caption facts: the record's description: "Bestimmend ist die barocke Stadtpfarrkirche St. Nikolai, die in
  Erinnerung an Paul Gerhardt (1607–1676), der hier 1669–1676 als Archidiakon wirkte, seit 1930 nach ihm benannt
  ist." Wikipedia "Paul Gerhardt": called as archdeacon of Lübben in October 1668, "he died on 27 May 1676" there.
  The two sources differ by a year on the start, so the caption says only "in his last years".

## Not used
- Hassler's 1601 Lustgarten: no cleanly licensed scan found (see the sister page); 2.jpg carries the tune.
- Other Lübben pictures: "Lübben 1860.jpg" and "Marktplatz Lübben um 1830.jpg" on Commons (from eBay and a 1997
  local calendar, no holding library); Camillo Zschille's multi-view sheet (includes a portrait); Erwin Spindler's
  view (no holding library, and the painter's death year not confirmed); Deutsche Fotothek Lübben photographs ("In Copyright - Educational
  Use"); the Lübben castle museum's "View of Lübben" (CC BY-NC-SA).
