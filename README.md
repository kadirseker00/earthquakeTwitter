# earthquakeTwitter

## How were reports of collapsed buildings checked after the February 2023 earthquakes?

The study extracted addresses from tweets posted in the first 24 hours and compared them with aerial imagery. Among the 100 most widely shared reports examined, 90% matched visible destruction at the address or within 100 metres. This figure applies to that sample and distance threshold.

## Repository contents

[rank_reports.py](rank_reports.py) applies the regular expression from Equation 1 and sorts matching posts by retweet count. The study started with 46,011 posts from 27,260 accounts. The filter returned 20,249 candidates. A match is a possible address, not evidence that a building collapsed.

With Python 3.12 and pandas 2.2.3 installed, run `python rank_reports.py path/to/posts.json`. Supply a local JSON array with a text field `text`, a numeric field `retweets` and optionally `username`. The command prints counts only. The function `rank_reports` returns the sorted rows in memory; take the first 100 for the study’s sampling step.

This code covers filtering and ranking. The researchers checked locations and aerial images separately. The repository includes earlier case study images. The underlying social media posts are not distributed here.

## Cite the study

Abdulkadir Şeker (2023). [Verifying reports of collapsed buildings from twitter aftermaths of earthquakes: A case study from Turkey](https://doi.org/10.56130/tucbis.1316898). *Türkiye Coğrafi Bilgi Sistemleri Dergisi · 5 (2) · 77–84*.

[Publication](https://doi.org/10.56130/tucbis.1316898) · [Web page](https://kadirseker00.github.io/earthquakeTwitter/) · [BibTeX](CITATION.bib) · [Citation File Format](CITATION.cff)

DOI: [10.56130/tucbis.1316898](https://doi.org/10.56130/tucbis.1316898) · [Publication index](https://kadirseker00.github.io/research-publications/earthquake-reports/)

```bibtex
@article{earthquake-reports2023,
  author = {Şeker, Abdulkadir},
  title = {{Verifying reports of collapsed buildings from twitter aftermaths of earthquakes: A case study from Turkey}},
  year = {2023},
  journal = {Türkiye Coğrafi Bilgi Sistemleri Dergisi},
  volume = {5},
  number = {2},
  pages = {77--84},
  doi = {10.56130/tucbis.1316898},
  url = {https://doi.org/10.56130/tucbis.1316898}
}
```
