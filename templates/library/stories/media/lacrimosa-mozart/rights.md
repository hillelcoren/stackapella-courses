# Lacrimosa (Mozart): image rights evidence

Checked 2026-12-10. Originals in raw/ (downloaded with plain curl, one request at a time, spaced out, generic user
agent: the autograph from the Austrian National Library's own IIIF server, the two prints from archive.org, the card
from upload.wikimedia.org). Finals made with sips only (BMP round trip strips metadata), long side 1600 px, quality 82.
No crops: each final is the whole scanned page or print, resized.

SHA-1 of the raw images (shasum raw/*.jpg):

- onb-10040BE4-c52.jpg a636df6fb25489e5b6590bf289d4d17a08091bbf (used, 1.jpg)
- onb-10040BE4-c53.jpg 2cf7ae5ea31040a83e6ed4e43a335a870d127289 (used, 2.jpg)
- first1800_n98.jpg 0e96a38b4e50ea8eb518b7dd23bc90cdb450b65b (used, 3.jpg)
- ama1877_n43.jpg 6ecc27ef4d872cc52b179ad28dc5af60b0f0136e (used, 4.jpg)
- stefanskirche_photochrom_17995.jpg e9fba632cacba0b5ea0a09542fa9b155fb6ab767 (used, 5.jpg; the same SHA-1 Commons
  reports for the file)

Metadata saved in raw/: onb_manifest_10040BE4.json and onb_manifest_10040BC2.json (the library's IIIF manifests for
volumes 2 and 1), rism_600100963.json (RISM's record of Mus.Hs.17561/b, which links the digital copies),
onb-nutzung.html and onb-nutzung-extract.txt (the library's terms of use), first1800_meta.json, first1800_pages.json
and first1800_djvu.txt (the 1800 score), ama1877_ia_meta.json, ama1877_imslp-files.json and ama1877_imslp-item.json
(the 1877 score), stefan_commons_wikitext.json (the card's Commons file page), and the Wikipedia texts used for dates
and caption facts (wiki_*.json).

A faithful photograph or scan of a flat public-domain page adds no new copyright: US (Bridgeman v. Corel), EU (Art. 14
DSM Directive 2019; Austrian UrhG § 68a). The four pages are music, words and library numbers only: no figures, no
portraits, no logos or watermarks. Every word on each was read: the Latin Lacrimosa, German underlay, instrument names,
headings, Eybler's note; nothing demeaning.

## Makers' death years (each from a source opened)

- Wolfgang Amadeus Mozart, 27 January 1756 to 5 December 1791 (raw/wiki_wolfgang_amadeus_mozart.json; the ÖNB
  manifest's person field "Mozart, Wolfgang Amadeus, 1756-1791"; the 1800 record's creator heading).
- Franz Xaver Süssmayr, 1766 to 17 September 1803 (raw/wiki_franz_xaver_s_ssmayr.json).
- Joseph Eybler, 8 February 1765 to 24 July 1846 (raw/wiki_joseph_eybler.json).
- Johannes Brahms, 7 May 1833 to 3 April 1897 (raw/wiki_johannes_brahms.json).
- The German words in the 1800 score: unsigned. The card photograph: anonymous (Photoglob Co., Zürich, publisher).

## 1.jpg and 2.jpg: Mozart's autograph, working score, fol. 87r and 87v (Vienna, ÖNB, Mus.Hs.17561/b)

- Item: "Requiem [KV 626]", Mozart, 1791, Musikhandschrift, "Partitur, Autograph und diverse andere Handschriften, u.
  a. von Franz Xaver Süßmayr; 2 Bde.: 1) "Ablieferungspartitur" ..., 2) "Arbeitspartitur"; 100 Bl." Signatur
  "Mus.Hs.17561/b / A/Mozart,W.A./3 MUS SOND", barcode +Z146057807, catalogue https://data.onb.ac.at/rec/AC14016779.
  The record adds: "Bd. 2 ("Arbeitspartitur"): Bl. 65-86 Kauf Maximilian Stadler, 1831; Bl. 87-100 Geschenk Josef
  Eybler, 1833".
- Found through RISM's record of the volume, https://rism.online/sources/600100963 (raw/rism_600100963.json): its
  contents list "VI. Lacrymosa (Bl. 87); Bl. 88 leer", and its two "Digitales Objekt" links,
  http://data.onb.ac.at/dtl/3794106 and /3794882, resolve to viewer.onb.ac.at/10040BC2 (vol. 1) and /10040BE4 (vol. 2).
  The ÖNB catalogue search itself sits behind a bot check and was not used.
- Files: IIIF manifest https://api.onb.ac.at/iiif/presentation/v3/manifest/10040BE4 (84 canvases). Canvas 52:
  https://api.onb.ac.at/iiif/image/v3/10040BE4/uk4nGb4kSnAThANa/full/max/0/default.jpg (1946 x 1505), saved as
  raw/onb-10040BE4-c52.jpg; it carries the folio number "87" in red pencil, top right. Canvas 53:
  https://api.onb.ac.at/iiif/image/v3/10040BE4/uk4nGb4kSnH1DzWr/full/max/0/default.jpg (1986 x 1508), saved as
  raw/onb-10040BE4-c53.jpg, the verso. The manifest's requiredStatement: "Attribution: Austrian National Library";
  provider "Department of Music" (Musiksammlung); homepage https://data.onb.ac.at/rep/10040BE4.
- Rights statement, the library's terms of use, https://www.onb.ac.at/nutzung (raw/onb-nutzung-extract.txt): "An
  diesen Inhalten macht die Österreichische Nationalbibliothek kein eigenes urheberrechtliches Verwertungsrecht
  geltend. Sie erklärt sich insofern auch mit einer Nachnutzung dieser Inhalte in der abrufbaren Webauflösung
  ausdrücklich einverstanden." (It claims no copyright of its own in these contents and expressly agrees to their reuse
  at the resolution offered.) The only exception named is scans made by Google, which are non-commercial for a time;
  this is a manuscript scanned for the Department of Music (the manifest's provider), not a Google book scan. Our
  final is 1600 px, below the resolution offered. The library asks for a credit with title and date and "[Portal]/
  Österreichische Nationalbibliothek" with the citation link: media.json's credit gives "ONB Digital/Österreichische
  Nationalbibliothek" and https://data.onb.ac.at/rep/10040BE4. The same terms were accepted for Ave verum corpus
  (IMAGE-CHECK-11).
- Public domain by age:
  - Written by Mozart in Vienna in 1791; he died 5 December 1791. Unpublished manuscript: US, created before 1931 by
    an author dead more than 70 years; EU (Austria) and Israel, life plus 70 ended in 1861.
  - Later hands on fol. 87r: a three-line note at top right, signed by Joseph Eybler (died 1846), which begins
    "Letztes Mozarts Manuscript" (my reading of the rest: "[nach] meinem Tod der k.k. Hofbibliothek vermacht / vom
    Joseph Eybler mp", a bequest note, not a work); the folio numbers "87" (red) and "33" (pencil). On fol. 87v, the
    two soprano bars ringed in pencil. Everyone who wrote on these leaves died by 1846.
- What is on the pages (read at full size): 87r, the heading "Lacrymosa", stave labels Canto, Alto, Tenore, Basso,
  Organo e Basso, 12/8 with one flat, the strings' first two bars, and the voices from bar 3 with "La-crymosa",
  "Di-es illa", "qua resur-get" under soprano and bass. 87v, bars 6 to 8, "ex favil-la judi-candus homo reus" under
  soprano and bass, "cresc." and "for" marks, then two soprano bars "huic ergo par-ce Deus" ringed in pencil; the
  rest blank. No figures, nothing demeaning.
- Caption facts: "breaks off after the first eight bars" and "the Sequence (the latter including the first eight
  bars of the Lacrimosa)" (raw/wiki_requiem_mozart.json); bar count read on the leaves (5 bars on 87r, 3 on 87v);
  Eybler's gift of Bl. 87 to 100 in 1833 (the ÖNB record); "court library": the note names the "k.k. Hofbibliothek".
- For the lead: who wrote the two ringed soprano bars on 87v is not stated in a source I opened. The volume's note on
  Bl. 65r (ÖNB record: "Alles, was nicht mit einer bleyfeder eingezäunt ist, ist Mozarts handschrift ... bis nach
  pagina 32") says that pencil-fenced notes are not Mozart's, but it covers the Stadler leaves; Wikipedia says Eybler
  "worked on the movements from the Kyrie up until the Lacrymosa". The caption therefore says only that the bars are
  ringed in pencil. If the story names Eybler as their writer, it needs its own source.

## 3.jpg: Breitkopf & Härtel's full score (Leipzig, 1800), p. 89, "N. VII. Lacrymosa etc."

- Item: "Missa pro defunctis : Requiem. W. A. Mozarts Seelenmesse mit untergelegtem deutschem Texte", Leipzig :
  Breitkopf & Hartel, 1800; description "German and Latin words", "Cover title: Oeuvres de Mozart. Messe de Requiem.
  No. I des partitions en 2 cahiers", "RISM A/I"; references "RISM A/I, M 4050/51". IA identifier
  missaprodefuncti00moza; contributor and sponsor "Boston Public Library"; call_number "M2010.M93 K.626 1800"; OCLC
  81179655 (raw/first1800_meta.json). The arranger's notes cite this copy as the earliest known printing.
- Page: printed p. 89 = IA leafNum 99 = download index n98 (raw/first1800_pages.json; the printed "89" is visible).
  File https://archive.org/download/missaprodefuncti00moza/page/n98.jpg (2181 x 1709), saved as
  raw/first1800_n98.jpg.
- Public domain by age: printed Leipzig 1800. Music by Mozart (died 1791) and Süssmayr (died 1803); the German
  underlay is unsigned (the title, dedication and German text pages, read in the OCR, name no translator; the separate
  parody text printed in the front, "Der Tag des Gerichts ... von Herrn Kapellmeister Hiller in Leipzig", is not on
  our page). US:
  published before 1931. EU and Israel: life plus 70 for the named makers ended by 1873; an anonymous 1800
  publication ran out 70 years after publication.
- What it shows: "N. VII. LACRYMOSA etc.", "89", stave names Violino primo, Violino secondo, Viola, Corni di Bassetto,
  Fagotti, 3 Tromboni 2 Clarini, Timpani, Canto, Alto, Tenore, Basso, Organo e Bassi; "Larghetto." three times;
  "La-crymo-sa" with the German "Fei-er-li-che" under it; "Moz. Req." and the signature number "22" at the foot. No
  stamps or figures.
- Caption facts: date, publisher and place from the record; "earliest known printing" from the arranger's notes (IMSLP's
  work record: "1800 (score) ... Leipzig: Breitkopf und Härtel"); "Larghetto" and German words read on the page. The
  1877 source prints no tempo word here (arranger's notes).

## 4.jpg: Mozart's Werke, Serie 24, No. 1, Requiem (Leipzig, 1877), p. 51, "Lacrimosa."

- Item: "Wolfgang Amadeus Mozart's Werke. Kritisch durchgesehene Gesammtausgabe. Serie 24. Supplement. [No. 1]
  Requiem. Köchel's Verz. No. 626. Partitur. Leipzig, Verlag von Breitkopf & Härtel" (title page, page image 2, seen),
  plate W.A.M. 626. IMSLP's file record (raw/ama1877_imslp-files.json): index 89746, "Publisher Information":
  "Wolfgang Amadeus Mozarts Werke, Serie XXIV: Supplemente. Leipzig: Breitkopf & Härtel, 1877. Plate W.A.M. 626.",
  "Editor": Johannes Brahms (1833-1897), "Copyright": "Public Domain", scanner "Łódź University Library". This is the
  scan the arranger read, our song file's source.
- Downloaded from the Internet Archive's copy of the IMSLP file (identifier
  imslp-in-d-minor-k626-mozart-wolfgang-amadeus; raw/ama1877_ia_meta.json; the IA item has no rights field). The
  holder's own digital library (bcul.lib.uni.lodz.pl, named in IMSLP's record) did not answer (connection timed out),
  so the holder's copy could not be fetched. The same IA-of-IMSLP route with the holder named was used for Spanish
  Ladies and The Water Is Wide.
- Page: printed p. 51 = page image 43 (the arranger's notes; the printed "51" is visible). File
  https://archive.org/download/imslp-in-d-minor-k626-mozart-wolfgang-amadeus/page/n43.jpg (5905 x 7725), saved as
  raw/ama1877_n43.jpg.
- Public domain by age: printed Leipzig 1877; music by Mozart (died 1791) and Süssmayr (died 1803); editor Brahms died
  1897. US: published before 1931. EU and Israel: life plus 70 for Brahms ended at the end of 1967.
- What it shows: "Lacrimosa.", "51", "W. A. M. 626.", fourteen named staves (Corni di Bassetto, Fagotti, Trombe in D.,
  Timpani in D. A., Tromboni Alto e Tenore, Trombone Basso, Violino I., Violino II., Viola, Soprano, Alto, Tenore,
  Basso, Violoncello Basso ed Organo), most marked (M.) or (S.), and "La - crimo - sa di - es il - la," under soprano
  and tenor. No stamps or figures.
- For the lead: the (M.) and (S.) beside the staves (and "(S)" over the violins and viola at bar 3) look like the
  edition's marks for Mozart's and Süssmayr's work, and they match the autograph (Mozart wrote only the strings' first
  two bars and the voices). I found no printed key to them in the pages I read, so the caption does not explain them.
  Brahms as editor rests on IMSLP's record; his name is not on the pages read.

## 5.jpg (card): St Stephen's Cathedral, Vienna, interior, photochrom, about 1890

- Item: Commons file "Wien. Stefanskirche. Jnneres LCCN2017659103.jpg" (raw/stefan_commons_wikitext.json), from the
  Library of Congress: catalogue https://lccn.loc.gov/2017659103, image download
  https://cdn.loc.gov/service/pnp/ppmsca/52200/52273v.jpg, {{LOC-image|id=ppmsca.52273}}; "1 print : color photochrom
  ; sheet 17 x 23 cm"; date "1890"; author "Photoglob Co., publisher"; notes: "Title in Detroit Publishing Co.,
  Catalogue J foreign section, Detroit, Mich. : Detroit Publishing Company, 1905: "Austro-Hungary. Lower Austria.
  Vienna. Stephans Church. Interior."", "Print no. "17995. P.Z."", "Purchase; Detroit Publishing Company; 1906";
  permission "No known restrictions on publication."; licence {{PD-old-70-1923}}. LoC's own item pages answered 403
  to plain curl, so the LoC data is read from the Commons transcription; LoC's server did serve its 1024 px access
  copy (52273v.jpg, matching the picture), but the full-size file came from Commons:
  https://upload.wikimedia.org/wikipedia/commons/6/6f/Wien._Stefanskirche._Jnneres_LCCN2017659103.jpg (7289 x 5395),
  saved as raw/stefanskirche_photochrom_17995.jpg.
- Public domain by age: anonymous photograph, published by Photoglob (Zürich); LoC dates it 1890, and it was in the
  Detroit Publishing catalogue by 1905. US: published before 1931. EU and Israel: anonymous work, 70 years from
  publication, long expired. Life plus 100 countries: no named maker; published well over 100 years ago.
- What it shows: the nave looking east to the high altar, the Gothic pulpit on the left, Baroque side altars with
  statues and paintings on the right, the printed title "17995. P.Z. - WIEN. STEFANSKIRCHE. INN." at the foot. A place,
  no person as the subject. Landscape. The statues and altar paintings are artworks in the church, not subjects.
- For the lead: at full size there is one faint, translucent blur behind the right-hand altar rail (about x 5000 to
  5400, y 4000 to 4200 of the original) that may be a person who moved during the exposure. At 1600 px it is about 60 px
  and barely visible. No crop removes it and keeps the picture landscape and whole. The coordinator's rule allows small
  incidental figures only when a crop can't remove them; this is that case, flagged. Also: LoC dates the print "1890"
  (as Commons transcribes it); the anonymous-before-1900 rule leans on that date; the 1905 catalogue is the firm
  latest date.
- Caption facts (revised 2026-12-11 after the check; the earlier marriage and Chapel of the Cross facts rested on
  Wikipedia only and were dropped): Nowak, preface to Bärenreiter TP 152, p. VIII, "He had recently (9 May 1791)
  taken over the post of unpaid deputy Kapellmeister at St. Stephen's"; Wolff, preface to BA 4538-90, p. VII, "his
  future role as Domkapellmeister at St. Stephen's Cathedral, a post which had been promised to him shortly before in
  May". The caption does not claim any part of the building is linked to a particular event.

## Rejected or not used

- "Wien. Stephansdom" photochrom (LCCN 2017659113, Commons): the cathedral's exterior, but portrait-shaped (5404 x
  7289). Not landscape.
- "From Riesinrad, Vienna" (LCCN 2002708392): a city view from the Prater wheel, which opened in 1897, so not Mozart's
  Vienna, and no spire in it could be named for certain. "The new city, Vienna" (LCCN 2002708393): its own printed
  title reads "Wiener-Neustadt", a different town. Kahlenberg and Leopoldsberg, Karlskirche: weaker ties to the song.
- St Marx cemetery: avoided, as the brief asks.
- Commons "REQUIEM Lacrymosa 1/2 version Mozart page.jpg": photographs uploaded as "own work", not the holder's scan.
- Europeana 92060/BibliographicResource_1000126012650 (Bildarchiv Austria photo of Mus.Hs.17561a, fol. 44v): marked
  rightsstatements.org InC; and it is the delivery score, not the Lacrimosa. Not used; the holder's own scan of the
  working score is.
- IMSLP's PDFs of the autograph (#914634, #293694, "scanned by A-Wn"): a copy of the holder's scan; the holder's own
  IIIF files were used instead.
- Portraits of Mozart, Süssmayr or Eybler: none used.

5.jpg re-saved with sips at quality 62 (from raw/5-q82.jpg) to meet the story check's 600 KB cap (2026-12-11).

## 6.jpg: the song's card and its watercolor, a place instead of a thing or a flat building front (2026-12-25)

- Schwarzenberg Place, Vienna, Austro-Hungary (photochrom print, print no. 6447). Library of Congress, Prints and Photographs Division, Photochrom Print Collection (via Wikimedia Commons). LC-DIG-ppmsc-09220; LCCN 2002708407; LOT 13417, no. 042. Date: about 1890 to 1900.
- Page: https://www.loc.gov/pictures/item/2002708407/. Downloaded from https://commons.wikimedia.org/wiki/File:Schwarzenberg_Place,_Vienna,_Austro-Hungary-LCCN2002708407.tif
- Licence: PD-old. The Library of Congress record (www.loc.gov/pictures/item/2002708407/marc/, read through the Wayback Machine, capture of 2016-06-17): photochrom, "No known restrictions on publication." No photographer is named: an anonymous print, published more than a century ago. The Commons file page (read 2026-12-25) names the Library of Congress as source and gives it as public domain.
- 6-wc-*: a watercolor painted from it, with its sky, light and colors changed.
