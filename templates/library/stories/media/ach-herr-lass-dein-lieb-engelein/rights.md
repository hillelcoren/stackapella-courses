# Ach Herr, lass dein lieb Engelein: image rights evidence

Checked 2026-12-14. Originals in raw/, downloaded with plain curl, one request at a time, from the BSB IIIF image
server (api.digitale-sammlungen.de), the Internet Archive IIIF server (iiif.archive.org) and the Architekturmuseum der
TU Berlin (architekturmuseum.ub.tu-berlin.de). Finals made with sips only (BMP round trip strips metadata), long side
1600 px; JPEG quality 82 (1.jpg), 74 (2.jpg) and 70 (3.jpg) to stay under 600 KB each; crops noted per file. Total
1,722,068 bytes. Every printed or written word on each final was read; nothing demeans anyone. No drawn, painted, engraved or
photographed human figure is the subject of any final: 3.jpg has a few small figures by the market carts at the foot
of the church and the carved figures of the church's own portal, all incidental to the building. No subject or file is
used on another song page (checked every templates/library/stories/media/*/media.json in content-chorales on
2026-12-14: no Schmid tablature, no Frauenkirche or other Nuremberg view, and no Bach-Gesellschaft page 131 or 132 of
vol. 12.1; wer-hat-dich-so-geschlagen uses p. 31 of the same volume, a different page and chorale).

SHA-1 of the raw files (shasum raw/*.jpg):
- bga_community_band12_0156.jpg 99d9c63a1e9a403f4790a15f8a3093ec1481aa0d
- schmid1577_bsb00083823_00137.jpg 7ae2c997cdc5ba1666ba99fa3d78aab5574eff22
- tuberlin_F6282_stich_frauenkirche.jpg 10de67e608057f6d61d21f1a7c55e907d603b43f

Metadata saved in raw/: schmid1577_bsb00083823_manifest_v3.json, bga_community_meta.json,
tuberlin_F6282_europeana.json and tuberlin_F6282_record.html.

## Makers' death years (life+100 check)
- Martin Schalling, words: 21 April 1532 to 29 December 1608 (Julian, Dictionary of Hymnology, 1892, p. 1004; ADB 30,
  1890, pp. 566 to 569).
- Bernhard Schmid, compiler of the 1577 tablature: 1535 to 1592 (BSB record creator heading "Schmid, Bernhard,
  1535-1592", GND 122728165). The tune is anonymous.
- Johann Sebastian Bach, harmony: died 28 July 1750 (Canterbury Dictionary of Hymnology, "Johann Sebastian Bach").
- Wilhelm Rust, editor of BG vol. 12.1: died 1892 (the song file's makers list and licence note).
- Michael Stich, photographer of 3.jpg: died 1918 (the holder's record: "Michael Stich (gest. 1918, als Fotograf)").
All died before 1926, so every file is out of copyright under life+100 (Mexico) as well as life+70 (EU, Israel), and
the two printed pages were published long before 1931 (US). The photograph's holder waives any rights with CC0.

## 1.jpg: Bernhard Schmid, organ tablature, Strasbourg 1577, second book, No. XI, fol. 67

- Item: Schmid, Bernhard: Zwey Bücher. Einer Neüen Kunstlichen Tabulatur auff Orgel vnd Jnstrument (Straßburg:
  Bernhard Jobin, 1577; note "Getruckt zu Straßburg, bei Bernhart Jobin. M.D.LXXvij."; "Durch Bernhart Schmid, Burger
  vnd Organisten zu Straßburg"). Holding institution "München, Bayerische Staatsbibliothek", call number
  "2 Mus.pr. 62", RISM A I, S 1692; RISM B I, 1577/12; RISM DKL 1577,08; WorldCat 165379297;
  URN urn:nbn:de:bvb:12-bsb00083823-6. Manifest https://api.digitale-sammlungen.de/iiif/presentation/v3/bsb00083823/manifest
- Manifest "rights": "https://creativecommons.org/publicdomain/mark/1.0/"; requiredStatement "Holding institution:
  München, Bayerische Staatsbibliothek; Digitized by: Bayerische Staatsbibliothek".
- Page: canvas 137, label "(0137)"; file
  https://api.digitale-sammlungen.de/iiif/image/v2/bsb00083823_00137/full/full/0/default.jpg (3472 x 5628). Found from
  the book's register of the second book (canvas 11: "11 Hertzlich lieb hab ich dich O Herr. à 4.") and by reading the
  title boxes of canvases 109 to 150; the second book begins at canvas 109 ("Das Ander Buch").
- Crop: x 110 to 3380, y 20 to 5600, to the page alone: the facing page's edge and the gutter on the left and the
  fore-edge on the right are cut away. Resized to 1600 high.
- What it shows: the end of No. X (top row), then the box "Hertzlich lieb hab ich dich O Herr etc. A 4. XI." with an
  ornament, and five rows of German organ letter tablature. Ink foliation "67" at top right; printed signature mark at
  the foot. No figures, no text besides the heading.
- Caption facts: earliest known form of the tune, Strasbourg 1577: Zahn vol. 5 (1892), No. 8326, p. 114 ("Die
  Diskantmelodie findet sich mit Koloraturen schon im Tabulaturbuch von Bernhard Schmid. Straßburg 1577, II. Nr. 11");
  Julian p. 1004; Lutheran Chorale Book "Herzlich lieb". The letters-for-notes description is what the page shows.
- Not used: canvas 12 ("Abb."), a portrait illustration in the same book (a human figure).

## 2.jpg: Bach-Gesellschaft, Jahrgang 12.1 (1863), p. 132, the end of the chorale

- Item: Internet Archive bach-gesellschaft-ausgabe ("Bach-Gesellschaft Ausgabe"), file "BGA Band 12" (Johann Sebastian
  Bach's Werke, Jahrgang 12.1, Passionsmusik nach dem Evangelisten Johannes, ed. Wilhelm Rust, Leipzig: Breitkopf &
  Härtel, 1863; foreword signed "Berlin, im August 1863"), leaf 156 = printed p. 132. Image
  https://iiif.archive.org/image/iiif/2/bach-gesellschaft-ausgabe%2FBGA%20Band%2012_jp2.zip%2FBGA%20Band%2012_jp2%2FBGA%20Band%2012_0156.jp2/full/full/0/default.jpg
  (2488 x 3351). This is the arranger's own source scan (the song file's licence.source; voices-data ach-herr/dl/h0156).
  Whole page, resized to 1600 high.
- Plainly: this is a community upload, not a library scan. The IA record (raw/bga_community_meta.json) has
  "collection": "opensource", "community"; "uploader" a private person; "scanner": "Internet Archive HTML5 Uploader
  1.7.0"; "licenseurl": "https://creativecommons.org/publicdomain/mark/1.0/". It names no holding library or call number.
- Why it is still public domain: the page is the Bach-Gesellschaft edition printed in Leipzig in 1863; the music is
  Bach's (died 1750), the words Schalling's (died 1608), and the editor Wilhelm Rust died in 1892; nothing on the page is
  by anyone later. Out of copyright everywhere (US: published before 1931; EU, Israel life+70 and Mexico life+100 long
  past). A faithful scan of a flat public domain page adds no new copyright (US Bridgeman v. Corel; EU Art. 14 DSM
  Directive 2019). The same reasoning and the same IA item were accepted for o-sacred-head-now-wounded (BG vol. 4) and
  wer-hat-dich-so-geschlagen (BG vol. 12.1, p. 31).
- What it shows: page number 132; three systems of soprano, alto, tenor (C clefs), bass and organ/continuo with figures,
  three flats; the repeat sign closing the first half under "tra-gen; / Ta-ge!"; the second half to "e-wig-lich!" with a
  closing double bar; pause signs over line ends; footer "B.W. XII. (1)". No figures, no other text.
- Caption facts: the chorale ends the Passion: BG vol. 12.1 contents (No. "Ach Herr, lass dein' lieb' Engelein" is the
  last movement before the "Anhang", which begins p. 135); Netherlands Bach Society movement list (40 is the last).
  Our notes from pp. 131 and 132 in E flat: the song file's licence.source and DIFFS.md.

## 3.jpg (card): Michael Stich, the Frauenkirche in Nuremberg, before 1918

- Record: Architekturmuseum der TU Berlin, Inv. Nr. F 6282, "Stadtpfarrkirche Unserer Lieben Frau (Frauenkirche),
  Nürnberg: Ansicht", "N.N. / Michael Stich", "Foto: Foto auf Karton, 35,1 x 28,3 cm". Item page
  https://doi.org/10.25645/6xv8-6ves (saved as raw/tuberlin_F6282_record.html): "Werk und Digitalisat sind gemeinfrei
  (CC0 1.0 Universal, https://creativecommons.org/publicdomain/zero/1.0/), aber wir freuen uns über einen Bildnachweis:
  Architekturmuseum der TU Berlin, Inv. Nr. F 6282 / https://doi.org/10.25645/6xv8-6ves". The Europeana/DDB record
  (raw/tuberlin_F6282_europeana.json) gives dcCreator "Michael Stich (gest. 1918, als Fotograf)" and edmRights CC0 1.0.
  The embedded comment in the museum's JPEG says "unbek. Fotograf ... (ohne Dat.)": the record itself is undated.
- Public domain: the holder places work and scan under CC0; the photographer died in 1918, so the photograph is out of
  copyright under life+70 and life+100 in any case.
- File: https://architekturmuseum.ub.tu-berlin.de/index.php?BEX=14674599 (2420 x 3000). Crop: x 280 to 2120, y 290 to
  2280, the photograph alone inside the card mount, so the mount's pencil inscription and inventory mark are left out,
  and the bottom of the print with two market women and a man in the foreground is cut away. 1840 x 1990, resized to
  1600 high.
- What it shows: the Frauenkirche from the north-west corner of the market square: roof with dormers, buttressed side
  wall, the stepped west gable with pinnacles and a slender turret, the porch with two portals and the clock, an iron
  railing; market carts and a few tiny figures at the foot; town houses on the right. Shop signs on the right are
  small and not legible as brands.
- Caption facts: Schalling pastor at the Frauenkirche from 1585 until blindness: ADB 30 (1890), pp. 566 to 569 ("1585
  als Pfarrer an die Frauenkirche in Nürnberg berufen"; "wurde dann aber blind und legte seine Predigerstelle
  nieder"); Julian p. 1004 ("appointed, 1585, pastor of St. Mary's church in Nürnberg, where he remained until
  blindness compelled him to retire"). Earliest known printing Nuremberg 1571: Wackernagel vol. 4, No. 1174; ADB. The
  market square: the museum's companion record "Frauenkirche, Nürnberg. Hauptmarkt, Schöner Brunnen" and the Rijksmuseum
  stereograph RP-F-F13589 "Nurnberg. Schonerbrunnen und Frauenkirche". The caption does not claim the church looked
  this way in Schalling's day.

## Rejected

- St Nicholas' Church, Leipzig (first performance, 1724): every view found was CC BY-SA, CC BY-NC-SA or In Copyright
  (Deutsche Fotothek, Stadtgeschichtliches Museum Leipzig, Leibniz-Institut für Länderkunde via Europeana); the one
  Public Domain Mark item on Commons ("Nikolaikirchhof 1860.jpg", Adolph Werl, lithograph) is a crowded square scene.
- St Thomas's Church, Leipzig: subject already used (o-sacred-head-now-wounded).
- Amberg, Sigurd Curman's 1901 lantern slides at Tekniska museet (Public Domain Mark): the photographer died in 1966,
  so not public domain under life+70; one also shows a crucifix and children.
- Amberg, Otto Stiehl's 1899 photographs (TU Berlin, CC0): Stiehl died 1940, failing life+100; weaker tie to the song.
- Strasbourg Minster organ, lithograph facsimile of 1851 (TU Berlin, CC0): its wing painting and carved figures are
  drawn human figures.
- Rijksmuseum stereographs of the Frauenkirche: Christian König (RP-F-F06123), death year not found; J. F. Stiehm
  (RP-F-F13589), a small stereo view with the Schöner Brunnen's statues in front.
- Gastritz, Newe Symbola (Nuremberg, 1571), the hymn's earliest printing: no digitized copy found.
