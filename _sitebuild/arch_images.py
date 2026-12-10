# Image licensing database. One record per image. Only status "approved" is ever published.
# Every license was checked on the Wikimedia Commons file page / API (extmetadata) on the date in "verified".
WM = "https://upload.wikimedia.org/wikipedia/commons/"
def _img(title, path, w, h, creator, lic, licurl, subject, alt, caption, kind="photo", status="approved", holder=None, restrictions="", note=""):
    fn = path.split("/")[-1]
    return dict(
        title=title, source_url="https://commons.wikimedia.org/wiki/File:" + fn, file_url=WM + path,
        thumb=WM + "thumb/" + path + "/{w}px-" + fn, width=w, height=h,
        creator=creator, holder=holder or creator, license=lic, license_url=licurl,
        attribution=(f"Photo: {creator}" if lic not in ("Public domain", "CC0") else f"Photo: {creator} ({lic})"),
        commercial=True, modifications=("Share-alike: adapted versions must use the same license" if "SA" in lic else "None"),
        verified="2026-12-03", subject=subject, local=None, alt=alt, caption=caption, kind=kind, status=status,
        restrictions=restrictions, note=note)

BYSA4, BYSA3, BYSA2 = "https://creativecommons.org/licenses/by-sa/4.0/", "https://creativecommons.org/licenses/by-sa/3.0/", "https://creativecommons.org/licenses/by-sa/2.0/"
BY3, BY25, BY2 = "https://creativecommons.org/licenses/by/3.0/", "https://creativecommons.org/licenses/by/2.5/", "https://creativecommons.org/licenses/by/2.0/"
CC0 = "https://creativecommons.org/publicdomain/zero/1.0/"
PD = "https://commons.wikimedia.org/wiki/Commons:Licensing#Material_in_the_public_domain"

IMAGES = [
 _img("The Tel Dan Stele at the Israel Museum", "4/40/JRSLM_300116_Tel_Dan_Stele_01.jpg", 1455, 1408, "Oren Rozen", "CC BY-SA 4.0", BYSA4, "tel-dan-stele",
      "Broken dark basalt slab carved with lines of Aramaic letters", "The Tel Dan Stele on display at the Israel Museum, Jerusalem."),
 _img("The Tel Dan Stele (side view)", "6/64/JRSM_170217_Tel_Dan_Stele.jpg", 2800, 1867, "Oren Rozen", "CC BY-SA 4.0", BYSA4, "tel-dan-stele",
      "The Tel Dan Stele fragment displayed in a museum case", "The stele on temporary display at the Bible Lands Museum, Jerusalem."),
 _img("The Merneptah Stele in the Egyptian Museum", "b/b8/Merneptah_Stele_2022_02.jpg", 3024, 4032, "Onceinawhile", "CC BY-SA 4.0", BYSA4, "merneptah-stele",
      "Tall dark granite stele with a rounded top standing in a museum gallery", "The Merneptah Stele at the Egyptian Museum, Cairo (2022). The mention of Israel is near the bottom of the text."),
 _img("The Mesha Stele (Louvre AO 5066)", "1/15/Mesha_stele_%28Louvre%2C_AO_5066%29.jpg", 2112, 2816, "Tangopaso", "Public domain", PD, "mesha-stele",
      "Black basalt stele with a rounded top covered in lines of Moabite script", "The Mesha Stele, about 840 BC, in the Louvre, Paris. It was broken after its discovery and pieced back together."),
 _img("Mesha Stele detail showing the name YHWH", "6/6a/Mesha_stele_%28Louvre%2C_AO_5066%29_-_details_with_the_word_JHWH.jpg", 2816, 2112, "Tangopaso", "Public domain", PD, "mesha-stele",
      "Close-up of carved letters on the Mesha Stele", "Detail of the lines that name Israel's God, YHWH."),
 _img("The Pilate Stone", "a/af/Pontius_Pilate_Inscription.JPG", 3888, 2592, "BRBurton", "CC0", CC0, "pontius-pilate-stone",
      "Limestone block with a worn Latin inscription", "The Pilate Stone at the Israel Museum, Jerusalem."),
 _img("Replica of the Pilate Stone at Caesarea", "4/40/Pilate_Stone_at_Caserea%2C_Israel._-_panoramio.jpg", 1052, 1561, "Pastor Sam", "CC BY 3.0", BY3, "pontius-pilate-stone",
      "Replica of the Pilate inscription standing outdoors at Caesarea", "A replica stands at Caesarea Maritima, where the original was found."),
 _img("The Great Isaiah Scroll, Isaiah 53", "b/b2/Great_Isaiah_Scroll_Ch53.jpg", 2040, 2319, "Ardon Bar Hama (photograph of an ancient manuscript)", "Public domain", PD, "dead-sea-scrolls",
      "Columns of ancient Hebrew handwriting on aged parchment", "The Great Isaiah Scroll, showing the passage now numbered Isaiah 53.", note="Public domain as a faithful photographic reproduction of a 2D ancient work (PD-Art)."),
 _img("Qumran caves and Wadi Qumran", "8/89/PikiWiki_Israel_28412_Vadi_Qumran_and_Qumran_caves.JPG", 4608, 3456, "Dr. Avishai Teicher", "CC BY 2.5", BY25, "dead-sea-scrolls",
      "Pale desert cliffs and ravines with cave openings near the Dead Sea", "The caves at Qumran, where the Dead Sea Scrolls were found between 1947 and 1956."),
 _img("The Cyrus Cylinder in the British Museum", "7/76/Cyrus_Cylinder%2C_Babylon%2C_Iraq%2C_mid_500s_BC%2C_cuneiform_on_clay_-_British_Museum_-_DSC01316.jpg", 4321, 2195, "Daderot", "CC0", CC0, "cyrus-cylinder",
      "Barrel-shaped clay cylinder covered in cuneiform writing", "The Cyrus Cylinder, British Museum, London."),
 _img("The Cyrus Cylinder (close view)", "3/35/Cyrus_Cylinder.jpg", 3888, 2592, "Mike Peel (www.mikepeel.net)", "CC BY-SA 4.0", BYSA4, "cyrus-cylinder",
      "Close view of the cuneiform text on the Cyrus Cylinder", "Close view of the cuneiform text."),
 _img("Inside Hezekiah's Tunnel", "1/19/Hezekiah%27s_Tunnel_enlightened.jpg", 3648, 2432, "Davidbena", "CC BY-SA 4.0", BYSA4, "hezekiahs-tunnel",
      "Narrow tunnel cut through rock with water flowing along the floor", "Water still flows through Hezekiah's Tunnel in the City of David."),
 _img("Replica of the Siloam Inscription", "a/af/Siloam_Inscription_2.jpg", 2777, 1335, "Wikikati", "Public domain", PD, "hezekiahs-tunnel",
      "Stone panel with six lines of ancient Hebrew script", "A replica of the Siloam Inscription. The original is in the Istanbul Archaeology Museums."),
 _img("The Siloam Pool excavation", "1/1c/PikiWiki_Israel_71717_the_siloam_pool.jpg", 2680, 1973, "Felix Bonfil", "Public domain", PD, "pool-of-siloam",
      "Excavated stone steps descending toward a pool area", "Excavated steps of the Second Temple-period Pool of Siloam."),
 _img("The Pool of Bethesda", "0/07/Jerusalem_Bethesda_BW_1.JPG", 2592, 3872, "Berthold Werner", "Public domain", PD, "pool-of-bethesda",
      "Deep excavated ruins with stone arches beside St. Anne's Church", "Excavated remains at the Pool of Bethesda, Jerusalem."),
 _img("Bethesda Pool ruins", "4/4f/Bethesda_Pool_ruins_2265_%28516907989%29.jpg", 3264, 2448, "James Emery", "CC BY 2.0", BY2, "pool-of-bethesda",
      "Stone ruins and arches in an excavated area", "Later Roman and Byzantine structures built over the pools."),
 _img("The Taylor Prism (Sennacherib's annals)", "d/de/Taylor_Prism-1.jpg", 1060, 2208, "David Castor", "Public domain", PD, "sennacheribs-prism",
      "Six-sided clay prism covered in cuneiform", "The Taylor Prism in the British Museum records Sennacherib's campaign against Judah."),
 _img("Sennacherib's Prism in the Israel Museum", "7/72/Sennacherib%27s_Prism_in_the_Israel_Museum_%282%29.JPG", 2487, 4449, "Hanay", "CC BY-SA 3.0", BYSA3, "sennacheribs-prism",
      "Tall clay prism with dense cuneiform text in a museum case", "Another copy of Sennacherib's annals, in the Israel Museum."),
 _img("The Lachish Reliefs", "8/8a/Lachish_Relief%2C_British_Museum.jpg", 3708, 2413, "Mike Peel (www.mikepeel.net)", "CC BY-SA 4.0", BYSA4, "sennacheribs-prism",
      "Carved stone wall panel showing soldiers attacking a city", "Part of the Lachish Reliefs from Sennacherib's palace, British Museum."),
 _img("Lachish Reliefs detail", "c/c2/Lachish_Relief%2C_British_Museum_4.jpg", 3888, 2592, "Mike Peel (www.mikepeel.net)", "CC BY-SA 4.0", BYSA4, "sennacheribs-prism",
      "Detail of an Assyrian relief showing captives leaving a city", "Captives leave the city of Lachish, 701 BC."),
 _img("The Ketef Hinnom silver scrolls", "a/a4/Ketef_hinom_scrolls.JPG", 3538, 2475, "Bachrach44", "CC BY-SA 3.0", BYSA3, "ketef-hinnom-scrolls",
      "Two small unrolled strips of silver displayed in a museum case", "The two silver scrolls as displayed in the Israel Museum."),
 _img("Ketef Hinnom burial caves", "d/d1/Ketef_Hinnom_01.jpg", 4608, 3456, "McKaby", "CC BY-SA 4.0", BYSA4, "ketef-hinnom-scrolls",
      "Rock-cut burial chambers beside a path in Jerusalem", "The burial caves at Ketef Hinnom, Jerusalem, where the scrolls were found."),
 _img("The Caiaphas Ossuary", "3/3d/Kayafa%27s_Ossuary_1.JPG", 3888, 2592, "BRBurton", "CC0", CC0, "caiaphas-ossuary",
      "Ornately carved limestone box with rosette patterns", "The ossuary inscribed \"Joseph son of Caiaphas,\" Israel Museum."),
 _img("The Gallio Inscription at Delphi", "1/1f/Delphes_Gallion.jpg", 953, 1007, "Gérard", "CC BY-SA 4.0", BYSA4, "gallio-inscription",
      "Fragment of a Greek stone inscription", "A fragment naming Gallio, Delphi Archaeological Museum."),
 _img("The Durupınar formation", "1/1a/The_Structure_Claimed_to_be_the_Noah%27s_Ark_near_the_Mount_Ararat_in_Turkey.jpg", 1024, 768, "Mfikretyilmaz", "CC BY 3.0", BY3, "noahs-ark-discovery",
      "Long boat-shaped mound of earth on a hillside", "The Durupınar formation near Üzengili, Turkey. Its identification as the ark is disputed."),
 _img("Durupınar and the surrounding hills", "8/81/Turecko_Noemova_archa_%2802%29.jpg", 3872, 2592, "Zorka Sojka", "CC BY-SA 4.0", BYSA4, "noahs-ark-discovery",
      "Dry hills and valleys in eastern Turkey", "The landscape around the Durupınar site."),
 _img("Mount Ararat from Khor Virap", "a/a8/Khor_Virap_Monastery_and_Mount_Ararat%2C_Armenia.jpg", 3504, 2334, "Andrew Behesnilian", "CC BY-SA 3.0", BYSA3, "place:ararat",
      "Snow-capped Mount Ararat rising above clouds behind a monastery", "Mount Ararat seen from Khor Virap, Armenia. Genesis says the ark rested on \"the mountains of Ararat,\" a wider region."),
 _img("The Mashki Gate, Nineveh", "2/27/Nineveh_-_Mashki_Gate.jpg", 5405, 3696, "Omar Siddeeq Yousif", "CC BY-SA 4.0", BYSA4, "place:nineveh",
      "Reconstructed mud-brick city gate with towers", "The Mashki Gate of ancient Nineveh (Mosul, Iraq), as reconstructed in modern times."),
 _img("The Ishtar Gate of Babylon in Berlin", "e/e3/Ishtar_Gate_at_Berlin_Museum.jpg", 1024, 768, "Rictor Norton", "CC BY 2.0", BY2, "place:babylon",
      "Blue glazed-brick gate decorated with animals", "The Ishtar Gate from Nebuchadnezzar's Babylon, rebuilt in the Pergamon Museum, Berlin, from original bricks."),
 _img("Tell es-Sultan, ancient Jericho", "f/fe/Tell_es-Sultan%2C_Jericho%2C_Palestine2.jpg", 3810, 2592, "Diego Delso", "CC BY-SA 3.0", BYSA3, "place:jericho",
      "Excavation trenches on an ancient mound with palm trees beyond", "Excavations at Tell es-Sultan, the site of ancient Jericho."),
 _img("The synagogue at Capernaum", "0/0b/Kafarnaum_BW_7.JPG", 3620, 2398, "Berthold Werner", "Public domain", PD, "place:capernaum",
      "White limestone columns of an ancient synagogue", "The later limestone synagogue at Capernaum, built over earlier foundations from Jesus' time."),
 _img("Ancient synagogue ruins at Korazim (Chorazin)", "c/c6/9.17_%D7%9B%D7%95%D7%A8%D7%96%D7%99%D7%9D-5.jpg", 4854, 3236, "Liorca", "CC BY-SA 4.0", BYSA4, "news:chorazin-herodian-lamp",
      "Black basalt ruins with a standing column stump and green trees under a blue sky", "Basalt ruins of the later synagogue at Korazim National Park, the site of ancient Chorazin (photographed 2017).",
      note="Wiki Loves Monuments Israel 2017; license CC BY-SA 4.0 read from the Commons file page API on 2026-12-10."),
 _img("Papyrus 21 (P.Oxy. 1227), Gospel of Matthew", "0/0c/Papyrus_21_verso.jpg", 1662, 817, "Unknown scribe (3rd century); photo public domain", "Public domain", PD, "news:oxyrhynchus-new-testament-papyri",
      "A brown, fragmentary papyrus sheet covered in faded Greek handwriting", "Papyrus 21 (P.Oxy. 1227), a 3rd-century fragment of Matthew 12 from Oxyrhynchus, published long ago; not one of the newly identified papyri.",
      note="Muhlenberg College, Theol. Pap. 3. Public domain per the Commons file page, checked 2026-12-10."),
 # Self-hosted (Commons was unreachable from the build environment on 2026-12-06). License CC0 confirmed on the Commons file page by TW (screenshot), 2026-12-06.
 dict(title="Tel Hazor, the citadel area (2013)", source_url="https://commons.wikimedia.org/wiki/File:Tel_Hazor_2013_Citadel.JPG",
      file_url="https://upversebible.com/img/news/hazor-citadel-1920.jpg", thumb="https://upversebible.com/img/news/hazor-citadel-{w}.jpg", width=1920, height=1440,
      creator="Qasinka", holder="Qasinka", license="CC0", license_url=CC0, attribution="Photo: Qasinka (CC0)",
      commercial=True, modifications="Resized and recompressed for the web", verified="2026-12-06", subject="news:hazor-after-assyrian-conquest",
      local="/img/news/hazor-citadel-1920.jpg", alt="Low stone walls of excavated ruins on a mound, with green hills under a partly cloudy sky beyond",
      caption="The citadel area at Tel Hazor in the Upper Galilee, photographed in 2013. The new study dates the citadel to the Babylonian or Persian period.",
      kind="photo", status="approved", restrictions="", note="CC0 1.0 Universal Public Domain Dedication by the author (own work, taken 9 February 2013; original 3968x2976). Details confirmed from the Commons file page by TW on 2026-12-06."),
]
# Records checked and NOT approved (kept for the record).
REJECTED_IMAGES = [
 ("Ketef Hinnom KH2 Scroll.jpg", "Source and author unclear on Commons; not used."),
 ("Pool of Siloam PA180081.JPG", "Shows a nearby rock cavern, not the pool; not used."),
 ("Psalm 23 Dead Sea Scrolls.jpg (and similar CC0 uploads)", "Uploader's right to release the photos is unclear; not used."),
]
for _i in IMAGES: assert _i["license"] in ("Public domain", "CC0", "CC BY 2.0", "CC BY 2.5", "CC BY 3.0", "CC BY-SA 2.0", "CC BY-SA 3.0", "CC BY-SA 4.0"), _i["title"]
