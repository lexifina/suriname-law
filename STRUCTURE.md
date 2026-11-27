# Structuur / Structure

| Map | Inhoud |
| --- | --- |
| `grondwet/` | De Grondwet van de Republiek Suriname (S.B. 1987 no. 116), één bestand per artikel |
| `wetboeken/<wetboek>/` | De wetboeken: `burgerlijk-wetboek/` (2024, één map per Boek: `boek-6/art-0162.md` is art. 6:162), `wetboek-van-burgerlijke-rechtsvordering/`, `wetboek-van-strafrecht/`, `wetboek-van-strafvordering/`, `wetboek-van-koophandel/`, `wetboek-van-militair-strafrecht/`, `wetboek-militaire-strafrechtspleging/`, `burgerlijk-wetboek-1860/` (het oude BW, vervallen op 1 mei 2025) |
| `wetten/<jaar>/<nr>-<onderwerp>/` | Een wet, naar jaar en nummer van het Staatsblad waarin zij staat, bv. `wetten/2026/023-wet-arbeidsadviescollege-wijziging/`; Gouvernementsblad-nummers (tot 1975) met `gb-`, bv. `wetten/1963/gb-163-arbeidswet-1963/` |
| `besluiten/<jaar>/<nr>-<onderwerp>/` | Staatsbesluiten, besluiten, beschikkingen en resoluties, op dezelfde wijze |
| `caricom/<jaar>-<onderwerp>/` | Verdragen en protocollen van de Caribische Gemeenschap (CARICOM), Engelse tekst van caricom.org, één bestand per artikel; gedateerd op de dag van inwerkingtreding ("Entry into Force") die de verdragspagina geeft |

Elke map heeft één bestand per artikel (`art-0012.md` is artikel 12, `art-0012a.md` artikel 12a, `art-II.md` artikel
II van een wijzigingswet), `indeling.md` met de opschriften (hoofdstukken, afdelingen, paragrafen) en een `README.md`
met de bron. Geen map bevat meer dan 1.000 bestanden. A wijzigingswet is filed as its own act (its articles I, II ...
are the amending instructions); the change it makes is applied to the amended law only where an official or SRiS
consolidated text of that law shows it.

## Data / Dates

Each version is one commit, dated 12:00 America/Paramaribo on the day it took effect, repeated in the `In-force:`
trailer; `In-force-basis:` says where that day comes from:

- the act's own closing article: the day after its afkondiging (the "Uitgegeven" date of the Staatsblad), the day of
  its afkondiging, or a day it names;
- no closing article: the day of afkondiging (Grondwet art. 80 lid 1; Wet Algemene Bepalingen art. 1);
- an SRiS consolidation ("bijgewerkt t/m S.B. Y no. N"): the day the last amending act it names took effect, read from
  that act's own Staatsblad PDF; credited to SRiS;
- a CARICOM instrument: the "Entry into Force" day on its caricom.org treaty page;
- commencement left to a later decision (staatsbesluit, resolutie), or no readable date: held, not committed.

Texts come from sris.sr, dna.sr and gov.sr (official); where none of them has a text layer for an act, a FAOLEX copy
is used and tagged `Source-status: secondary copy (FAOLEX, ...)`.

Before 1970, which git cannot store, a commit is dated 1 January 1970 (a second after the one before it), with the
real day in its subject and In-force trailer. No date in this repository is the day we downloaded anything.

## Tekst / Text

The text is the PDF's own text layer. Where the PDF is a scan, the text layer is the one the publisher's scanner made
(`Text-source: publisher OCR`), taken as supplied and not corrected. Scans without a text layer are held: no OCR of
our own is run.

The `data/` and `tools/` folders describe the October 2026 build of the first eight laws and keep their old paths.
