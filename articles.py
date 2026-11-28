# Knowledge Center content.
# "published": True  -> built into site/ and linked.
# "published": False -> built into drafts/ (noindex) until the family reviews it.
# Each section is (heading, [paragraphs]). "ours" is the practice's own view, shown separately from classical sources.

A = []

def art(slug, cat, title, desc, answer, sections, sources, service, ours="", needs="", published=False):
    A.append(dict(slug=slug, cat=cat, title=title, desc=desc, answer=answer, sections=sections, sources=sources,
                  service=service, ours=ours, needs=needs, published=published))

PK, KR, KC, RM = "Practical Kabbalah", "Kabbalah and Relationships", "Kabbalistic Concepts", "Readings and Methods"

# Month one
art("what-is-practical-kabbalah", PK, "What Is Practical Kabbalah?",
 "A grounded introduction to Practical Kabbalah, its traditional context, and the caution surrounding it.",
 "Practical Kabbalah (in Hebrew, kabbalah ma'asit) is the name for the strand of Jewish mystical tradition concerned with action: the use of divine names, prayers, formulas and rituals with the intention of affecting a person or situation.",
 [("The traditional context", ["Kabbalah is a broad body of Jewish mystical thought. Much of it studies how the divine relates to creation, often through the language of the ten sefirot. The practical strand asks what a person may do with that knowledge.",
    "Surviving material ranges from amulets and blessings to larger compilations. Sefer Raziel HaMalakh, printed in Amsterdam in 1701, is a well known example of a work that gathers older material of this kind."]),
  ("A subject approached with caution", ["Practical Kabbalah has long been debated within Judaism. Deuteronomy 18:10 to 11 prohibits forms of sorcery and divination, and rabbinic authorities have drawn different lines around what is permitted. Writings from the school of Rabbi Isaac Luria record serious reservations about practical use of divine names. Many authorities today discourage or reject it.",
    "A reader should know this. Approaches differ between teachers, and no single practitioner speaks for the whole tradition."]),
  ("What it is not", ["It is not a scientifically established method, and it does not provide certainty about the future. It should not replace medical, psychological or legal help."])],
 ["Hebrew Bible, Deuteronomy 18:10 to 11", "Sefer Raziel HaMalakh, first printed Amsterdam, 1701", "Gershom Scholem, Kabbalah, 1974, discussion of practical Kabbalah"],
 "/how-it-works/", "In our practice, work begins with an individual reading. A process is discussed only if we consider it appropriate to the circumstances.", published=True)

art("practical-and-theoretical-kabbalah", PK, "The Difference Between Practical and Theoretical Kabbalah",
 "How theoretical Kabbalah (study and contemplation) differs from Practical Kabbalah (action and ritual).",
 "Theoretical Kabbalah (kabbalah iyunit) seeks to understand. Practical Kabbalah (kabbalah ma'asit) seeks to act. The two share a vocabulary but differ in purpose.",
 [("Theoretical Kabbalah", ["Its subject is the structure of reality as the mystics describe it: the divine, the sefirot, the soul and the meaning of the commandments. Central works include the Zohar, first printed in Mantua and Cremona between 1558 and 1560, and Rabbi Moshe Cordovero's Pardes Rimonim.",
    "Study of this kind may shape how a person prays, behaves and understands relationships, without any attempt to bring about a particular result."]),
  ("Practical Kabbalah", ["The practical strand applies names, formulas and rituals toward a concrete aim, such as protection or healing. It has drawn far more controversy than study has."]),
  ("Why the difference matters to you", ["When someone offers a service in the name of Kabbalah, it is reasonable to ask which ideas come from classical texts and which are the method of that practice. A responsible practitioner answers that question openly."])],
 ["Zohar, first editions Mantua and Cremona, 1558 to 1560", "Rabbi Moshe Cordovero, Pardes Rimonim", "Gershom Scholem, Kabbalah, 1974"],
 "/ethical-approach/", published=True)

art("kabbalah-love-binding-meaning", KR, "Love Binding in Practical Kabbalah: Meaning, Tradition and Practice",
 "What binding means in our practice, what classical sources do and do not say, and the limits that apply.",
 "In our practice, love binding is a spiritual process intended to strengthen attachment between two partners and support long term commitment. It is our practice's method, and it cannot guarantee a result or override free will.",
 [("What the classical sources say about union", ["Jewish sources treat the bond between partners as meaningful. Genesis 2:24 speaks of a man who leaves his parents and cleaves to his wife. The Talmud in Sotah 2a discusses heavenly involvement in matching couples.",
    "These passages speak about union and marriage. They do not describe the love binding service offered today, and we do not present them as proof of it."]),
  ("How the process is approached", ["A reading comes first. It considers compatibility and the circumstances. Where a process is judged appropriate, it includes Kabbalistic remedies and a ritual stage of three weeks, together with guidance. It is initiated by one partner."]),
  ("Questions to ask before any step", ["What exactly will be done? What will it cost? What happens if nothing changes? How is the other person's freedom respected? You are entitled to clear answers before agreeing."])],
 ["Hebrew Bible, Genesis 2:24", "Babylonian Talmud, Sotah 2a"],
 "/kabbalah-love-binding/", "Personal growth and honest communication remain essential. Spiritual work does not replace them.", published=True)

art("love-return-in-kabbalah", KR, "Love Return in Kabbalah",
 "How our practice approaches separation, when repair may be explored, and when it is not advised.",
 "A love return process, as our practice uses the term, aims to reopen communication and reawaken connection after separation. It is considered only after a reading, and some separations should be left as they are.",
 [("Separation in the sources", ["Jewish tradition takes both marriage and its ending seriously. Deuteronomy 24 addresses divorce, and the Talmud in Gittin 90b describes the grief attached to the end of a first marriage. Neither passage describes a ritual for bringing a former partner back."]),
  ("When repair may be explored", ["Where outside pressure, misunderstanding or a period of emotional instability led to the break, and compatibility and connection appear to remain, a further step may be discussed."]),
  ("When it is not the right path", ["Where there is fundamental incompatibility, no remaining connection, a clear refusal of contact, or any history of abuse or fear, pursuing reunion is not advised. A refusal of contact must be respected."])],
 ["Hebrew Bible, Deuteronomy 24", "Babylonian Talmud, Gittin 90b"],
 "/kabbalah-love-return/", "We see restored contact as a beginning. Old patterns need attention if the relationship is to be healthier than before.", published=True)

art("how-a-compatibility-reading-works", RM, "How a Kabbalistic Compatibility Reading Works",
 "The details a compatibility reading uses, what it examines, and how to understand the answer.",
 "Our compatibility reading studies names, dates of birth and mothers' names, together with your account of the relationship, to assess how well two people may communicate and grow together.",
 [("What we ask for", ["The given names of both people, their dates of birth, their mothers' given names, and a short description of the situation. Share details about another person only where you are permitted to do so."]),
  ("What the answer describes", ["We speak of high, medium, low or no compatibility. High points to natural understanding. Medium points to a meaningful bond needing conscious effort. Low points to serious recurring difficulty. No compatibility is a reason to reconsider, not to force the relationship."]),
  ("Limits", ["A reading is an interpretation within a spiritual tradition. It is not a psychological assessment or a scientific measurement. Do not make a major life decision on it alone."])],
 ["Babylonian Talmud, Shabbat 66b, on the use of the mother's name in incantations", "Babylonian Talmud, Berakhot 7b, on the significance of names"],
 "/kabbalah-compatibility-reading/", "The categories above are our practice's way of presenting results. The Talmudic passages show that names carry weight in Jewish tradition; they do not set out this method.", published=True)

# Month two (drafts)
art("ten-sefirot-and-relationships", KC, "The Ten Sefirot and Human Relationships",
 "An introduction to the ten sefirot and how their language is applied to relationships.",
 "The sefirot are ten aspects through which Kabbalah describes divine action. Teachers often use them as a language for qualities that appear in human relationships.",
 [("The ten", ["The term appears in Sefer Yetzirah. Later Kabbalah commonly lists Keter, Chokhmah, Binah, Chesed, Gevurah, Tiferet, Netzach, Hod, Yesod and Malkhut; Daat is counted in some arrangements."]),
  ("A language of balance", ["The passage known as Patach Eliyahu, in the introduction to Tikkunei Zohar, relates sefirot to parts of the human form. Rabbi Moshe Cordovero's Tomer Devorah turns them toward ethical conduct."])],
 ["Sefer Yetzirah, chapter 1", "Tikkunei Zohar, introduction (Patach Eliyahu)", "Rabbi Moshe Cordovero, Tomer Devorah", "Rabbi Joseph Gikatilla, Sha'arei Orah"],
 "/kabbalah-marriage-and-relationship-repair/", needs="Which sefirot the family examines in relationships, how, and with an anonymised illustration.")

art("yesod-desire-and-attraction", KC, "Yesod: Desire, Attraction and Human Nature",
 "The meaning of Yesod and its connection to desire, restraint and human connection.",
 "Yesod, meaning foundation, is the ninth sefirah. Kabbalistic literature associates it with connection, transmission and the covenant, and therefore with the proper direction of desire.",
 [("In the sources", ["Proverbs 10:25 speaks of the righteous as the foundation of the world, a verse Kabbalists connect with Yesod. Patach Eliyahu associates Yesod with the sign of the covenant. It channels what is above it toward Malkhut."]),
  ("Desire and responsibility", ["Because the sources link Yesod with covenant and righteousness, desire is discussed together with restraint and faithfulness."])],
 ["Hebrew Bible, Proverbs 10:25", "Tikkunei Zohar, introduction (Patach Eliyahu)", "Rabbi Joseph Gikatilla, Sha'arei Orah"],
 "/kabbalah-love-binding/", needs="The family's understanding of the link between Yesod, impulse, passion, fear and human bonds, clearly separated from the classical sources.")

art("chesed-and-gevurah", KC, "Chesed and Gevurah: The Balance Between Love and Boundaries",
 "How the sefirot of lovingkindness and restraint illuminate giving and boundaries.",
 "Chesed is lovingkindness and giving. Gevurah is strength and restraint. Kabbalah treats them as qualities that need each other, balanced in Tiferet.",
 [("In the sources", ["Patach Eliyahu pictures Chesed as the right arm and Gevurah as the left, with Tiferet as the body between them."]),
  ("A reflection for couples", ["As an interpretive application: giving without limits can exhaust or overwhelm, and limits without warmth can wound. Healthy relationships ask for both."])],
 ["Tikkunei Zohar, introduction (Patach Eliyahu)", "Rabbi Moshe Cordovero, Pardes Rimonim"],
 "/kabbalah-marriage-and-relationship-repair/", needs="How the family identifies imbalance in a case and what guidance follows.")

art("names-in-kabbalistic-tradition", RM, "The Role of Names in Kabbalistic Tradition",
 "Why names matter in Jewish and Kabbalistic thought.",
 "Jewish tradition treats a name as more than a label. Kabbalah gives close attention to letters, which Sefer Yetzirah presents as building blocks of creation.",
 [("In the sources", ["Berakhot 7b teaches that a name has an influence. Rosh Hashanah 16b mentions a change of name among acts said to affect a harsh decree. Sefer Yetzirah discusses the twenty two Hebrew letters."])],
 ["Babylonian Talmud, Berakhot 7b", "Babylonian Talmud, Rosh Hashanah 16b", "Sefer Yetzirah"],
 "/kabbalah-compatibility-reading/", needs="How the family analyses names, including names that are not Hebrew.")

art("the-mothers-name", RM, "The Significance of the Mother's Name in Kabbalah",
 "Why a mother's name is requested in some traditional practices.",
 "In a number of Jewish practices a person is identified as the child of their mother, and readings in our tradition ask for this detail.",
 [("In the sources", ["In Shabbat 66b, Abaye reports being taught that incantations use the mother's name. Later custom often names a sick person together with their mother in prayer. These sources concern identification in those settings."])],
 ["Babylonian Talmud, Shabbat 66b"],
 "/kabbalah-compatibility-reading/", needs="How the family uses the mother's name in compatibility, and what happens when it is unknown.")

# Month three (drafts)
art("can-kabbalah-bring-back-a-former-partner", KR, "Can Kabbalah Bring Back a Former Partner?",
 "An honest answer about reunion, free will and what a reading can examine.",
 "No one can promise to bring a former partner back. A reading can examine compatibility and circumstances and advise whether any further step is appropriate.",
 [("Free will", ["Maimonides places human choice at the centre of Jewish thought. Another person's decision remains their own."]),
  ("Before you act", ["Respect a clear refusal of contact. Seek support if the separation is affecting your health."])],
 ["Maimonides, Mishneh Torah, Laws of Repentance, chapter 5"],
 "/kabbalah-love-return/", needs="Real examples, with consent, including a case where the family advised against reunion.")

art("marriage-and-commitment", KR, "Marriage and Commitment in Kabbalistic Thought",
 "Marriage as union, covenant and a path of growth.",
 "Kabbalistic literature gives marriage deep spiritual meaning, describing the union of partners with the language of completion.",
 [("In the sources", ["Genesis 2:24 describes cleaving and becoming one flesh. The Zohar, in its discussion of Lech Lecha, speaks of souls paired before birth. Sotah 2a addresses heavenly matching."]),
  ("Growth", ["In our reading of this tradition, marriage invites each person to move beyond individual ego."])],
 ["Hebrew Bible, Genesis 2:24", "Zohar, Lech Lecha", "Babylonian Talmud, Sotah 2a"],
 "/kabbalah-marriage-and-relationship-repair/", needs="Exact Zohar page references checked against your edition, and the family's teaching on commitment.")

art("free-will-in-practical-kabbalah", PK, "Free Will in Practical Kabbalah",
 "How free choice limits what any spiritual process can claim.",
 "Free will is a foundational principle in Jewish thought, and our practice does not claim to override it.",
 [("In the sources", ["Deuteronomy 30:19 calls on a person to choose life. Berakhot 33b teaches that all is in the hands of Heaven except the fear of Heaven. Maimonides discusses free choice in Laws of Repentance, chapter 5."])],
 ["Hebrew Bible, Deuteronomy 30:19", "Babylonian Talmud, Berakhot 33b", "Maimonides, Mishneh Torah, Laws of Repentance, chapter 5"],
 "/ethical-approach/", needs="How the family reconciles a process initiated by one partner with the other partner's free will. Answer this directly.")

art("what-happens-during-a-ritual", PK, "What Happens During a Kabbalistic Ritual?",
 "What a client can expect to be explained before and during a process.",
 "In our practice a binding process includes a ritual stage of three weeks, with remedies and guidance. Its steps should be explained to you before you agree.",
 [("Before agreeing", ["Ask what will be done, what you are asked to do, what it costs, and how you can stop."])],
 ["Add the family's sources here"], "/kabbalah-love-binding/", needs="A factual description of each ritual stage, the client's role, and the sources behind it.")

art("when-repair-is-not-the-right-path", KR, "When Relationship Repair Is Not the Right Path",
 "Situations in which pursuing reunion or repair is not advised.",
 "Repair is not advised where there is abuse or fear, a clear refusal of contact, fundamental incompatibility, or no remaining connection.",
 [("Safety first", ["If you feel unsafe, contact local emergency services or a qualified support organisation. A spiritual process is not a safety plan."]),
  ("Letting go", ["Accepting an ending can be a healthy decision. Counselling and trusted people can help."])],
 ["Practice policy. Add traditional sources the family relies on"], "/ethical-approach/", needs="Confirm this policy and add an anonymised illustration with consent.")
