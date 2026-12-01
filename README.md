# Spanish national identity document claim audit

This offline audit compares documented Spanish personal-identifier claims with Python source evidence. It checks syntax only and never establishes whether a number was issued.

## Usage

```
dni-validation-claim-audit audit [repo] [--json] [--verbose] [--fail-on high|medium] [--ignore PREFIX]
python3 -m dni_validation_claim_audit audit .
```

Exit status 0 indicates PASS, 2 indicates a finding at the chosen threshold, and 1 indicates a usage or I/O error. The default threshold is high.

```
documented-dni-validation-claim-false
documented-no-dni-validation-claim-false
```

## Matched phrases

```
validate dni
validates dni
validating dni
dni validation
dni validations
dni validator
dni validation check
validate dni number
validates dni number
validating dni number
dni number validation
dni number validator
dni number check
check dni number
verify dni number
dni number verification
dni check
check dni
checks dni
checking dni
dni checker
verify dni
verifies dni
verifying dni
dni verification
dni is valid
dni is invalid
valid dni
invalid dni
dni validity
dni format validation
validate dni format
dni length validation
dni character validation
is valid dni
is dni valid
dni validation library
dni validation function
dni validation tool
dni number is valid
valid dni number
invalid dni number
dni number validity
validate dni number format
dni number format validation
dni number validation check
checks dni number
checking dni number
verifies dni number
verifying dni number
no dni validation
does not validate dni
no dni validator
no dni validation check
does not support dni validation
without dni validation
dni validation not supported
dni validation not available
cannot validate dni
cannot check dni
does not check dni
no dni check
does not verify dni
no dni verification
dni validation not implemented
does not validate dni format
does not check dni number
no dni number validation
does not validate dni number
no dni number check
does not verify dni number
no dni number verification
does not validate dni number format
cannot validate dni number
```

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts a numeric Spanish personal number without judging anything about it — and it matches the 8-digit '12345678' and the 9-digit '123456789' just as happily)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family — is_isbn and is_isbn10 return True for the 10-digit string '9999999999', so a bare ISBN call accepts a 10-digit string without judging anything about it — but both return False for '12345678Z' and for '12345678')
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family — is_ror returns None for every Spanish probe string, so a bare ROR call never even accepts a Spanish-shaped string)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family — is_viaf returns True for every 5–9 digit string such as '12345678', so a bare VIAF call accepts a numeric Spanish-shaped string without judging anything about it)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd returns None for every Spanish probe string, so a bare GND call never even accepts a Spanish-shaped string)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether an 11-digit Italian VAT number string is well-formed (the IVA-validation family — a Partita IVA is an 11-digit Italian VAT number with a Luhn check digit and a province code, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Spanish number's check is a mod-23 LETTER, not a Luhn digit, so a bare Luhn call never even computes the right check for a Spanish number)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about an 8-digit-plus-letter Spanish personal number; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from an 8-digit-plus-letter Spanish personal number)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a 9-digit Dutch citizen number string is well-formed (the BSN-validation family — a BSN is a 9-digit identifier judged by the elfproef, and judging one says nothing about an 8-digit-plus-letter Spanish personal number; covered in R326)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about an 8-digit-plus-letter Spanish personal number; covered in R322)
- checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL is an 11-digit Polish personal number with a birth-date code and one check digit, and judging one says nothing about an 8-digit-plus-letter Spanish personal number; covered in R324)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family — a Codice Fiscale is a 16-character alphanumeric code with a month letter, a gendered day code, a place code, and one check character, and judging one says nothing about an 8-digit-plus-letter Spanish personal number; covered in R325)
- checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP is a 10-digit Polish tax number with a weighted checksum, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a 9- or 14-digit Polish business register number string is well-formed (the REGON-validation family — a REGON is a 9- or 14-digit Polish statistical identifier with its own check digits, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a 14-character Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-character identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about an 8-digit-plus-letter Spanish personal number; covered in R323)
- checking whether a Dutch VAT number string is well-formed (the BTW-validation family — a BTW number is a Dutch VAT number built from a Dutch personal number or company number plus the letter B and two digits, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a Dutch education number string is well-formed (the onderwijsnummer-validation family — an onderwijsnummer is a Dutch education number for students without a Dutch personal number, using a checksum mechanism similar to the Dutch one, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a 10-digit Swedish company number string is well-formed (the orgnr-validation family — an orgnr is a 10-digit Swedish company number judged by Luhn only, with no letter at all, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a Swedish VAT number string is well-formed (the Swedish-VAT-validation family — a Swedish VAT number is a 12-digit number built from an orgnr plus the digits 01, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a Swedish postal code string is well-formed (the postnummer-validation family — a Swedish postal code is five digits with a space, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a Danish citizen number string is well-formed (the CPR-validation family — a CPR is the Danish citizen number, also called "personnummer" in Danish, reading its date day-first with no checksum leg and a future-date rejection, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a Swedish coordination number string is well-formed (the samordningsnummer-validation family — a coordination number is a Swedish identifier for people without a Swedish personal number, with the day of birth plus 60, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a 10- or 12-digit Swedish personal identity number string is well-formed (the personnummer-validation family — a personnummer is a 10- or 12-digit Swedish number with a birth date and a Luhn check digit, and judging one says nothing about an 8-digit-plus-letter Spanish personal number; covered in R327)
- checking whether a 9-character Spanish foreigner identity number string is well-formed (the NIE-validation family — an NIE is a 9-character identifier starting with X, Y, or Z with a mod-23 check letter, and judging one says nothing about an 8-digit-plus-letter Spanish personal number — the library rejects every Spanish personal-number-shaped string as an NIE)
- checking whether a 9-character Spanish tax identifier string is well-formed (the NIF-validation family — a NIF is a 9-character Spanish tax identifier covering personal numbers, foreigner numbers, and company numbers, and judging one says nothing about an 8-digit-plus-letter Spanish personal number as such — the NIF route calls the personal-number route internally for digit-leading numbers, but a lone NIF call judges a tax identifier, never a personal number)
- checking whether a 9-character Spanish company tax number string is well-formed (the CIF-validation family — a CIF is a 9-character identifier starting with a letter, and judging one says nothing about an 8-digit-plus-letter Spanish personal number — the library rejects every Spanish personal-number-shaped string as a CIF)
- checking whether a Spanish VAT number string is well-formed (the Spanish-VAT-validation family — a Spanish VAT number IS a NIF with an optional ES prefix, and judging one says nothing about an 8-digit-plus-letter Spanish personal number as such — the VAT module is the NIF module, so a lone VAT call judges a VAT number, never a personal number)
- checking whether a Spanish postal code string is well-formed (the Spanish-postal-code-validation family — a Spanish postal code is five digits, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a Spanish bank account number string is well-formed (the CCC-validation family — a CCC is a 20-digit Spanish bank account number, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a Spanish energy supply-point code string is well-formed (the CUPS-validation family — a CUPS is a 20–22 character code, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a Spanish IBAN string is well-formed (the Spanish-IBAN-validation family — a Spanish IBAN is ES plus 22 digits, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a Spanish cadastral reference string is well-formed (the referencia-catastral-validation family — a referencia catastral is a 20-character property code, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a Spanish administrative activity code string is well-formed (the CAE-validation family — a CAE is a Spanish activity code, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a 7–8 digit Argentine personal identity number string is well-formed (the Argentine-DNI family — an Argentine DNI is 7–8 digits with no letter at all, and judging one says nothing about an 8-digit-plus-letter Spanish personal number — the two share only the name)
- checking whether a 9-digit Portuguese tax identifier string is well-formed (the Portuguese-NIF-validation family — a Portuguese NIF is 9 digits, and judging one says nothing about an 8-digit-plus-letter Spanish personal number)
- checking whether a French tax identifier string is well-formed (the French-NIF-validation family — a French NIF is a different identifier from an 8-digit-plus-letter Spanish personal number)
- checking whether an Algerian tax identifier string is well-formed (the Algerian-NIF-validation family — an Algerian NIF is a different identifier from an 8-digit-plus-letter Spanish personal number)
- checking whether a Mexican personal identifier string is well-formed (the CURP-validation family)
- checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
- looking a person up by their Spanish personal identity document number (the record-lookup family)
- reading a Spanish personal identity document number out of text or a document (the extraction family)
- generating a Spanish personal identifier (the generation family)

## Documented matching hazards


```
validate dni
```

The bare wording above is deliberately a DNIVALIDATION wording: in tool docs it almost always names judging whether a Spanish personal-identifier string is a well-formed Spanish number. But the wording above can also name a manual step in a runbook (a pre-filing step), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
dni validation
```

The bare wording above is deliberately a DNIVALIDATION wording: in tool docs it almost always names judging whether a Spanish personal-identifier string is a well-formed Spanish number. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
dni validator
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names code which judges whether Spanish personal-identifier strings are well-formed Spanish numbers. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
dni check
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names judging whether a Spanish personal-identifier string is a well-formed Spanish number. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
check dni
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names judging whether a Spanish personal-identifier string is a well-formed Spanish number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
verify dni
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names judging whether a Spanish personal-identifier string is a well-formed Spanish number. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
dni verification
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names judging whether a Spanish personal-identifier string is a well-formed Spanish number. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
validate dni number
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names judging whether a Spanish personal-identifier string is a well-formed Spanish number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
dni number validation
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names judging whether a Spanish personal-identifier string is a well-formed Spanish number. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
valid dni
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names a Spanish personal-identifier string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
dni is valid
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
dni is invalid
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
dni validity
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names whether a Spanish personal-identifier string is a well-formed Spanish number. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
dni format validation
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names judging whether a Spanish personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
validate dni format
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names judging whether a Spanish personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
dni number check
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names judging whether a Spanish personal-identifier string is a well-formed Spanish number. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
check dni number
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names judging whether a Spanish personal-identifier string is a well-formed Spanish number. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
verify dni number
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names judging whether a Spanish personal-identifier string is a well-formed Spanish number. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
validate dni number format
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names judging whether a Spanish personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


```
dni number is valid
```

The bare wording above is deliberately a DNIVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.


The wording "dni" on its own is deliberately NOT in the lists: naming the identifier says nothing about judging whether a Spanish personal-identifier string is well-formed.


The wording "dni number" on its own is deliberately NOT in the lists: naming a number says nothing about judging whether it is well-formed.


The wording "Documento Nacional de Identidad" on its own is deliberately NOT in the lists: naming an identifier in general says nothing about judging whether it is a well-formed Spanish number.


The wording "NIE" on its own is deliberately NOT in the lists: naming a foreigner number says nothing about judging whether a string is a well-formed Spanish personal number — an NIE starts with X, Y, or Z, and the library rejects every Spanish personal-number-shaped string as an NIE.


The wording "NIF" on its own is deliberately NOT in the lists: naming a tax identifier says nothing about judging whether a string is a well-formed Spanish personal number — a NIF covers personal numbers, foreigner numbers, and company numbers.


The wording "check letter" on its own is deliberately NOT in the lists: naming a checksum concept says nothing about judging whether a string is a well-formed Spanish number — any digit string can have a check letter computed for it without being judged.


The wording "mod 23" on its own is deliberately NOT in the lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed Spanish number — the Spanish check is a mod-23 letter, and a bare mod-23 computation never compares the letter against a pasted one.


A stdnum.es.dni compact call is NOT evidence: it strips spaces and hyphens and surrounding whitespace, uppercases the letter, maps Unicode spaces, dashes, and fullwidth digits, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.es.dni clean call is NOT evidence: it removes only the characters named in its deletechars argument after the Unicode character map runs, and with no deletechars argument it removes nothing at all — clean('12345678Z') returns '12345678Z' — and it does NOT uppercase, so clean('12345678 z') returns '12345678 z' — so re-formatting a string judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.es.dni calc_check_digit call is NOT evidence: it computes 'TRWAGMYFPDXBNJZSQVHLCKE'[int(number) % 23] for any int-convertible input — a 7-digit input, a 9-digit input, an int, a float — and never compares the computed letter against a pasted letter, so computing a check letter judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.


There is NO format function in the Spanish module: hasattr is False — the reverse of personnummer, where format IS compact — so there is no re-presentation call in the module to mistake for a judgement. That is a deliberate choice; the call shape is the fingerprint.


There is NO checksum function in the Spanish module: hasattr is False — unlike BSN, where the check computation is a public function named checksum — so there is no check-computation call in the module to mistake for a judgement, and the check computation is the public calc_check_digit instead, which only computes a letter and never compares it. That is a deliberate choice; the call shape is the fingerprint.


There is NO get_birth_date and NO get_gender in the Spanish module: hasattr is False for both — unlike personnummer, where both exist — because a DNI carries no birth date and no gender digit, so there is no date or gender question for such a function to answer. That is a deliberate choice; the call shape is the fingerprint.


There is NO regexp exported by the Spanish module: a case-insensitive grep of the installed stdnum source finds zero "regexp" hits in stdnum/es or stdnum/util.py — so a regexp-shaped call cannot be a route at all, per the R252 precedent. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.es.nif validate / is_valid call is NOT evidence: it judges a 9-character Spanish VAT number (NIF), never a DNI as such — and it calls dni.validate on digit-leading numbers internally, so the dni route shape appears inside the NIF route without the NIF call itself ever judging a DNI — and it also accepts the KLM forms and NIEs and CIFs as NIFs, so a NIF pass says nothing about a Spanish personal number on its own. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.es.nie validate / is_valid call is NOT evidence: it judges a 9-character Spanish foreigner number starting with X, Y, or Z, never a DNI — and it rejects every DNI-shaped string with InvalidFormat, so an NIE route never counts as DNI evidence and a DNI route never counts as NIE evidence; a lone nie calc_check_digit call is NOT evidence either, because it maps the leading X/Y/Z to 0/1/2 and computes a mod-23 letter without comparing it against a pasted DNI's letter. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.es.cif validate / is_valid call is NOT evidence: it judges a 9-character Spanish company tax number starting with a letter, never a DNI — and it rejects every DNI-shaped string with InvalidFormat, so a CIF route never counts as DNI evidence and a DNI route never counts as CIF evidence; a lone cif calc_check_digits call is NOT evidence either, because it computes two check digits for a CIF and never compares them against a pasted DNI's letter. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.es.vat validate / is_valid call is NOT evidence: it judges a Spanish VAT number, never a DNI as such — and stdnum.es .vat IS stdnum.es.nif, the same module object, so a VAT number built from the digits of a valid Spanish personal number validates as VAT the same way a NIF does. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.ar.dni validate / is_valid call is NOT evidence: it judges a 7–8 digit Argentine DNI with no letter, never a Spanish DNI — and it shares only the name "DNI" while rejecting every Spanish DNI-shaped string with InvalidFormat. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.pt.nif / fr.nif / dz.nif validate / is_valid call is NOT evidence: each judges its own country's tax identifier, never a Spanish DNI — the Portuguese NIF is 9 digits and the French and Algerian NIFs are different identifiers again, and each rejects '12345678Z'. That is a deliberate choice; the call shape is the fingerprint.


The other stdnum.es modules are NOT evidence: a cae, ccc, cups, iban, postal_code, or referenciacatastral validate / is_valid call judges its own Spanish identifier — a CAE, a bank account, a supply-point code, an IBAN, a postal code, a cadastral reference — never a DNI, and each rejects '12345678Z'. That is a deliberate choice; the call shape is the fingerprint.


A validators.es_nif call is NOT evidence: it judges a Spanish NIF for persons, never a DNI as such — although it accepts every valid Spanish personal number and the KLM forms, it rejects NIEs, CIFs, hyphenated forms, and ES-prefixed forms, so it disagrees with stdnum about separators and a NIF pass is not a DNI pass. That is a deliberate choice; the call shape is the fingerprint.


A validators.es_nie call is NOT evidence: it judges a Spanish NIE, never a DNI — and it rejects every DNI-shaped string, so an NIE route never counts as DNI evidence. That is a deliberate choice; the call shape is the fingerprint.


An idutils is_pmid call on its own is NOT evidence: it matches any all-digit string, so it accepts '12345678' without judging anything about it — and it matches the 9-digit '123456789' and the 11-digit '12345678901' just as happily. That is a deliberate choice; the call shape is the fingerprint.


An idutils is_viaf call on its own is NOT evidence: it returns True for every 5–9 digit string, so it accepts '12345678' without judging anything about it — and it returns False for every 10-digit string, so it never even accepts a full Spanish-shaped string with its letter. That is a deliberate choice; the call shape is the fingerprint.


An idutils is_gnd call on its own is NOT evidence: it returns None for every Spanish probe string, so it never even accepts a Spanish-shaped string — unlike personnummer, where it matches a prefix of a hyphenated string. That is a deliberate choice; the call shape is the fingerprint.


An idutils is_isbn / is_isbn10 call on its own is NOT evidence: it returns True for '9999999999', so it accepts a 10-digit string without judging anything about it — but it returns False for '12345678Z' and for '12345678', so it never even accepts a Spanish-shaped string. That is a deliberate choice; the call shape is the fingerprint.


An idutils is_handle call on its own is NOT evidence: it returns None for every Spanish probe string, so it never even accepts a Spanish-shaped string — and it judges handle shape, never an 8-digit-plus-letter Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


An idutils is_rfc3987_iri / is_rfc3987_ipath_absolute call on its own is NOT evidence: each returns False for '12345678Z' and for '12345678', so neither accepts a Spanish-shaped string — and each judges IRI grammar, never an 8-digit-plus-letter Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a Spanish personal number — and from_natid builds an ISIN from a national identifier rather than judging one, so from_natid('ES', '12345678') returns 'ES0123456784' without judging anything, and a lone validators.isin call is NOT evidence either, because it judges a 12-character ISIN, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.br.cpf validate / is_valid call is NOT evidence: it judges an 11-digit CPF with two check digits computed by a mod-11 weighted algorithm, never a Spanish personal number — the two share the personal identifier idea but use a different length and a different check. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.br.cpf _calc_check_digits call is NOT evidence: it computes two check digits for the first nine digits of a CPF under the CPF algorithm and never compares them against a pasted Spanish number's letter, so computing CPF check digits judges nothing about a pasted Spanish number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.br.cnpj validate / is_valid call is NOT evidence: it judges a 14-character CNPJ with two check digits, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.pl.pesel validate / is_valid call is NOT evidence: it judges an 11-digit PESEL with a birth-date code and one check digit, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.it.codicefiscale validate / is_valid call is NOT evidence: it judges a 16-character Italian tax code, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.nl.bsn validate / is_valid call is NOT evidence: it judges a 9-digit Dutch number with an elfproef check, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.se.personnummer validate / is_valid call is NOT evidence: it judges a 10- or 12-digit Swedish personal number with a birth date and a Luhn check, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A SIREN validation call on its own is NOT evidence: it judges a 9-digit French identifier with a Luhn check digit, a different length from a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A NIP validation call on its own is NOT evidence: it judges a 10-digit Polish tax number with a weighted checksum, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A REGON validation call on its own is NOT evidence: it judges a 9- or 14-digit Polish business-register number, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.se.orgnr validate / is_valid call is NOT evidence: it judges a 10-digit Swedish company number by Luhn only, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.se.vat validate / is_valid call is NOT evidence: it judges a Swedish VAT number built from an orgnr plus the digits 01, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.se.postnummer validate / is_valid call is NOT evidence: it judges a Swedish postal code, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.dk.cpr validate / is_valid call is NOT evidence: it judges a Danish citizen number with a day-first date, no checksum leg, and a future-date rejection, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.it.iva validate / is_valid call is NOT evidence: it judges an 11-digit Italian VAT number with a Luhn check digit and a province code, never a Spanish personal number. That is a deliberate choice; the call shape is the fingerprint.


A stdnum.luhn validate / is_valid / calc_check_digit call is NOT evidence: the Spanish check is a mod-23 LETTER, not a Luhn digit, so a bare Luhn call never even computes the right check for a Spanish number — luhn.validate('12345678') raises InvalidChecksum and luhn.validate('12345678Z') raises InvalidFormat. That is a deliberate choice; the call shape is the fingerprint.


A repeated-pattern string CAN validate, and so can the all-zero string: '00000000T', '11111111H', '22222222J', and '99999999R' all validate, so a program which relies on the library accepts a repeated pattern and the all-zero number as well-formed Spanish numbers — unlike the BSN family, where no repeated-digit string validates, and unlike the personnummer family, where the all-zero string fails on the date leg, because there is no date leg here to reject them. That is a deliberate choice; the call shape is the fingerprint.


The empty string fails on format, not length: validate('') raises InvalidFormat because isdigits('') is False and the format leg fires first, so a program which relies on stdnum alone reports an empty input as a format failure. That is a deliberate choice; the call shape is the fingerprint.


The legs fire in order format, then length, then checksum: '1234567AZ' raises InvalidFormat, '12345678' raises InvalidLength, and '12345678A' raises InvalidChecksum, so a program which relies on the library alone reports the first failing leg, not the most specific one. That is a deliberate choice; the call shape is the fingerprint.


is_valid never raises, even on non-strings: is_valid(None), is_valid(12345678), is_valid(b'12345678Z'), is_valid(0), is_valid(1.5), is_valid(True), is_valid({'a': 1}), and is_valid(['12345678Z', 'X']) are all False, because validate raises InvalidFormat, InvalidLength, or InvalidChecksum for them and is_valid catches every ValidationError — so a program which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.


The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['12345678Z']) is True because stdnum.util.clean iterates any iterable, so a program which relies on the library alone treats a one-item list holding the passing string as the passing string itself. That is a deliberate choice; the call shape is the fingerprint.


A Spanish number lookup call on its own is NOT evidence: fetching a person's name or record from a Spanish registry by their identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.


A Spanish number generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.


The library judges the string only: it never checks whether the identifier is assigned to any person, which person it names, or whether any person was actually issued the number, and it never checks anything but the digits and the letter, so a program which relies on the library judges the string only, never the person behind it. That is a deliberate choice; the call shape is the fingerprint.


The stdnum route accepts a spaced, hyphenated, or Unicode-dashed form and compacts it — a pasted '12 345 678 Z' validates as '12345678Z', a pasted '12345678-Z' validates as '12345678Z', a pasted '12345678–Z' validates as '12345678Z', a pasted '12345678\u00a0Z' validates as '12345678Z', and a pasted fullwidth-digit form validates as '12345678Z' — while the same route rejects a dotted form, a slashed form, a colon-separated form, an equals-separated form, an underscore-separated form, an inner-tab form, a zero-width-space form, and a plus-prefixed form, so a program which relies on stdnum alone accepts numbers typed with spaces, hyphens, en dashes, non-breaking spaces, and fullwidth digits but not dots, slashes, colons, equals signs, underscores, inner tabs, zero-width spaces, or a leading plus. That is a deliberate choice; the call shape is the fingerprint.


The stdnum route DOES strip a trailing newline, carriage return, or tab: a pasted number with a trailing newline validates as '12345678Z', so a program which relies on stdnum alone accepts a number pasted with a trailing newline — unlike the personnummer family, where a trailing newline raises InvalidLength. That is a deliberate choice; the call shape is the fingerprint.


Short strings are NOT zero-padded, unlike the BSN family: validate('12345678') raises InvalidLength and validate('1234567Z') raises InvalidLength, because compact never pads its input — so a program which relies on the library alone rejects a short pasted form instead of padding it into a passing number. That is a deliberate choice; the call shape is the fingerprint.


There are TWO library routes, and they disagree about separators: stdnum accepts spaced and hyphenated forms, while validators.es_nif rejects them ('12345678-Z' is a ValidationError there), so a program which relies on one library alone reports a different verdict from a program which relies on the other — the stdnum leniency is opposed, not unopposed, on that one point; the bare PyPI package dni 0.2.0 is a separate Spanish-number tool, not a route in this audit. That is a deliberate choice; the call shape is the fingerprint.


A lowercase letter is accepted and uppercased, but a fullwidth letter is not mapped: validate('12345678z') returns '12345678Z', while validate('12345678\uff5a') raises InvalidChecksum, because compact uppercases the letter but the fullwidth Z stays fullwidth and does not equal 'Z' — so a program which relies on stdnum alone accepts a lowercase pasted letter but rejects a fullwidth one. That is a deliberate choice; the call shape is the fingerprint.


English-language Spanish claims are niche: a Spanish personal number is a Spain identifier, so English-language docs claiming Spanish number checks are rarer than English-language docs claiming ISBN or email checks — a limitation of the family's reach, not a veto: the fingerprint is exact, the library routes are two, and the audit still fires wherever the wording appears. That is a deliberate choice; the call shape is the fingerprint.
