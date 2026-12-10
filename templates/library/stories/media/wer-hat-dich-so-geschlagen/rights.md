# Wer hat dich so geschlagen: image rights evidence

Checked 2026-12-10. Originals in raw/, downloaded with plain curl, one request at a time, from the BSB IIIF image
server (api.digitale-sammlungen.de), iiif.archive.org and the Library of Congress (tile.loc.gov for the image,
lccn.loc.gov for the catalog record). Finals made with sips only (BMP round trip strips metadata), long side 1600 px,
JPEG quality 82; crops noted per file. Every printed word on each final was read; nothing demeans anyone. No person
is the subject of any final; 3.jpg is a town view with no figures large enough to make out. No file is used on
another song page (checked stories/*/media/media.json and content-marketing stories/media/*/media.json: no BG vol.
12, no Innsbruck view; the 1653 Praxis page used on now-thank-we-all-our-god is image 240, not 134). No BSB
"non-commercial" copy is used.

SHA-1 of the raw files (shasum raw/*.jpg raw/*.tif):
- ppm1653_bsb00065813_0134_p248-249.jpg d4e42d2fd82e024538117f22ae34868e56157d74
- bga_community_band12_0055.jpg 90dd818c84b18be15ac37b6759cc6cf1bd0b1d92
- loc_cph_3c08808u.tif 83ffb6daf4aa2343fda488c257a482ab784d3ba3

Metadata saved in raw/: ppm1653_bsb00065813_manifest_v3.json (BSB IIIF manifest), bga_community_meta.json (Internet
Archive item record), loc_94514270_marcxml.xml (Library of Congress MARC record).

## Makers' death years (life+100 check)
- Paul Gerhardt, words: 12 March 1607 to 27 May 1676 (Wikipedia, "Paul Gerhardt").
- Johann Crüger, compiler of the Praxis: 1598 to 1662 (BSB manifest heading "Crüger, Johann, 1598-1662").
- Michael Weiße, whose hymn ends on p. 248 ("M. Weiß."): died 1534 (signed on the page; his death year is from
  general reference, and the 1653 printing date alone puts the page out of copyright).
- Heinrich Isaac, tune: about 1450 to 26 March 1517 (NOTES.md, Wikipedia "Heinrich Isaac").
- Johann Sebastian Bach, harmony: died 28 July 1750 (NOTES.md).
- Wilhelm Rust, editor of BG vol. 12.1: 15 August 1822 to 2 May 1892 (NOTES.md, Wikipedia "Wilhelm Rust").
- 3.jpg: photographer unknown; the Library of Congress dates the print "[between 1860 and 1890]".
All named makers died before 1926, so the pages are out of copyright under life+100 (Mexico) as well as life+70 (EU,
Israel), and were published before 1931 (US). For the anonymous photograph, see 3.jpg below.

## 1.jpg: Praxis pietatis melica, Berlin 1653, pp. 248 and 249, No. 135

- Item: Johann Crüger, PRAXIS PIETATIS MELICA (Berlin: Christoph Runge, 1653), 18°. Holding institution "München,
  Bayerische Staatsbibliothek", call number "Res/Liturg. 1374 a#Mikroform" (scanned from a microform), VD17
  12:121769R, RISM DKL 1653,04, WorldCat 166075572, URN urn:nbn:de:bvb:12-bsb00065813-1. Manifest
  https://api.digitale-sammlungen.de/iiif/presentation/v3/bsb00065813/manifest ; "rights":
  "https://creativecommons.org/publicdomain/mark/1.0/"; requiredStatement "Holding institution: München, Bayerische
  Staatsbibliothek; Digitized by: Bayerische Staatsbibliothek".
- Page: canvas 134 (label "(0134)"), pp. 248 and 249; file
  https://api.digitale-sammlungen.de/iiif/image/v2/bsb00065813_00134/full/full/0/default.jpg (1595 x 1750). Found
  with the BSB IIIF full-text search (q=sandes: canvas 134, "Die sich wie körnlein finden Des sandes an dem meer").
- Crop: x 125 to 1525, y 35 to 1725, to the two pages; the dark book edges are cut away. Both pages are kept: the
  hymn's number, tune and first verses are on p. 248, the verses Bach sets on p. 249.
- What it shows: running heads "248 Von Jesu Christi" and "Leyden und sterben. 249"; the end of a hymn (verses 7 and
  8, signed "M. Weiß."); "135."; a melody over figured bass in two systems, label "O welt/sieh.", signed "J. C.";
  "O Welt/sie hier dein leben Am stam des creutzes schweben/ Dein Heyl sinckt in den tod!" and verse 2; on p. 249
  the end of verse 2 and verses 3 to 7 and the start of 8, verse 3 "Wer hat dich so geschlagen/ Mein Heyl/und dich
  mit plagen So übel zugerichtt? Du bist ja nicht ein sünder/ Wie wir und unsre kinder/ Von missethaten weißst du
  nicht." and verse 4 "Jch/ ich und meine sünden/ Die sich wie körnlein finden Des sandes an dem meer/ Die haben dir
  erreget Das elend/ das dich schläget/ Vnd das betrübte marterheer."; catchwords "L 5" and "frey". Type and music.
- Caption facts: first in the Praxis in 1647 (Wikipedia "O Welt, sieh hier dein Leben", read 2026-12-10: "first
  published in 1647 in Johann Crüger's Praxis pietatis melica"; hymnary.org gives the 1648 edition, so there is a
  one-year disagreement); Bach sets verses 3 and 4 as No. 11 (NOTES.md; the same Wikipedia page: "Bach inserted two
  stanzas, 3 and 4 in the same harmonization, as movement 11"). The English glosses are ours.
- For the lead: the melody here is signed "J. C." (Johann Crüger's usual mark in this book). Its outline (a rising
  fourth, then a rising line) looks like the Innsbruck tune, but it was not checked note by note, so the caption
  does not name it.

## 2.jpg: Bach-Gesellschaft, Jahrgang 12.1 (1863), p. 31, the chorale

- Item: Internet Archive bach-gesellschaft-ausgabe, file "BGA Band 12" (Johann Sebastian Bach's Werke, Jahrgang 12.1,
  Passionsmusik nach dem Evangelisten Johannes, ed. Wilhelm Rust, Leipzig: Breitkopf & Härtel, 1863; then 12.2), leaf
  55 = printed p. 31. Image
  https://iiif.archive.org/image/iiif/2/bach-gesellschaft-ausgabe%2FBGA%20Band%2012_jp2.zip%2FBGA%20Band%2012_jp2%2FBGA%20Band%2012_0055.jp2/full/full/0/default.jpg
  (2488 x 3351, bitonal). The arranger's own source scan (NOTES.md). Whole page, resized to 1600 high.
- Plainly: a community upload, not a library scan ("collection": "opensource", "community"; uploader a private
  person; "licenseurl": "https://creativecommons.org/publicdomain/mark/1.0/"; no holding library named). Public domain
  all the same: an 1863 page of Bach (died 1750) edited by Rust (died 1892); a faithful scan of a flat public domain
  page adds no new copyright (US Bridgeman v. Corel; EU Art. 14 DSM Directive 2019). No BSB copy was used.
- What it shows: "31", "CHORAL.", five staves (Soprano with Flauto traverso I. II., Oboe I. II., Violino I; Alto with
  Violino II; Tenore with Viola; Basso; Organo e Continuo), three sharps, "V. 1. Wer hat dich so geschlagen ..." under
  soprano and alto, "V. 2. Ich, ich und meine Sünden ..." under tenor and bass; then "RECITATIVO." "Evangelist." "Und
  Hannas sandte ihn gebunden zu dem Hohenpriester Caiphas. Simon Petrus stund, und wärmete sich, da sprachen sie zu";
  footer "B.W. XII. (1)".
- Caption facts: No. 11, the verse layout, our notes from this page in Bach's key, the repeat for verse 2: NOTES.md.
  Placement after the officer strikes Jesus: Wikipedia "O Welt, sieh hier dein Leben" ("placed after Jesus is
  questioned about the one who struck him"; John 18:22).

## 3.jpg (card): Innsbruck, albumen photograph, 1860 to 1890

- Record: Library of Congress, LCCN 94514270 (MARC record saved as raw/loc_94514270_marcxml.xml, from
  https://lccn.loc.gov/94514270/marcxml). 245 "Innsbruck [graphic]."; 260 "[between 1860 and 1890]"; 300 "1
  photographic print : albumen."; 500 "In album: Athens, Egypt, Rhine, Switzerland, Tyrol, Salzburg, p. 46, upper
  left."; 050 "LOT 7738"; 037 "LC-USZ62-108808 (b&w film copy neg.)"; 540 "No known restrictions on publication in the
  U.S. Use elsewhere may be restricted by other countries' laws."; 856 http://hdl.loc.gov/loc.pnp/cph.3c08808. No
  photographer named. (www.loc.gov answered 403 to automated requests, so the catalog record came from lccn.loc.gov.)
- File: https://tile.loc.gov/storage-services/master/pnp/cph/3c00000/3c08000/3c08800/3c08808u.tif (4096 x 3282, the
  library's master scan of its copy negative). Found through Commons (File:Innsbruck LCCN94514270.jpg), which credits
  the Library of Congress; the file itself was taken from the library.
- Crop: x 180 to 3860, y 120 to 2960, inside the print: the film-copy border, the negative number "108808" and the
  handwritten "Innsbruck" under the print are cut away.
- Why it is public domain: an anonymous photograph made between 1860 and 1890, at least 135 years ago; under the EU
  rule for anonymous works (70 years from publication or making) and Mexico's 100 years, it is out of copyright
  either way, and in the US it predates 1931. The print sat in a traveler's album, the usual way such commercial
  views were sold; the library holds no evidence of a photographer or a later claim.
- What it shows: Innsbruck from a hillside above the town, the Inn curving through the town,
  church towers, the valley floor and mountains; in front, among trees, a large pale building with an onion-domed
  tower (Commons notes on the file name it Schloss Büchsenhausen and the church of St Nikolaus; not used in the
  caption).
- Caption facts: "Innsbruck, ich muss dich lassen" first published as a choral setting by Isaac, who probably wrote
  the melody (NOTES.md; Wikipedia "Innsbruck, ich muss dich lassen": "The lyrics express sorrow at having to leave a
  post at court"); Bach's chorale is sung to this tune (NOTES.md, "People and dates": tune "Innsbruck, ich muss dich
  lassen" ("O Welt, ich muss dich lassen")).

## Not used
- Georg Forster, Ein außzug guter alter un newer Teutscher liedlein (Nuremberg: Petreius, 1539), with Isaac's
  "Innsbruck": the only scan found is the BSB's (bsb00031637, 4 Mus.pr. 167), labeled CC BY-NC-SA 4.0
  (non-commercial), so not used.
- Leipzig, St Nicholas' Church cards (where the St John Passion was first heard): the Deutsche Fotothek scans of
  pre-1900 prints and photographs are CC BY-SA or "In Copyright - Educational Use"; the Stadtgeschichtliches Museum's
  Coding da Vinci set has the church only in the background of an Augustusplatz view; no photochrom of it was found.

1.jpg re-saved with sips at quality 50 (from raw/1-q82.jpg) to meet the story check's 600 KB cap (2026-12-11).
