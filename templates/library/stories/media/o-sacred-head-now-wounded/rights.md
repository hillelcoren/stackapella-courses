# O Sacred Head, Now Wounded: image rights evidence

Checked 2026-12-10; 2.jpg and the card replaced the same day at the coordinator's request (the site has paid plans,
so no "non-commercial" scans; no maps or bird's-eye views as the card). Originals in raw/, downloaded with plain
curl, one request at a time, from the BSB IIIF image server (api.digitale-sammlungen.de), archive.org and the
Deutsche Fotothek (fotothek.slub-dresden.de). Rejected originals are in raw/rejected/. Finals made with
sips only (BMP round trip strips metadata), long side 1600 px, JPEG quality 82; crops noted per file. Every printed
word on each final was read; nothing demeans anyone. No drawn, painted, engraved or photographed human figure is in
any final as its subject; 4.jpg has a few small children and figures on the cleared plot, incidental to the
buildings. No subject or file is used on another song page (checked stories/*/media/media.json and
content-marketing stories/media/*/media.json: no Thomaskirche, no 1662 Praxis, no Bach-Gesellschaft page, no Christ
in Song).

SHA-1 of the raw files (shasum raw/*.jpg):
- ppm1662_bsb00096636_0339_p287.jpg 0725dab848cee02589809649004d01346ea69b86
- bga_community_band04_0251.jpg 1eec68db91154eb15c8497f811a3eee6f9ad18fc
- christinsong1869_n205_p178.jpg 974c2be2ade71e202023def5dab03a8acfcdf3e3
- fotothek_df_dat_0014660_001.jpg d72c919393356dcd2a81487e57c7b077688031e6
- rejected/bg1854_bsb11131447_0258_p214.jpg 2264045486de055ee98a775a81790fbf4d298fbb (BSB, NoC-NC)
- rejected/rijks_RP-P-2018-979_leipzig.jpg 14ab426a9540100d9362db4b0ffb7e2880383a9d (bird's-eye view)

Metadata saved in raw/: ppm1662_bsb00096636_manifest_v3.json, bga_community_meta.json, christinsong1869_meta.json
and christinsong1869_pages.json, fotothek_df_dat_0014660_europeana.json; in raw/rejected/ the BSB BG manifests, the
Rijksmuseum record and the Europeana record of the 1880 Fotothek photo.

## Makers' death years (life+100 check)
- Paul Gerhardt, words: 12 March 1607 to 27 May 1676 (Wikipedia, "Paul Gerhardt").
- Johann Crüger, compiler of the Praxis: 1598 to 1662 (BSB record heading "Crüger, Johann, 1598-1662"; Wikipedia).
- Hans Leo Hassler, tune: died 1612 (arranger's NOTES.md, Wikipedia "Hans Leo Hassler"; German Wikipedia
  "O Haupt voll Blut und Wunden": "Hans Leo Haßler (1564–1612)").
- Johann Sebastian Bach, harmony: died 28 July 1750 (Wikipedia).
- Julius Rietz, editor of BG vol. 4: 28 December 1812 to 12 September 1877 (Wikipedia, "Julius Rietz").
- James Waddel Alexander, English: March 13, 1804 to July 31, 1859 (Wikipedia; Schaff on 3.jpg: "d. 1859").
- Philip Schaff, editor of Christ in Song: 1819 to 1893 (IA creator heading "Schaff, Philip, 1819-1893").
- Catherine Winkworth (the three lines ending the previous hymn on 3.jpg, her version of Gerhardt's "O Welt, sieh
  hier dein Leben", per Schaff's heading on p. 175 read in the IA text): died 1878 (Schaff's p. 178 note names her;
  death year from the Abide/Now Thank We All evidence files, Winkworth 1878).
- Hermann Walter, photographer of 4.jpg: 10 January 1838 to 8 June 1909 (German Wikipedia, "Hermann Walter
  (Fotograf)": "† 8. Juni 1909 in Leipzig").
All died before 1926, so every file is out of copyright under life+100 (Mexico) as well as life+70 (EU, Israel), and
all were published before 1931 (US).

## 1.jpg: Praxis pietatis melica, Frankfurt 1662, p. 287, No. 199

- Item: Johann Crüger, PRAXIS PIETATIS MELICA. Das ist: Vbung der Gottseligkeit, Jn Christlichen und trostreichen
  Gesängen (Franckfurt am Mayn: Balthasar Christoph Wust, 1662), 12°. Holding institution "München, Bayerische
  Staatsbibliothek", call number "Liturg. 1374 b", VD17 12:120252Z, RISM DKL 1662,07, WorldCat 166075574,
  URN urn:nbn:de:bvb:12-bsb00096636-7. Manifest https://api.digitale-sammlungen.de/iiif/presentation/v3/bsb00096636/manifest
- Manifest "rights": "https://creativecommons.org/publicdomain/mark/1.0/"; requiredStatement "Holding institution:
  München, Bayerische Staatsbibliothek; Digitized by: Bayerische Staatsbibliothek".
- Page: canvas 339, label "287 (0339)"; file
  https://api.digitale-sammlungen.de/iiif/image/v2/bsb00096636_00339/full/full/0/default.jpg (1017 x 2040).
  Found with the BSB IIIF full-text search on the twin copy bsb10592557 (same edition and shelfmark, marked NoC-NC,
  not used): only canvas 341 there holds both "haupt" and "wunden".
- Crop: x 62 to 840, y 30 to 2040, to the page alone: the facing page's edge (with the end of the previous hymn,
  signed "P. Ge[rhardt]"), the shelf label at top left and the glass page weight on the fore-edge are cut away.
  Long side 2010 px, resized to 1600.
- What it shows: running head "Jesu Christi.", "An das Angesicht des Herrn Jesu.", "199. Mel. Hertzlich thut mich
  verlangen.", verses 1 to 6 of Gerhardt's hymn (6 breaks off at "todes-stoß/"). Type only.
- Caption facts: Gerhardt's hymn appeared in the Praxis in 1656 (NOTES.md, from Wikipedia "O Sacred Head, Now
  Wounded": "Gerhardt's German first in Crüger's Praxis pietatis melica, 1656"; Schaff on 3.jpg: "By Paul Gerhardt,
  1656"). The melody: German Wikipedia "O Haupt voll Blut und Wunden": Hassler's melody "Bereits 1613 ... dem 1599
  entstandenen Text von Christoph Knoll (1563–1621) 'Herzlich tut mich verlangen nach einem sel'gen End' zugeordnet
  worden. Zu Gerhardts Zeit war es mit diesem Text in den lutherischen Gemeinden bekannt." The page's "Mel." line is
  visible. "To the face of the Lord Jesus" translates the page's own heading.
- For the lead: the 1656 Frankfurt edition itself was not found in a scan I could reach; 1662 (Frankfurt, Wust) is
  the earliest copy found with the hymn. A 1660 printing is on Commons (File:O Haupt voll Blut und Wunden
  (1660).jpg, credited to ULB Halle, whose old viewer link now redirects to a general page), so not used.

## 2.jpg: Bach-Gesellschaft, Jahrgang 4 (1854), p. 214, the chorale

- Item: Internet Archive bach-gesellschaft-ausgabe ("Bach-Gesellschaft Ausgabe"), file "BGA Band 04" (Johann
  Sebastian Bach's Werke, Jahrgang 4, Passionsmusik nach dem Evangelisten Matthäus, ed. Julius Rietz, Leipzig:
  Breitkopf & Härtel, 1854), leaf 251 = printed p. 214. Image
  https://iiif.archive.org/image/iiif/2/bach-gesellschaft-ausgabe%2FBGA%20Band%2004_jp2.zip%2FBGA%20Band%2004_jp2%2FBGA%20Band%2004_0251.jp2/full/full/0/default.jpg
  (2488 x 3351, bitonal). This is the arranger's own source scan (NOTES.md). Whole page, resized to 1600 high.
- Plainly: this is a community upload, not a library scan. The IA record (raw/bga_community_meta.json) has
  "collection": "opensource", "community"; "uploader" a private person; "scanner": "Internet Archive HTML5 Uploader";
  "licenseurl": "https://creativecommons.org/publicdomain/mark/1.0/". It names no holding library, call number or
  scanning institution.
- Why it is still public domain: the page is the Bach-Gesellschaft edition printed in Leipzig in 1854; the music is
  Bach's (died 1750) and the editor Julius Rietz died in 1877; nothing on the page is by anyone later. It is out of
  copyright everywhere (US: published before 1931; EU, Israel life+70 and Mexico life+100 all long past). A faithful
  scan of a flat public domain page adds no new copyright (US Bridgeman v. Corel; EU Art. 14 DSM Directive 2019), so
  who scanned it does not change its status, and the uploader marked it with the Public Domain Mark.
- Better sources looked for and not found: IMSLP's BGA file for BWV 244 ("Bach_StMatt2.pdf", Publisher Information
  BachComplete 4, 1854) leaves "Scanner" blank, so it names no library either. Internet Archive searches for
  "Passionsmusik", "Matthäus" and "Bach's Werke" found no university copy of BG vol. 4 (only Peters vocal scores and
  later reprints). HathiTrust's search answered 403 to automated requests. The four BSB copies are all labelled
  "No Copyright - Non-Commercial Use Only" (rightsstatements.org NoC-NC), which the site's paid plans rule out; the
  clean one (bsb11131447, 2 Mus.pr. 326 b-4) is in raw/rejected/.
- Same plate as the BSB copies (compared side by side): same notes, words, layout and footer "B. W. IV."
- What it shows: "CHORAL. CORO I. II.", five staves (Soprano with Flauto traverso I. II., Oboe I. II., Violino I;
  Alto with Violino II; Tenore with Viola; Basso; Organo e Continuo), words of verses 1 and 2, the end of the
  chorale, then "RECITATIVO. CORO I." with the Evangelist's "Und da sie ihn verspottet hatten, zogen sie ihm den
  Mantel aus, und zogen ihm seine Kleider an, und führeten ihn hin, dass sie ihn". No figures.
- Caption facts: Bach's own four parts, F major (one flat), first half once with a repeat, verses 1 and 2, after the
  soldiers' mockery (No. 53b) and before No. 55: NOTES.md ("What our file sings", "Source of the notes"); the next
  number's words are on the page. "No. 54 in today's numbering": NOTES.md (No. 63 in the old BG numbering).

## 3.jpg: Christ in Song (New York, 1869), p. 178

- Item: Christ in Song. Hymns of Immanuel: Selected from All Ages, with Notes, by Philip Schaff (New York: Anson D. F.
  Randolph & Company, 1869; title page and copyright line read in the IA text). IA christinsong00scha; contributor
  and sponsor "The Library of Congress"; call_number "8601480"; OCLC 1041797927; "possible-copyright-status": "The
  Library of Congress is unaware of any copyright restrictions for this item." No licenseurl field.
- Page: printed p. 178 = IA leafNum 206 = n205 (raw/christinsong1869_pages.json; n206 downloaded first was p. 179,
  so the n-index is leafNum minus 1). File https://archive.org/download/christinsong00scha/page/n205.jpg
  (2933 x 4064). Crop: top 20 px (a dark scan edge) only; otherwise the whole page, resized.
- What it shows: the end of Winkworth's "O world! behold upon the tree" (three lines), the title, the German first
  line, Schaff's headnote, verse 1 and two lines of verse 2. Type and a printed border only; no figures.
- Caption facts: Schaff's headnote on the page: "Faithfully reproduced by Dr. James W. Alexander, a Presbyterian
  clergyman of New York (d. 1859), for Schaff's Kirchenfreund, 1849". The words we sing: NOTES.md (stanzas 1, 2, 4,
  8 and 10 exactly as Schaff prints them, pp. 178 to 181).

## 4.jpg (card): Hermann Walter, St Thomas's Church and the old superintendent's house, 1902

- Record: Deutsche Fotothek document 90087908, image df_dat_0014660_001 (http://www.deutschefotothek.de/documents/obj/90087908;
  the Fotothek's own pages sit behind a bot check, so the record was read through Europeana,
  https://www.europeana.eu/item/437/item_H4EJGHFBKDXXQT66RJ7GJXBHD5HVTUFD, saved as
  raw/fotothek_df_dat_0014660_europeana.json). Title "Leipzig, Alte Superintendentur am Thomaskirchhof, 1902
  abgebrochen"; creator "Walter, Hermann (Herstellung) (Fotograf)"; "1902 (Aufnahme)"; "Papier (Material)";
  provenance "Stadtgeschichtliches Museum Leipzig"; rights (edmRights)
  "http://creativecommons.org/publicdomain/mark/1.0/". The mount is signed in ink "Herm. Walter, Leipzig 1902" and
  captioned "Die alte Superintendentur am Thomaskirchhof, abgebr. 1902".
- Public domain: Walter died 8 June 1909, so the photograph is out of copyright under life+70 and life+100; the
  holder's record marks it Public Domain Mark 1.0.
- File: https://fotothek.slub-dresden.de/fotos/df_dat_0014660_001.jpg (1600 x 1243, the largest the public image
  server gives). Crop: x 66 to 1538, y 40 to 1164, the photograph alone, inside the mount, so the handwriting is left
  out. Landscape, 1472 x 1124 (not upscaled to 1600).
- What it shows: the old superintendent's house (centre) on a cleared, muddy plot, with the south side of St
  Thomas's Church (tall roof, buttresses, the domed tower) on the right; rubble and half-demolished buildings on the
  left; a cart. People: a few children and two or three adults stand small on the plot and by the church; none is
  the subject.
- Caption facts: date, place and demolition from the record title and the mount. Bach Thomaskantor from 1723
  (Wikipedia, "St. Thomas Church, Leipzig"); St Matthew Passion "performed 11 April 1727, St. Thomas Church,
  Leipzig" (Wikipedia, "St Matthew Passion", infobox), "probably first performed Good Friday, 11 April 1727"
  (NOTES.md).
  The caption does not claim the buildings looked this way in Bach's day.

## Rejected

- Hassler, Lustgarten neuer teutscher Gesäng (Nuremberg: Paul Kauffmann, 1601), "Mein G'müt ist mir verwirret"
  (No. 24): the only scan of the 1601 partbooks found is from the Herzogin Anna Amalia Bibliothek, Weimar (D-WRz,
  RISM H 2340; via IMSLP's notes); the library's viewer sits behind a bot check and its IIIF API did not know the
  record id, so no page was taken from it, and IMSLP is not a library. The 1610 reissue at Polona (National Library
  of Poland, item 26687738, Public Domain Mark) is the Altus partbook only, which does not carry the tune; its viewer
  API was not reachable either. The 1887 score edition (BSB bsb11462128) is a modern transcription by Friedrich Zelle
  (died 1927) and Robert Eitner, not the 1601 print, and Zelle fails life+100.
- Thomaskirche cards: no photochrom of the church was found (Commons holds ten LoC Leipzig photochroms, none of
  St Thomas's; loc.gov blocked automated searches). Other candidates: "Leipzig Thomaskirchhof 1850.jpg" (lithograph,
  Adolph Werl, Stadtgeschichtliches Museum Leipzig Mü.XXI/116, landscape) has dozens of figures in the square;
  Hermann Walter's "Thomasschule Leipzig vor 1885.jpg" has no named original holder (scanned from a 1988 book) and is
  almost square; the 1723 Krügner and 1850 steel-engraving views are portrait-shaped; "Thomaskirche und Thomasschule
  zu Leipzig.jpg" (1735) comes from a web page, not a library; the museum's own online scans are CC BY-NC-SA; the
  Leipzig market-place photochrom (LCCN 2002720591) has people and a monument of statues and no Bach tie found.
- BSB copy bsb10592557 of the 1662 Praxis (NoC-NC label): the PDM-labelled twin bsb00096636 was used instead.
- BSB copies of BG vol. 4 (all NoC-NC): the site has paid plans, so not used (raw/rejected/).
- Rijksmuseum RP-P-2018-979, "Die Statt Leÿpzig" (anonymous, publisher Frederik de Wit, Public Domain Mark): a
  bird's-eye town view reads as a map, which the card rule forbids (raw/rejected/).
- Deutsche Fotothek df_hauptkatalog_0105507, "Thomaskirche", 1880, Public Domain Mark: the best view (the church
  with Bach's old Thomasschule, landscape), but "Unbekannter Fotograf" and only known in print from 2017 ("Geschichte
  der Stadt Leipzig, Band 3 ... 2017, Abb. 410"), so not shown to be anonymous and published before 1900.
- Deutsche Fotothek df_dat_0014668_001, Hermann Walter, "Leipzig. Thomaskirche" cabinet card (Public Domain Mark):
  portrait-shaped, and a man stands in the middle of the street.
