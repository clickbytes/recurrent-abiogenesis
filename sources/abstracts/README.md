# Abstracts, as received

`europepmc-2026-12-01.json` holds what the Europe PMC open API returned on 1 December 2026 for each bibliography entry that was cited by a clue and had no reading level: the query sent (a DOI, a PMID or a title), and for a match its title, year, identifiers and abstract. Kept as received and not edited.

`assessment-2026-12-01.json` holds, in the same shape, the abstracts of the eleven works used by the outside assessment kept as `sources/audit/assessment-2026-12-01-seven-claims.md`, retrieved on 1 December 2026 for version 5.23: ten from Europe PMC by the identifier the assessment gives or by author and year, and one, `cleland2005`, from Crossref, because Europe PMC holds no record of it. Each was read against what the assessment says of the work, and the entry in `references.bib` says what the abstract supports and what it does not hold.

A match was adopted for an entry only when its year agreed with the entry's to within one. Entries with no match, or with a match of the wrong year, say so in their annotation in `references.bib`.

`clues-2026-12-01.json` holds, in the same shape, what Europe PMC returned on 1 December 2026 for nineteen sources that a clue cites and whose abstract was not yet held, asked for by the DOI or the PMID of the entry: eighteen abstracts and one answer of *no record* (`haas2024`). They were retrieved for version 5.24, in which every clue was compared with the text held of its sources (D-0032), and each clue says under `Against the source` which of them it was compared with. Twenty-three further cited entries carry neither identifier and were not asked for.

`q027-2026-12-01.json` holds seven abstracts retrieved from Europe PMC on 1 December 2026 for version 5.25: earlier reports of RNA made on RNA by a polymerase that copies DNA, each named in the reference list of `rnatemplated2025` and asked for by its PMID or, for two, by author and year. Q-027 says what each set of authors concluded, in their words.

`corrections-2026-12-01.json` holds abstracts retrieved to settle a comparison that was made against the wrong text. In version 5.26 it holds one: the abstract of the paper in Cell under `hou2024`, whose entry had recorded a preprint's title and DOI. The preprint's abstract stays where it was received, in `europepmc-2026-12-01.json`, under the same key.

`doi-titles-2026-12-01.json` holds, for the 29 entries whose title was set in version 5.27, the record Europe PMC returned for the entry's DOI on 1 December 2026: title, authors, journal, year and PMID, as received. The DOIs were asked for fifteen at a time, joined by OR. No abstract is in it.

`stage1-2026-12-01.json` holds three abstracts retrieved on 1 December 2026 for the corrections of version 5.31: `krupovic2019` and `gutekunst2018`, both closed, so their abstracts are all that can be read of them here; and `schuster1994`, whose entry carried no identifier, which is why version 5.24 could not compare clue 12.3 with it.

`register-2026-12-01.json` holds the twelve abstracts retrieved on 1 December 2026 for the marking of the register in version 5.33: `bergner2021`, `cervera2016`, `lancaster2010`, `lezzhov2022`, `lezzhov2025`, `moody1994`, `munishkin1991`, `roth2014`, `webb2009`, `weinberg2015`, `wettich2001` and `zetabetaviroid2026`. Each record carries the query, the title, authors, journal, year, DOI, PMID and PMCID that Europe PMC returned, whether it is open access, and the abstract as received; the year of every one agrees with the entry in the bibliography. A thirteenth, `salehiashtiani2006`, returned no record under its title.

`numbers-2026-12-01.json` holds the record Europe PMC returned on 1 December 2026 for Endo et al. 2025 (DOI 10.1111/1462-2920.70164, open access, PMC12324905), with its abstract as received, and under `extracts_from_the_open_full_text` four passages of its full text with the markup removed and the white space made single: the dilution and spike-in method, Table 1 of the half-lives, the cell-free count of the euphotic zone and the recovery. The abstract does not hold any of the figures; the passages are not the record as received and say so. They were retrieved to compare Sections 9.1 and 25.2 with the source the audit named for their figures.

`q027-second-2026-12-01.json` holds, for the second pass of Q-027 (version 5.40), the records Europe PMC returned on 1 December 2026 for PMID 23541653 and 30224735, with their abstracts as received, and under `dsrna_query` the 26 records of the query of version 5.25 on double-stranded RNA as a by-product of in vitro transcription, with the query, the date and the hit count. Three of the 26 are preprints of papers that are also in the list.

`q042-2026-12-01.json` holds the six queries of the first pass of Q-042 (version 5.41), run on 1 December 2026, with their hit counts and the six records they returned, abstracts as received. Two of the six are known by title only and were not read.

`doi-check-2026-12-01.json` holds, for 157 of the 166 DOIs of `references.bib`, the title, year, journal, authors and PMID that Europe PMC returned on 1 December 2026, as received (version 5.43). The validator compares every entry with it, offline. The nine DOIs it does not hold are `cleland2005`, `griesemer2000`, `haas2024`, `haasdata2023`, `ictvmsl2025`, `karl1989`, `kawakubo2025` and `pdg2024`, which Europe PMC did not answer, and the entries added since.

`outside-chat-2026-12-01.json` holds the queries of the verification of the outside conversation of 1 December 2026 (version 5.48) and every record Europe PMC returned for them, abstracts as received. Several records are unrelated to the question and are kept because they are what the query returned.

`d5-2026-12-01.json` holds the seven queries of version 5.54, looking for the papers behind the closed cases of Supplement D.5 that cite nothing, and the records Europe PMC returned for them, abstracts as received. The papers are candidates found by search, not sources named by D.5.

`identifiers-2026-12-01.json` holds the Crossref matches of version 5.57 for the cited entries that had no DOI (the three exact and the misses, with the nearest records) and the abstracts read for four of the nine entries that gained one, as received.

`hdv-2026-12-01.json` holds the four queries of version 5.58, looking for the papers behind the first HDV row of Supplement D.5, and the records Europe PMC returned for them, abstracts as received. The papers are candidates found by search, not sources named by D.5.

**A route for open full texts, found in version 5.71.** The Europe PMC endpoint `.../rest/PMCID/fullTextXML` returned HTTP 500 for PMC11908502 on 1 December 2026, twice; NCBI E-utilities returned the same article at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=PMCID&rettype=xml`. Try it before declaring an open full text out of reach.

**A fourth route for abstracts, found in version 5.82.** For journals Europe PMC does not index, the Semantic Scholar Graph API (`https://api.semanticscholar.org/graph/v1/paper/DOI:...?fields=title,abstract,year`) returned an abstract that Europe PMC, Crossref and OpenAlex did not hold (`sherwoodlollar2021`). For two other articles of the same publisher it answered that the abstract is withheld. `three-elsevier-2026-12-01.json` keeps the answers of both services.

The API was reached after page fetches of the same articles had failed behind browser checks and logins. It is `https://www.ebi.ac.uk/europepmc/webservices/rest/`, with `search` for records and `<PMCID>/fullTextXML` for open full texts.

`q035-2026-12-02.json` holds the five queries of the literature pass of Q-035 (version 5.151), fixed before any was run and sent on 2 December 2026, with the number of records each finds and the first twelve records of each as received: 53 different records, abstracts included where Europe PMC holds one. Several are unrelated to the question and are kept because they are what the query returned. Four abstracts were read whole and are quoted in Q-035.

`miller1995-2026-12-02.json` holds the record Europe PMC returned on 2 December 2026 for Miller, Ingmer and Cohen 1995 (PMID 7665462, PMC177259), with its abstract as received (version 5.151.1). The entry had been held as a search extract since version 4.2.

`q044-2026-12-02.json` holds the five queries of the literature pass of Q-044, fixed and committed in version 5.152 before any was sent, with the number of records each finds and the first 25 of each as received on 2 December 2026: 83 different records, restricted to journals. Twenty-eight abstracts were read whole for version 5.153; sixteen are quoted in Q-044.

`parks2018-2026-12-02.json` holds the two records Europe PMC returned on 2 December 2026 for the paper that introduced the Genome Taxonomy Database, the journal article and its preprint, with their abstracts as received (version 5.154, question Q-037).

`q033-2026-12-02.json` and `q033-cited-2026-12-02.json` hold the two runs of the literature pass of Q-033 (version 5.158) on 2 December 2026: five queries fixed before any was run, the first 15 records of each as received; and four of the same queries sent again with the records ordered by citations, after the first run had returned mostly the newest records. 114 different records between them. Seven abstracts were read whole and are quoted in Q-033.

`q034-2026-12-02.json` and `q034-jeon-2026-12-02.json` hold the two fetches of the literature pass of Q-034 (version 5.159) on 2 December 2026. The first is five queries fixed before any was run, each sent twice, in the service's own order and ordered by citations, the first 12 records of each as received: 101 different records. The second was added after the first had been seen: the papers of one author on bacteria living in an amoeba, oldest first, 22 records. Twenty-two abstracts were read and are quoted in Q-034.

`q048-2026-12-02.json` and `q048-second-2026-12-02.json` hold the two fetches of the census of Q-048 (version 5.161) on 2 December 2026. The first is the fifteen queries fixed in version 5.160, each in the service's own order and ordered by citations, the first 10 records of each: 265 different records. The second was added after the first had been read: eight queries confined to titles and abstracts, ordered by citations, the first 8 records of each. Twenty-five abstracts are quoted in Q-048.

`q032-2026-12-02.json` holds the fetch of the literature pass of Q-032 (version 5.171) on 2 December 2026: six queries confined to abstracts, fixed before any was run, in the service's own order, the first 10 records of each as received; 14 records. The order by citations was not run, since each query returned fewer than ten. The first attempt stopped after repeated errors of the service in its second order and wrote nothing.

`q014-2026-12-02.json` holds the fetch of the literature pass of Q-014 (version 5.172) on 2 December 2026: six queries confined to abstracts, fixed before any was run, each in the service's own order and ordered by citations, the first 10 records of each as received; 31 different records. Nine abstracts are quoted in Q-014.

`q042-2026-12-02.json` holds the second search of Q-042 (version 5.175) on 2 December 2026: six queries confined to abstracts, fixed before any was run, each in the service's own order and ordered by citations, the first 10 records of each as received; 7 different records.

`hal-vaitilingom2012-2026-12-03.json` holds the abstract of `vaitilingom2012` (version 5.203), which Europe PMC, OpenAlex, Semantic Scholar and Crossref do not give. It was reached by a reading agent on 3 December 2026 in the open archive HAL, at `https://hal.science/hal-00717698`, which OpenAlex lists as a place of the article, and is the abstract field of that page as given (the page: 102,128 bytes, SHA-256 `e7dccffb6860a4634bf0819d4edbb4fae64780e1f7e5a60ad8ce64048c09a27c`). The page has lost the signs of the exponents in the counts of cells. The archive holds no file of the full text.

`q037-volvereviria-2026-12-03.json` holds the search of task T-0002 (version 5.203) on 3 December 2026, on where the virus group that the committee made a realm of in 2026, Volvereviria, came from: eight queries over all fields, fixed in a script before any was run, in the service's own order, the first 25 records of each as received; 67 different records. The first seven are the queries a reading agent had run earlier that day, and each returned the count it had reported. Two abstracts are quoted in Q-037.

`sage2011-2026-12-03.json` holds the abstract of `sage2011` (version 5.203), which no file here held and whose entry stated no reading level. It is the abstract field of the record Europe PMC returned to a reading agent on 3 December 2026 for the DOI of the entry (the answer: 5,325 bytes, SHA-256 `e9e8cc26d9f43b4395fa54081848ead403b31057a461a45c79b6135323cd5560`), with the markup taken out. The service writes the subscript of C4 in brackets.
