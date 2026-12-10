# Wie lieblich sind deine Wohnungen (Brahms): image rights evidence

Checked 2026-12-10. Originals in raw/ (downloaded with plain curl, one request at a time, spaced, generic user agent);
finals made with sips only (BMP round trip strips metadata), long side 1600 px, JPEG quality 82. SHA-1 of the raw files:

- dbc1535_pdfpage689_ps84.jpg a3021b01660f475069899b8778666d8662a58c78 (1.jpg)
- dbc1535_pdfpage688_ps84_heading.jpg 55cae9b5a9faf265fdfc4af6d8cb724f987684f1 (not used; the psalm's heading)
- dbc1535_pdfpage600_colophon.jpg 327f47e8033b0850ad049dcad081c1fef019f58d (not used; the 1535 colophon)
- sibley_39087011310788score.pdf 3bcdbb56a9a5d9a5e9a33fe6013418819d27cbe9 (the library's whole PDF)
- sibley_pdfpage1_title_obj30.tif 7ea210a5236fd715b9bc0ab7f953d53869366a19 (2.jpg; the page image lifted from the PDF)
- sibley_pdfpage42_p42_obj293.tif 73d6380e30ec8c26d3fde0c0df9f470fb541a168 (3.jpg; likewise)
- koch1885_bremen_dom_142_commons.png 365a443810a259dcbf9a41121c2a64364ed33d2f (4.jpg; matches the sha1 the Commons API
  gives, saved in koch1885_commons_page.json)

Records saved in raw/: dbc_117152_record.html (the Ossolineum copy's record in the Dolnośląska Biblioteka Cyfrowa),
ia_dbc_cz1z2_meta.json (the Internet Archive's metadata-only mirror of that record, not used for images),
sibley_426924_item.json (Sibley's item record), imslp_op45_wikitext.txt (IMSLP's list of editions, read through its
API, for the plate dates), brahmsinstitut_op045_werkseite.html (the Brahms-Institut Lübeck work page: first performances),
brahmsinstitut_impressum.html (its terms, why its scans were not used), koch1885_commons_page.json,
wiki_de_louis_koch_fotograf.json and wiki_en_bremen_cathedral.json.

## 1.jpg: Luther's Bible (Wittenberg: Hans Lufft, 1535), Psalm 84

- Item: "Biblia das ist die gantze Heilige Schrifft Deudsch. Mart. Luth, Część 1" (part 1 of 2), Wittenberg, 1535;
  contributor "Luther, Martin (1483-1546). Tłumaczenie"; publisher "Lufft, Hans (1495-1584). Drukarz"; woodcut
  illustrations. Original held by the Zakład Narodowy im. Ossolińskich (Ossolineum), Wrocław, call number XVI.F.14125;
  record oai:dbc.wroc.pl:117152, https://dbc.wroc.pl/dlibra/publication/edition/117152. Rights: "Domena publiczna
  (Public domain)"; access rights: "Dla wszystkich bez ograniczeń" (for everyone, without restrictions).
- Page: the library's file is one 1.1 GB PDF (https://dbc.wroc.pl/Content/117152/BOss%20XVI%20F.14125_cz1z2.pdf,
  799 pages). It was not downloaded whole: its cross-reference table and page tree were read with HTTP range requests
  (one at a time, spaced), and each wanted page's embedded JPEG was saved byte for byte as the library serves it. PDF
  page 689 = the Psalter, leaf XLIIII recto (running head "Der Psalter.", folio "XLIIII." printed): Psalm 84 from
  "Wie lieblich sind deine wonunge HERR Zebaoth." to its end, and Psalm 85 with the heading of Psalm 86. The heading
  of Psalm 84 ("LXXXIIII. Ein Psalm der kinder Korah / Auff der Githith vor zu singen.") is at the foot of the page
  before (PDF page 688, saved, not used). 2412 x 3720 px. The final is the whole page, resized.
- Date: the copy lacks its general title leaf (it opens at Genesis 10, leaf VII), so 1535 is the library's dating,
  confirmed by the copy itself: the end of the second part of the Old Testament (PDF page 600, just before the Psalter's
  part) reads "Ende des Andern teils des Alten Testaments. Gedruckt zu Wittemberg / durch Hans Lufft. M.D.XXXV."
- Public domain by age:
  - Printed 1535. Translator Martin Luther, died 1546; printer Hans Lufft, died 1584 (both from the library's record);
    the woodcut capitals are anonymous work of the same years.
  - US: published before 1931, PD. EU, Israel and every life-plus-100 country: long out of any term.
  - A faithful scan of a flat page adds no new copyright: US (Bridgeman v. Corel), EU (Art. 14 DSM Directive 2019). The library itself marks it public domain, with no use restriction.
- What it shows: type, two woodcut capitals (W and H, ornamental letters only, no figures), marginal glosses, faint
  show-through. Every legible word read: Psalms 84 to 86, nothing demeaning. No library stamp on this page.
- Caption facts: on the page ("Wie lieblich sind deine wonunge HERR Zebaoth"; the lines Brahms set: "Meine seele
  verlanget vnd sehnet sich nach den vorhöfen des HERRN / Mein leib vnd seele frewen sich jnn dem lebendigen Gott."
  and "Wol denen die jnn deinem Hause wonen / Die loben dich jmerdar"). Brahms's words, from the arranger's notes,
  are the same lines in modern spelling. Printer and year: the colophon above.

## 2.jpg: our source, the title page

- Item: "Ein deutsches Requiem : nach Worten der heil. Schrift für Soli, Chor und Orchester (Orgel ad libitum) : op. 45",
  vocal score, 88 p., 28 cm, Leipzig: J. Rieter-Biedermann, dated "1879" by the library. Sibley Music Library, Eastman
  School of Music, University of Rochester; call number (dcterms:source) M2013.B813 R4 R5; handle
  https://hdl.handle.net/1802/17590; item https://sibleydigitalscores.lib.rochester.edu/s/sibley-digital-scores/item/426924;
  PDF https://sibleydigitalscores.lib.rochester.edu/files/original/426924/39087011310788score.pdf. The arranger's
  reading copy. Rights statement: "The organization that has made the Item available believes that the Item is in the
  Public Domain under the laws of the United States ... https://rightsstatements.org/page/NoC-US/1.0/".
- Page: PDF page 1 (its page images are 1-bit CCITT G4 scans, 3424 x 4400; the image was lifted from the PDF unchanged
  into a TIFF wrapper, raw/sibley_pdfpage1_title_obj30.tif). The final is cropped to the page's printed frame with a
  margin (x 270, y 340, 2760 x 3740 px), cutting the scanner's black edge at the top; the binding edge's thin line
  at the top left remains.
- Date: the plate list on the page reads "592 - 596. 1081. 1351."; IMSLP's entry for Kirchner's piano arrangement
  gives plate 1351 as Rieter-Biedermann, Leipzig, Hofmeister's Monatsbericht 1885 p. 34, so this copy was printed in
  or after 1885, from the plates of the plate-1081 vocal score (cataloged 1879). The caption says "in or after 1885".
- Public domain by age:
  - Johannes Brahms, 1833-1897 (the Sibley record's name heading "Brahms, Johannes, 1833-1897"). The border and
    blackletter are unsigned lithographic work for the publisher (the Brahms-Institut's record of the 1868 vocal score
    names only a firm, "Lith. Anst. v. Friedr. Krätzschmer, Leipzig"; this print names none): anonymous, published
    long before 1900. "Ent'd Stat. Hall" is the British registration line.
  - US: published before 1931, PD (and the library's NoC-US statement). EU and life plus 100: Brahms's term ended at
    the end of 1997; anonymous work published before 1900 is out of every term.
  - A faithful scan of a flat page adds no new copyright (as above).
- What it shows: type and an ornamental border of leaves and flowers, no figures. Every word read.
- Caption facts: "Brahms's own piano reduction": the Brahms-Institut work page (saved) describes the engraver's copy of
  the vocal score with "Titel und »Clavierauszug« von Brahms" in his hand; the arranger's notes say he made the vocal
  score himself. Plate 1351 and 1885: as above.

## 3.jpg: our source, p. 42, the opening of No. IV

- Same item as 2.jpg. PDF page 42 = printed p. 42 (the printed "42" on the image; PDF page N is printed page N from
  page 3 on), raw/sibley_pdfpage42_p42_obj293.tif. The final cuts 150 px of scanner edge from the top (3424 x 4200).
- Public domain by age: as 2.jpg. The words are Luther's (died 1546).
- What it shows: music, the heading "IV.", "Mässig bewegt. (M.M. [quarter note] = 92.)", staff names SOPRAN, ALT,
  TENOR, BASS, the piano reduction with cues "Fl.", "Cl.", "Ob.", "p dolce", the words "Wie lieblich sind deine
  Wohnungen, Herr Zebaoth" and "deine Wohnungen, Herr Ze-", plate number "1081". No figures.
- Caption facts, all on the page: the tempo word and mark; key signature of three flats with the movement in E-flat
  (the arranger's notes: E-flat major, 3/4); the choir silent for four bars and entering, each voice marked p, on the
  last beat of bar 4 (the arranger's notes say the same: "The choir enters on the last beat of bar 4"). "Mässig
  bewegt" glossed as "moving at a moderate pace" (my translation).

## 4.jpg (card): Louis Koch, Bremen Cathedral from the north, 1885

- Commons file https://commons.wikimedia.org/wiki/File:Bremen_Dom_142,_Louis_Koch_1885.png (5184 x 3388 PNG,
  22 MB): description "North façade of Bremen Cathedral in 1885, presentation by the photographer Louis Koch";
  source "Staatsarchiv Bremen, Signatur 10.B-Kartei-2491_001"; date 1885; author Louis Koch; permission "Provided by
  the Staatsarchiv for free use in the internet"; licence {{PD-old-100-expired}}. No non-commercial condition anywhere
  on the page. The original holder is named (Staatsarchiv Bremen).
- The object: a cabinet card, the print captioned on the image "BREMEN. Dom. 142.", the mount printed "LOUIS KOCH
  PHOTOGRAPH Bremen, auf der Brake 20".
- Maker: Louis Koch, the name on the mount and on the Commons page. Death year from the German National Library's
  authority file (GND), opened through lobid.org and saved as raw/gnd_1034919261_louis_koch.json:
  https://d-nb.info/gnd/1034919261, "Koch, Louis", born 1843, died 1900, occupation "Fotograf", place of activity
  Bremen, note "Vater des Bremer Fotografen Georg Ludwig Koch (1866-1948); ihre Glasnegativsammlung befindet sich im
  Focke-Museum Bremen". That is the Bremen photographer of this card (his studio name on the mount). Died 1900, so by
  1925: meets the card rule; life plus 100 ended at the end of 2000. Dated 1885 and issued as a sales card, it is
  also public domain in the US (published before 1931).
- Crop: x 200, y 200, 4450 x 2820 px (about 1.58 to 1), then resized to 1600 x 1014. It removes the mount and its
  printing, the printed caption strip, and the street: at full size one man stands on the steps of a house at the left
  (about x 1480, y 3040 to 3145) and two handcarts stand by the building at the right (about y 3090 to 3185); the crop
  ends at y 3020, above them. No person, statue or animal remains. Faint scratches and spots in the sky are the
  print's own.
- What it shows: the cathedral's north side (nave roof, Gothic windows, buttresses, a north door) and the north-west
  tower with its tiered cap, houses on the left, the corner of a Gothic Revival building on the right, gas lamps.
- Caption facts: Brahms conducted movements 1 to 4 and 6 to 7 "10. April 1868, Bremen, Dom, Karfreitagskonzert",
  "Johannes Brahms dirigierte aus dem Manuskript (Bremen)" (Brahms-Institut work page, saved; also the arranger's
  notes). The caption no longer mentions the later restoration or says the church looked the same in 1868: both rested on English Wikipedia (check fix 12, 2026-12-11); "seventeen years after" is 1885 minus 1868. The caption names no soloist (the
  arranger's notes record a dispute over who sang in Bremen).

## Rejected

- Brahms-Institut an der Musikhochschule Lübeck, Digitales Archiv: its scans of the first edition (full score,
  November 1868; vocal score, second issue, November 1868, pp. 51 to 59 for No. 4; chorus parts) would be the best
  pages, but the site's Impressum (saved) says "Downloads und Kopien dieser Seite sind nur für den privaten, nicht
  kommerziellen Gebrauch gestattet" (private, non-commercial use only). Not used, not downloaded. IMSLP's copy of the
  1868 full score is the same Brahms-Institut scan.
- Luther Bible, Wittenberg 1545, Bayerische Staatsbibliothek (bsb11059048, bsb11059049; also on Commons as
  "Biblia 1545.pdf"): the file page states the reproduction is licensed "Out of copyright - non commercial re-use".
  Not used.
- Internet Archive Luther Bibles 1534, 1535 and 1545 uploaded by individuals (1545-biblia-wittenberg, lutherbibel1535,
  german-1534-martin-luthers-bible-wittemberg): no holding library named. bibliagermanica10000vari: a recent scan of
  a book with no date found, probably a modern facsimile. Not used.
- The first edition elsewhere: SUB Hamburg (Brahms's manuscript vocal score), MDZ Munich, HathiTrust, the Library of
  Congress and e-rara all answered automated requests with a bot check or 403; nothing was fetched from them.
- Card alternatives: Library of Congress photochroms of Bremen, about 1890 to 1900 (via Commons, PD): "Emperor
  William's Place" (LCCN 2002713646) shows the cathedral's west towers, but upright, with people and a statue in the
  street, and with the towers as rebuilt from 1888, not as Brahms knew them; "General view" (2002713644) shows the
  cathedral only small on the skyline. L. O. Grienwaldt's market-square card (1864 to 1878, via Commons from the
  Deutsche Fotothek) shows the cathedral's west front but the town hall and stock exchange as the subject, with
  figures; C. J. Billmark's lithograph of about 1850 is of the town hall, with people. Not used.

1.jpg re-saved with sips at quality 74 (from raw/1-q82.jpg) to meet the story check's 600 KB cap (2026-12-11).
