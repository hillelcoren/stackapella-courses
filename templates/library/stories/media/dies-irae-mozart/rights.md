# Dies irae (Mozart): image rights evidence

Checked 2026-12-10. Originals in raw/ (downloaded with plain curl, one request at a time, spaced out, generic user
agent: the autograph from the Austrian National Library's own IIIF server, the two prints from archive.org, the card
from upload.wikimedia.org, with the Library of Congress's own access copy and catalogue record from tile.loc.gov and
lccn.loc.gov). Finals made with sips only (BMP round trip strips metadata), long side 1600 px. No crops: each final is
the whole scanned page or print, resized. None of these files is used on the sister page (lacrimosa-mozart).

Quality: 1.jpg at 82. 2.jpg, 3.jpg and 4.jpg came out over the story check's 600 KB cap at 82 (609, 736 and 631 KB),
so, as for the Lacrimosa card, they were re-saved from the same BMP at 78, 66 and 74; the quality-82 files are kept as
raw/2-q82.jpg, raw/3-q82.jpg and raw/4-q82.jpg.

SHA-1 of the raw images (shasum raw/*.jpg):

- onb-10040BE4-c08.jpg 0df6f2209e5d14e63b534962ee6d9be3cd69c706 (used, 1.jpg)
- first1800_n38.jpg bf4b667ac8f50c837b632bb8e0a3205a1f4596a0 (used, 2.jpg)
- missal1736_n560.jpg b8912844d94425ab26c5a637fd41564222e7762e (used, 3.jpg)
- schonbrunn_photochrom_6382.jpg b0c9f1b3a85166e904fe0234ba3b2976f3eafe05 (used, 4.jpg; the same SHA-1 Commons
  reports for the file)
- loc_09213v.jpg bf0af3cb1f41d8edde9e093e29425cafab66488f (the Library of Congress's own 1024 px access copy of the
  card, kept to show the Commons file is the same print; not used)
- 2-q82.jpg d122c3e62d30d71a657e8e4bac75056ec138cad3, 3-q82.jpg 20145bd3393e853f0c9887597bf3a9ea3bce32c9,
  4-q82.jpg 98c35e9f3fe912d96d26904e4a9bac9aeb7d4860 (quality-82 finals, see above)

Metadata saved in raw/: onb_manifest_10040BE4.json (the library's IIIF manifest for the working score),
rism_600100963.json (RISM's record of Mus.Hs.17561/b, with the leaf contents), onb-nutzung.html and
onb-nutzung-extract.txt (the library's terms of use, fetched today), first1800_meta.json and first1800_pages.json (the
1800 score), missal1736_meta.json and missal1736_pages.json (the 1736 missal), loc_2002708400_mods.xml (the Library of
Congress record for the card) and schonbrunn_commons_wikitext.json (its Commons file page), jahn1_meta.json and
jahn1_djvu.txt (Jahn's Life of Mozart, vol. 1, for the card caption), and the Wikipedia texts used for dates (wiki_*.json).

A faithful photograph or scan of a flat public-domain page adds no new copyright: US (Bridgeman v. Corel), EU (Art. 14
DSM Directive 2019; Austrian UrhG § 68a). The three pages are music, words, ornaments and library marks only: no
portraits, no logos or watermarks. Every word on each was read: the Latin Dies irae, the German underlay, the Mass
texts, instrument names, headings, the pencil note; nothing demeaning. The card is a place with no person in it.

## Makers' death years (each from a source opened)

- Wolfgang Amadeus Mozart, 27 January 1756 to 5 December 1791 (raw/wiki_wolfgang_amadeus_mozart.json; the ÖNB
  manifest's person field "Mozart, Wolfgang Amadeus, 1756-1791"; the 1800 record's creator heading).
- Franz Xaver Süssmayr, 1766 to 17 September 1803 (raw/wiki_franz_xaver_sssmayr.json).
- Joseph Eybler, 8 February 1765 to 24 July 1846 (raw/wiki_joseph_eybler.json).
- The German words in the 1800 score, the 1736 missal's text and printer, and the card photograph: anonymous on the
  item (the photochrom published by Photoglob Co., Zürich; "P.Z." on the print).

## 1.jpg: Mozart's autograph, working score, fol. 65r, the opening of the Dies irae (Vienna, ÖNB, Mus.Hs.17561/b)

- Item: "Requiem [KV 626]", Mozart, 1791, Musikhandschrift, "Partitur, Autograph und diverse andere Handschriften, u.
  a. von Franz Xaver Süßmayr; 2 Bde.: 1) "Ablieferungspartitur" ..., 2) "Arbeitspartitur"; 100 Bl." Signatur
  "Mus.Hs.17561/b / A/Mozart,W.A./3 MUS SOND", barcode +Z146057807, catalogue https://data.onb.ac.at/rec/AC14016779
  (raw/onb_manifest_10040BE4.json). The record adds: "Bl. 65r: "Alles, was nicht mit einer bleyfeder eingezäunt ist,
  ist Mozarts handschrift"; "bis nach pagina 32"" and "Bd. 2 ("Arbeitspartitur"): Bl. 65-86 Kauf Maximilian Stadler,
  1831".
- RISM's record of the volume, https://rism.online/sources/600100963 (raw/rism_600100963.json), contents of vol. 2:
  "I. Dies irae (Bl. 65r-69v)". The manifest's start canvas is canvas 8, and canvas 52 is fol. 87r (as on the sister
  page), so fol. 65r is canvas 8; the leaf itself carries the folio number "65." in red, top right, and the heading
  "Dies irae".
- File: canvas 8, https://api.onb.ac.at/iiif/image/v3/10040BE4/uk4nGb4kQJRrVgb8/full/max/0/default.jpg (1990 x 1522),
  saved as raw/onb-10040BE4-c08.jpg. The manifest's requiredStatement: "Attribution: Austrian National Library";
  provider "Department of Music"; homepage https://data.onb.ac.at/rep/10040BE4.
- Terms checked again today, https://www.onb.ac.at/nutzung (raw/onb-nutzung-extract.txt): "An diesen Inhalten macht
  die Österreichische Nationalbibliothek kein eigenes urheberrechtliches Verwertungsrecht geltend. Sie erklärt sich
  insofern auch mit einer Nachnutzung dieser Inhalte in der abrufbaren Webauflösung ausdrücklich einverstanden." The
  one restriction is for "Scans, die vom Kooperationspartner Google erstellt wurden" (non-commercial for a limited
  time). This is a manuscript scanned for the Department of Music (the manifest's provider), not a Google book scan,
  so the restriction does not apply; it is not labelled non-commercial anywhere. Our final is 1600 px, below the
  resolution offered. The library asks for a credit with title and date and "[Portal]/Österreichische
  Nationalbibliothek" with the citation link: media.json's credit gives both. The same terms were accepted for the
  Lacrimosa leaves and Ave verum corpus.
- Public domain by age: written by Mozart in Vienna in 1791; he died 5 December 1791. Unpublished manuscript: US,
  created before 1931 by an author dead more than 70 years; EU (Austria) and Israel, life plus 70 ended in 1861; life
  plus 100, in 1891. The instrument parts inside the pencil line are by later hands; Nowak's preface (Bärenreiter TP
  152, as quoted in ../lacrimosa-mozart/claims.md, "nowak") says "Signs of his [Eybler's] activity are visible in the
  manuscript Cod. 17.561 b ... from the Dies irae on"; Eybler died 1846. The two-line note at top right is unsigned and
  a statement of fact. The folio numbers and the round blue stamp ("Musiksammlung Österr. Nationalbibliothek") are the
  library's.
- What is on the page (read at full size): "Zum Requiem" top left (my reading), "Dies irae" heading, "Allo: assai",
  twelve staves in common time; the bottom five labelled Canto, Alto, Tenore, Basso, Organo e Basso, each "Tutti";
  words "Di-es irae, Di-es illa solvet saeclum in favilla Teste David cum Sy-" under soprano and bass; figures under
  the bass; the wavy pencil line around most of the instrument staves (staves 4 to 7 whole,
  staves 2 and 3 from about the fourth bar; staff 1, the first violins, and the strings' first bars are outside it); staves
  6 and 7 marked "in D" at the left. The note at top right, read: "Alles was nicht mit einer Bleyfeder eingezäunt ist,
  ist Mozarts Handschrift bis [nach] pagina 32." No figures, nothing demeaning.
- Caption facts: the note's wording (on the leaf and in the ÖNB record); Mozart wrote the voices and figured bass of
  the Sequence (sister claims: heimbucher, "complete the vocal parts and the figured bass of ... the sequence"; amz1801,
  Süssmayr: "die 4 Singstimmen und den Grundbass sammt der Bezifferung ganz vollendet"); Eybler "seems" the first asked
  and his activity from the Dies irae on (nowak). Which staves sit outside the line: read on the leaf.

## 2.jpg: Breitkopf & Härtel's full score (Leipzig, 1800), p. 29, "N. II. Dies irae etc."

- Item: "Missa pro defunctis : Requiem. W. A. Mozarts Seelenmesse mit untergelegtem deutschem Texte", Leipzig :
  Breitkopf & Hartel, 1800; "German and Latin words", "Cover title: Oeuvres de Mozart. Messe de Requiem. No. I des
  partitions en 2 cahiers", references "RISM A/I, M 4050/51". IA identifier missaprodefuncti00moza; contributor and
  sponsor "Boston Public Library"; call_number "M2010.M93 K.626 1800"; OCLC 81179655 (raw/first1800_meta.json). The
  arranger's notes (voices-data/spring/dies-irae/NOTES.md) name this copy as the earliest known printing and as the
  source of every note in our song file.
- Page: printed p. 29 = IA leafNum 39 = download index n38 (raw/first1800_pages.json; the printed "29" is visible).
  The arranger's notes give the Dies irae as pp. 29 to 42, p. 29 = bars 1 to 4. File
  https://archive.org/download/missaprodefuncti00moza/page/n38.jpg (2228 x 1752), saved as raw/first1800_n38.jpg. The
  sister page used p. 89 (n98) of the same copy, a different page.
- Public domain by age: printed Leipzig 1800. Music by Mozart (died 1791), the instruments completed after his death
  (Süssmayr died 1803, Eybler 1846). The German underlay is unsigned on the page (the arranger's notes record that
  IMSLP names Johann Arnold Minder as its translator; not checked here): whoever wrote words printed in 1800 was born
  before about 1785 and died long before 1925. US: published before 1931. EU and Israel: life plus 70 for every named
  maker ended by 1916; life plus 100 by 1946.
- What it shows: "Allegro assai.", "N. II. DIES IRAE etc.", "29"; stave names Violino primo, Violino secondo, Viola,
  Corni di Bassetto, Fagotti, Clarini in D., Timpani in D. A., Canto, Alto, Tenore, Basso, Organo e Bassi; "Allo.
  assai." over the voices and the bass, "Tutti." on each voice; "Di-es i-rae, Di-es il-la, sol-vet" with the German
  "Er-den wan-ken, Wel-ten be-ben, wenn du"; "Moz. Req." and the signature number "7" at the foot. No stamps or
  figures.
- Caption facts: date, publisher and place from the record; "earliest known printing" and "our voice parts" from the
  arranger's notes; "Allegro assai" and the German words read on the page.

## 3.jpg: Missale Romanum (Venice, 1736), p. lxi, "Missae pro defunctis", the Sequentia

- Item: "Missale Romanum ex decreto sacrosancti, Concilii tridentini restitutum, S. Pii V. Pont. max. jussu editum,
  Clementis VIII, & Urbani VIII", Venetiis, ex Typographia Balleoniana, 1736; "Printed in red and black, Title
  vignette, Head and tail pieces, decorative initials. Includes music." IA identifier missaleromanumex00cath_0;
  contributor "Music Library, University of North Carolina at Chapel Hill"; call_number (UNC bib record) "b4901179";
  OCLC 1049694578 (raw/missal1736_meta.json). Scanned by the Internet Archive at Chapel Hill for the library (not a
  Google scan); the record states no rights restriction.
- Page: printed p. LXI = IA leafNum 561 = download index n560 (raw/missal1736_pages.json; "lxi" printed top right).
  Found by IA's search inside the book ("Teste David cum Sibylla"). File
  https://archive.org/download/missaleromanumex00cath_0/page/n560.jpg (3031 x 4410), saved as
  raw/missal1736_n560.jpg. The Sequence continues on p. lxii (n561, not used).
- Public domain by age: printed Venice 1736; the text is the anonymous liturgy of the Roman Missal (the sequence
  itself 13th century: sister claims, julian and ce), the printing house long gone. US: published before 1931. EU
  and Israel: an anonymous 1736 publication, out of any term.
- What it shows: "MISSAE" (red) "PRO DEFUNCTIS." (black); "IN COMMEMORATIONE omnium fidelium Defunctorum.
  Introitus."; a woodcut initial R in a leafy frame with a small skull in its bowl and crossed rods behind (an
  ornament, no human figure); "Requiem aeternam dona eis Domine", "Psalmus 64.", the Oratio "Fidelium Deus", "Lectio
  Epistolae beati Pauli Apostoli ad Corinthios. 1. Cor. 15.", "Graduale."; right column "Psal. 111.", "Tractus.",
  "Sequentia.", then "Dies irae, dies illa, / Solvet saeclum in favilla: / Teste David cum Sibylla. / Quantus tremor
  est futurus, / Quando Judex est venturus, / Cuncta stricte discussurus!" and on to "Juste judex ultionis, / Donum fac
  remissionis / Ante diem rationis."; catchword "In-". Faint show-through from the verso. Nothing demeaning.
- Caption facts: date and place from the record and title; "twenty years before Mozart was born" (1736; born 1756);
  "Mass for All Souls' Day": the page's "In commemoratione omnium fidelium defunctorum", and Julian (sister claims,
  julian): "In the Roman Missal it is the Sequence on All Souls' Day"; "the first of the Masses for the dead": it opens
  the "Missae pro defunctis" section on the page; "our song sets its first two stanzas": the arranger's notes ("the
  first two stanzas of the Latin sequence Dies irae"; words as printed end "cunc-ta stric-te dis-cus-su-rus").

## 4.jpg (card): Schönbrunn Palace, Vienna, photochrom, about 1890 to 1900

- Item: the Library of Congress record, https://lccn.loc.gov/2002708400/mods (raw/loc_2002708400_mods.xml):
  "[Schoenbrunn Castle (i.e., Schönbrunn), Vienna, Austro-Hungary]", "Photochrom prints-Color-1890-1900", "[between
  ca. 1890 and ca. 1900]", "1 photomechanical print : photochrom, color.", "No known restrictions on publication.",
  "Title from the Detroit Publishing Co., Catalogue J--foreign section, Detroit, Mich. : Detroit Publishing Company,
  1905.", "Print no. "6382".", "LOT 13417, no. 035 [item]", "LC-DIG-ppmsc-09213", hdl:loc.pnp/ppmsc.09213. No
  photographer or publisher named.
- Files: the full-size file from Commons, "Schoenbrunn Castle (i.e., Schönbrunn), Vienna,
  Austro-Hungary-LCCN2002708400.jpg" (raw/schonbrunn_commons_wikitext.json: source "Library of Congress", catalogue
  http://lccn.loc.gov/2002708400, {{LOC-image|id=ppmsc.09213}}, permission {{PD-1923}}, category "Views from
  Gloriette Schönbrunn"), https://upload.wikimedia.org/wikipedia/commons/0/0b/Schoenbrunn_Castle_%28i.e.%2C_Sch%C3%B6nbrunn%29%2C_Vienna%2C_Austro-Hungary-LCCN2002708400.jpg
  (3495 x 2586), saved as raw/schonbrunn_photochrom_6382.jpg. The Library of Congress's own server gave only its 1024
  px access copy (https://tile.loc.gov/storage-services/service/pnp/ppmsc/09200/09213v.jpg, raw/loc_09213v.jpg), the
  same picture.
- Public domain by age: anonymous photograph, printed and sold by Photoglob (Zürich; "P.Z." on the print); LoC dates
  it 1890 to 1900, and it was in the Detroit Publishing catalogue by 1905. US: published before 1931. EU and Israel:
  anonymous work, 70 years from publication, long expired. Life plus 100 countries: no named maker; published well
  over 100 years ago.
- What it shows (checked at full size): from the wooded slope of the Gloriette hill, a lawn, a row of bushes, the
  palace's formal garden (six lawns with round beds, gravel walks, clipped hedges with white garden statues), the
  palace, and suburbs and hills beyond; the printed title "6382. P.Z. - WIEN. SCHLOSS SCHÖNBRUNN" at the foot. No
  person visible anywhere, even at full size; the statues are garden sculpture, far off. Landscape.
- Caption facts: "seen from the Gloriette hill": Commons category "Views from Gloriette Schönbrunn", and the view
  itself (from the hill south of the palace, looking over the garden); "Mozart played here for the imperial court in
  1762, when he was six": Jahn, Life of Mozart, vol. 1 (London: Novello, Ewer & Co., 1882), p. 27, chapter "Vienna,
  1762" (raw/jahn1_djvu.txt; IA lifeofmozart01jahn, Wellesley College Library): "L. Mozart received a command to bring
  his children to Schönbrunn ... Their playing surpassed all expectation, and they were afterwards repeatedly summoned
  to court"; six from his birth on 27 January 1756 (raw/wiki_wolfgang_amadeus_mozart.json). The caption gives no day
  (Jahn's translation prints "September 13"; not checked further). Wikipedia's Schönbrunn article
  (raw/wiki_schonbrunn_palace.json) also places the 1786 "contest between Mozart & Salieri" there; not used.

## Rejected or not used

- Sister page files (fol. 87, 1800 p. 89, 1877 p. 51, St Stephen's interior photochrom): not reused, as asked.
- Missale Romanum (Antwerp: Plantin, 1575), UNC Music Library, IA missaleromanvmex00cath, p. 87 (n738): the same text
  and an older printing, but its initial R is a woodcut Resurrection scene with human figures. Pages carry no pictures
  of people, and the only allowed crop is to the page, so not used.
- Earlier Roman missals: Lyon, Gibolet, about 1496 (Bibliothèque Sainte-Geneviève OEXV 620, PDM) and Venice, Hamann,
  1491 (Wrocław): their Gothic type has no usable OCR, so the Dies irae could not be found in them; whether they print it
  was not established. Google Books scans of 16th-century missals (bub_gb_*): skipped for Google's non-commercial
  usage note. Rampazetto 1573 and the 1546 Venice missal: no searchable text.
- Card candidates: "The Graben, Vienna" photochrom (LCCN 2002708406), a street Mozart lived on, but crowded with
  people, two of them large in the foreground; Hofburg photochrom (LCCN 95509390): a woman large in the
  foreground, and the Michaelertrakt was built after Mozart; St Stephen's exterior photochrom (LCCN 2017659113) and
  the Rijksmuseum's 19th-century photographs of the cathedral: portrait-shaped; Rijksmuseum "Wien. Der Graben."
  (A. Wimmer, RP-F-F01090-X): many people and the maker's death year unknown; "Panorama von Wien" (RP-F-F01090-W):
  after a drawing by G. Veith, dates unknown; "Kärnthnerstrasse" (RP-F-00-2891): the 1869 Opera, figures, dated "1875
  to 1900"; Alois Auer's rooftops of Vienna (Met 282222): portrait-shaped; Hollar's View of Vienna (Met 370759): a
  4 x 16 cm strip; Wohlmuth's Rauhensteingasse (Mozart's last home): its Commons source is a picture agency, not a
  library; Schütz's "Am Graben" (1781) on Commons: a small copy from a blog, holder not named.
- Portraits of Mozart, Süssmayr or Eybler, and any judgment scene: none used.
