# Abstracts, as received

`europepmc-2026-12-01.json` holds what the Europe PMC open API returned on 1 December 2026 for each bibliography entry that was cited by a clue and had no reading level: the query sent (a DOI, a PMID or a title), and for a match its title, year, identifiers and abstract. Kept as received and not edited.

`assessment-2026-12-01.json` holds, in the same shape, the abstracts of the eleven works used by the outside assessment kept as `sources/audit/assessment-2026-12-01-seven-claims.md`, retrieved on 1 December 2026 for version 5.23: ten from Europe PMC by the identifier the assessment gives or by author and year, and one, `cleland2005`, from Crossref, because Europe PMC holds no record of it. Each was read against what the assessment says of the work, and the entry in `references.bib` says what the abstract supports and what it does not hold.

A match was adopted for an entry only when its year agreed with the entry's to within one. Entries with no match, or with a match of the wrong year, say so in their annotation in `references.bib`.

The API was reached after page fetches of the same articles had failed behind browser checks and logins. It is `https://www.ebi.ac.uk/europepmc/webservices/rest/`, with `search` for records and `<PMCID>/fullTextXML` for open full texts.
