# The Strife Is O'er: image rights evidence

Checked 2026-12-10. Originals in raw/ (downloaded with plain curl, one request at a time, spaced out, generic user
agent: pages from archive.org, the card from upload.wikimedia.org, a rejected candidate from the Met). Finals made with
sips only (BMP round trip strips metadata), long side 1600 px, quality 82. Only 1.jpg is cropped (to drop the scanner's
"Digitized by Google" mark at the foot of the page); 2.jpg to 5.jpg are the whole scanned page or print, resized.

SHA-1 of the raw images (shasum raw/*.jpg):

- daniel1855_n382.jpg 1cf573053ac26041d8f1e3e61eed71e7844ef2b7 (used, 1.jpg)
- daniel1844_n385.jpg d83ed3a5c876525a54e52844f815bb86981907db (same page in the 1844 copy; gutter cut off, not used)
- ham1861_n173.jpg 153595e7977391be9f64545f7eddca8827f786d7 (used, 2.jpg)
- ham1861_n174_hymn115.jpg 80348ba025da37f39ff958f4562d279ca21295a6 (next page, Hymn 115, not used)
- hymnal1894_n158.jpg 0b05541b11525dbc0882168a8a9389aae00d43f5 (used, 3.jpg)
- hymnal1894_n159_hymn122.jpg 20ae5c577dd210d1962bc688e28d02de396d32bd (next page, not used)
- hymnal1916_n296.jpg bc5b4fd72d06bf6765c5fb446eaad5074c9bc36a (used, 4.jpg)
- hymnal1916_n297_hymn174.jpg 8bf6af5221001ec58a08f11df333ca4f79ec1fb2 (next page, not used)
- hezekiah_photochrom_15011.jpg 1609bf70892a9a2e3f9d18543c2a9e2ea2d60773 (used, 5.jpg)
- salzmann_DP131301.jpg b12191efb19f5207e1e477b9538e80a239337090 (rejected card candidate, see Rejected)

Metadata saved in raw/: daniel1855_meta.json, daniel1844_nypl_meta.json, ham1861_meta.json, hymnal1894_meta.json,
hymnal1916_meta.json, julian1907_meta.json (with julian1907_vol1_finita_excerpt.txt, the OCR of Julian's entry),
hezekiah_commons_wikitext.json, salzmann_met_286980.json, and the Wikipedia records for death years (wiki_*.json).
No IA record has a rights or licenseurl field, so the pages rest on public domain by age.

A faithful scan of a flat page adds no new copyright: US (Bridgeman v. Corel), EU (Art. 14 DSM Directive 2019). All
four pages are type and music only: no figures, ornaments of people, logos or watermarks (1.jpg's scanner mark is
cropped off). Every word on each was read: Latin and English hymn texts, a psalm verse, headings and credits; nothing
demeaning.

## Makers' death years (each from a source opened)

- Hermann Adalbert Daniel, 1812-1871: German Wikipedia intro, "* 18. November 1812 in Köthen (Anhalt); † 13. September
  1871 in Leipzig" (raw/wiki_de_daniel_intro.json).
- William Henry Monk, 1823-1889: IA associated-names "Monk, William Henry, 1823-1889" (raw/ham1861_meta.json) and the
  Wikipedia summary "(1823–1889)" (raw/wiki_william_henry_monk.json).
- Francis Pott, 1832-1909: English Wikipedia infobox, death date 26 October 1909 (raw/wiki_francis_pott_intro.json).
- Giovanni Pierluigi da Palestrina, died 1594: Wikipedia summary "(c. 1525 – 1594)"
  (raw/wiki_giovanni_pierluigi_da_palestrina.json).
- The Latin hymn: anonymous. Julian, A Dictionary of Hymnology (1907 ed., vol. 1, IA dictionaryofhymn01lond, djvu
  text, saved excerpt): "This hymn is of unknown date and authorship. Daniel, ii. p. 363, gives it without note or
  reference of any kind ... It has not been traced earlier than the Hymnodia Sacra, Münster, 1753, p. 99."

## 1.jpg: Daniel, Thesaurus Hymnologicus, vol. 2 (Leipzig, 1855), p. 363

- Item: "Thesaurus hymnologicus sive hymnorum canticorum sequentiarum circa annum 1500 usitarum collectio amplissima
  ... Herm. Adalbert. Daniel ... Tomus 2", IA identifier bub_gb_3o24xdyMSN0C; contributor "National Library of
  Naples"; sponsor Google; source books.google.com id 3o24xdyMSN0C. No call number in the record. The title page
  (leaf n4, OCR) reads "LIPSIAE SUMPTIBUS J. T. LOESCHKE. M D C C C L V."
- Page: printed p. 363 = IA leaf n382 (found in the djvu XML; the printed "363" is visible). File
  https://archive.org/download/bub_gb_3o24xdyMSN0C/page/n382.jpg (1462 x 2500), saved as raw/daniel1855_n382.jpg.
  1.jpg is cropped to the top 2300 px (offset 0, 0; full width), dropping blank margin and the "Digitized by Google"
  mark in the bottom corner.
- The 1844 date: the New York Public Library copy of the same volume, IA thesaurushymnol02danigoog (record date 1844,
  volume 2, publisher J. T. Loeschke; raw/daniel1844_nypl_meta.json), carries the hymn on the same p. 363 (leaf n385,
  raw/daniel1844_n385.jpg), but its scan cuts off the left column at the gutter, so the 1855 copy is used. I did not
  see that copy's title page; the 1844 date is the record's.
- Public domain by age: printed 1855; editor Daniel died 1871; the hymn is anonymous and in print by 1695 (Julian 1907, vol. 2, New Supplement, p. 1636).
  The other texts on the page (the end of No. XLVII, the start of No. XLIX) are older anonymous Latin hymns in the same
  collection. US: published before 1931, PD. EU and Israel: life plus 70 for Daniel ended at the end of 1941.
- What it shows: Latin verse in two columns, No. XLVIII complete (five stanzas), no music, no note under it (agreeing
  with Julian's "without note or reference of any kind").
- Caption facts: anonymous Latin, earliest known source Symphonia Sirenum, Cologne, 1695 (Julian 1907, vol. 2, p. 1636, superseding his vol. 1 "1753"), Daniel gives no source (Julian, above);
  Pott's translation of this hymn (Julian: "The strife is o'er, the battle done. By F. Pott").

## 2.jpg: Hymns Ancient and Modern (London, 1861), Hymn 114

- Item: "Hymns ancient and modern for use in the services of the Church with accompanying tunes. Compiled and arr.
  under the musical editorship of William Henry Monk" (London: Novello, 1861). IA identifier hymnsancientmode00unse;
  contributor "University of Toronto, Faculty of Music Library"; call_number "M2136 .H97 1861 MUSI"; barcode
  31761034933820; OCLC 977295457 (raw/ham1861_meta.json). The same copy as the Abide with Me story's 2.jpg.
- Page: IA leaf n173 (pages unnumbered), headed "Easter." and "Hymn 114."; file
  https://archive.org/download/hymnsancientmode00unse/page/n173.jpg (2382 x 3287), saved as raw/ham1861_n173.jpg.
  The arranger's notes give "leaf 174" from the IIIF index; page/n174 is Hymn 115 (raw/ham1861_n174_hymn115.jpg), so
  the right download index is n173. Whole page, resized.
- Public domain by age: published London 1861; arranger Monk died 1889; translator Pott died 1909; Latin anonymous.
  US: published before 1931, PD. EU and Israel: life plus 70 for Pott ended at the end of 1979.
- What it shows: printed music in four sharps with "Al-le-lu-ia" under the opening, "Org.", segno signs, Psalm 98:1
  as a motto, the five verses in two columns and a separate Amen. No figures.
- Caption facts: "Easter." heading on the page; the words "The triumph of the Lord is won" on the page; the tune
  index (OCR, leaf 25 area) lists "Victory" without the asterisk that marks tunes "composed for this work, or now
  printed for the first time"; the arranger's notes record its line as "Victory | From Palestrina | Harmonized or
  Arranged by W. H. Monk | 114". Julian: Pott's translation was "given with extensive alterations in H. A. & M., No. 114"
  the same year it first appeared. "Earliest known printing" of words and tune together is hedged as known, not first.

## 3.jpg: The Hymnal Revised and Enlarged (New York: Century Co., 1894), No. 121

- Item: "The Hymnal: revised and enlarged, as adopted by the General Convention of the Protestant Episcopal Church in
  the United States of America in the year of our Lord 1892" (New York: Century Co., 1894). IA identifier
  denlgen00epis; contributor and sponsor "Princeton Theological Seminary Library"; call_number "SCC"
  (raw/hymnal1894_meta.json). The arranger's notes call this our firstPublished (1894).
- Page: IA leaf n158 (no printed page number), headed "Eastertide", No. 121; file
  https://archive.org/download/denlgen00epis/page/n158.jpg (2897 x 4249), saved as raw/hymnal1894_n158.jpg. The
  arranger's notes give "leaf 159"; page/n159 is No. 122 (raw/hymnal1894_n159_hymn122.jpg). Whole page, resized.
- Public domain by age: published New York 1894. Tune credited "Palestrina" (died 1594; harmony Monk's, died 1889),
  words "Tr. by Francis Pott, 1859" (died 1909), Latin anonymous. The book's editors are not named on the page or in
  the record. US: published before 1931, PD. EU: the makers named are all out of term; any anonymous editorial work
  published 1894 is out of the 70-year term for anonymous works.
- What it shows: music in four sharps and 3/2 with verse 1 under the notes, verses 2 to 5, the credit "Twelfth
  Century. Tr. by Francis Pott, 1859.", and the Alleluias and Amen printed after the verses with "Org.". No figures.
- Caption facts: the words "The victory of life is won" and "Palestrina" on the page; "the same tune": the arranger's
  notes compared the US printings by eye with 1861 (not checked note by note by me); "Twelfth Century" against
  Julian's "unknown date ... not been traced earlier than ... 1753".

## 4.jpg: The Hymnal (New York: Church Pension Fund, copyright 1916), No. 173, p. 223

- Item: "The Hymnal as authorized and approved for use by the General Convention of the Protestant Episcopal Church
  in the United States of America in the year of our Lord MCMXVI" (New York: The Church Pension Fund). IA identifier
  newhymnal0000vari; contributor "Internet Archive"; boxid IA41775811; no holding library or call number in the
  record (raw/hymnal1916_meta.json). Copyright page (OCR): "COPYRIGHT, 1916 BY MONELL SAYRE, TRUSTEE / THE PLIMPTON
  PRESS NORWOOD MASS U.S.A."; the preface (OCR) speaks of "This Hymnal of 1918", so this printing is 1918 or later
  and undated. Our song file's source (arranger's notes).
- Page: printed p. 223 = IA leaf n296; file https://archive.org/download/newhymnal0000vari/page/n296.jpg
  (1756 x 2709), saved as raw/hymnal1916_n296.jpg. The arranger's notes give "leaf 297" from the IIIF index;
  page/n297 is No. 174, p. 224 (raw/hymnal1916_n297_hymn174.jpg). Whole page, resized.
- Public domain by age: copyright 1916, published in the US before 1931, PD there. What the page carries is Monk's
  arrangement (died 1889) of Palestrina (died 1594) and Pott's translation (died 1909), "alt." by an unnamed hand.
  The Joint Commission that made the book includes men who died after 1925 (Winfred Douglas 1944, T. Tertius Noble
  1953, per the arranger's notes, not looked up by me), but nothing on this page is credited to any of them.
- What it shows: music in four sharps and 3/2, the opening Alleluias with "Org.", verse 1 under the notes, verses 2
  to 5, "Anon. Latin; Tr. FRANCIS POTT, 1861, alt." and "( 223 )". No figures.
- Caption facts: "Easter Day", "Victory", "Adapted by William H. Monk from Palestrina" on the page; what we sing:
  the song brief (four parts as 1916 prints them, in E, five verses with the opening Alleluias, no Amen).

## 5.jpg (card): The Pool of Hezekiah, Jerusalem, photochrom, about 1890 to 1900

- Commons file page (wikitext saved as raw/hezekiah_commons_wikitext.json): "The Pool of Hezekiah, Jerusalem, Holy
  Land"; Source "Library of Congress" (http://lcweb2.loc.gov/service/pnp/ppmsca/02600/02691v.jpg); notes "Title from
  the Detroit Publishing Co., catalogue J foreign section. Detroit, Mich.: Detroit Photographic Company, 1905. Print no.
  '15011'. Forms part of: Views of the Holy Land in the Photochrom print collection"; Date ca. 1890 to ca. 1900; Author
  unknown; {{LOC-image|id=ppmsca.02691}}; licence {{PD-US}}; category "Holy Land in the Photochrom print collection
  (Photoglob Co.)". Another version on Commons is named "...-LCCN2002725002.tif", giving the LCCN.
- File: https://upload.wikimedia.org/wikipedia/commons/1/1f/The_Pool_of_Hezekiah%2C_Jerusalem%2C_Holy_Land.jpg
  (3543 x 2590, landscape), saved as raw/hezekiah_photochrom_15011.jpg. Whole print, resized to 1600 x 1169. The
  print's own caption, lower right: "15011. P.Z. JERUSALEM. RÉSERVOIR D'ÉZÉCHIAS." (P.Z. = Photoglob Zürich).
- The card rule (landscape; maker died 1925 or earlier, or anonymous and published before 1900): landscape, yes.
  Maker: anonymous (Photoglob's photographer and colorist are unnamed). Date: Library of Congress dates it ca. 1890 to
  ca. 1900; I found no dated Photoglob catalogue to prove the print was out before 1900, only the 1905 Detroit
  catalogue. Anonymous, made about 1890 to 1900: life plus 100 does not apply to an anonymous work, and 70 or 100
  years from about 1900 have both run. US: PD (published before 1931).
- No people: I looked over the full-size print in two halves; walls, roofs, water, domes and hills only, no figures.
  No logos or watermarks.
- Identification of the domes: the large dark ribbed dome, the smaller pale dome with a cross and the square
  Romanesque bell tower match the Met's Salzmann photograph "Jérusalem, Saint-Sépulcre, Vue générale, 1" (1854, Met
  object 286990, viewed), which shows the same three from another side. The Commons Hebrew description places the
  pool in the south of the Christian Quarter of the Old City.
- Caption facts: the date range and title (Commons/LoC); the Holy Sepulchre domes (above). "Built over the place
  honored as the tomb of Jesus" is general knowledge about the church, not from a source opened here; the lead may
  wish to tie it to the story's own source or trim it.

## Rejected

- Francis Pott, Hymns Fitted to the Order of Common Prayer (1861), the first printing of his translation (Julian: "1st
  pub. in his Hys. fitted to the Order of Com. Prayer, 1861, No. 91"): not on the Internet Archive (title, creator and
  phrase searches); HathiTrust's catalogue answered with a bot check (403), so I could not see whether it holds a
  full-view copy.
- Hymnodia Sacra (Münster, 1753), the earliest known source of the Latin: the Bavarian State Library's Digitale
  Sammlungen search answered with a bot check; not found elsewhere.
- Library of Congress photochroms "The front of the Holy Sepulchre" (LCCN 2002725003) and "The interior of the Holy
  Sepulchre" (LCCN 2002725004): both portrait-shaped (2822 x 3755, 2822 x 3743), so not allowed for the card.
- "Tombs of the kings, Jerusalem" photochrom (LCCN 2002725016): a seated person and a figure in a doorway.
- Auguste Salzmann (died 1872), "Jérusalem, Saint-Sépulcre, Entrée principale" (1854; Met 286980, Open Access,
  raw/salzmann_DP131301.jpg): landscape and public domain, but a pale blur at the foot of the doors looks like a person
  who moved during the exposure, and the print is monochrome. Kept as a fallback if the photochrom is turned down.
- loc.gov's own search and API answered with a bot check, so the card is cited through its Commons file page, which
  names the Library of Congress as holder with its ids.

## 5.jpg: EU and Israel reasoning (added 2026-12-11 after the check)

The Commons file carries {{PD-US}} only. The photochrom is anonymous (Photoglob Co., Zürich, print no. 15011, author unknown) and was published by 1905 (Detroit Publishing Co. catalogue J, foreign section, per the Commons record). Anonymous works in the EU and Israel are protected for 70 years from publication, so the term ended by the end of 1975. The Library of Congress item page (loc.gov/item/2002725002) returned 403 to an automated request on 2026-12-11, so its rights advisory was not re-read; the image checker should confirm it by hand.
