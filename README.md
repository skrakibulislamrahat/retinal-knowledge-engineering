# Retinal Knowledge Engineering

CS 7810 project on retinal image findings and the evidence used to compare them. The ontology records four findings for each of four IDRiD training images. It also records how much of the estimated retinal field is covered by hard exudates.

[Schema diagram](schema/Retinal_Schema_Connected.pdf) · [Validation: 15 questions, SPARQL and results](validation/Retinal_Validation.md) · [Presentation (PDF)](presentation/Retinal_Validation_and_Presentation.pdf) · [PowerPoint](presentation/Retinal_Validation_and_Presentation.pptx)

## Schema

A finding assessment connects one image, one finding type and one status. For example, the microaneurysm assessment for image 01 links to `iDRiD_01`, `Microaneurysm` and `Present`. The schema also covers grades, landmarks and comparison groups. The four-image demonstration uses assessments and image-level measurements.

[![Connected retinal schema, from image annotations and finding assessments to measurements and comparison groups](schema/Retinal_Schema_Connected.png)](schema/Retinal_Schema_Connected.png)

[Zoom into the diagram (PDF)](schema/Retinal_Schema_Connected.pdf) · [Edit in yEd (GraphML)](schema/Retinal_Schema_Connected.graphml) · [OWL axioms and property definitions](ontology/axioms.md)

## Query results

The [validation report](validation/Retinal_Validation.md) gives the SPARQL query, returned rows, answer and an example for each [competency question](competency-questions/competency-questions.md). All 15 queries returned the same results on the [OWL](ontology/Retinal_IDRiD_01-04.owl) and [Turtle](ontology/Retinal_IDRiD_01-04.ttl) exports.

For [CQ4](validation/Retinal_Validation.md#cq4), images 01, 02 and 04 have soft exudates recorded as `Unknown`. These three share the same recorded finding statuses. For [CQ7](validation/Retinal_Validation.md#cq7), hard exudates cover more than 1% of the estimated retinal field in images 01 (1.34%) and 02 (1.60%). Image 04 is below the example cutoff (0.06%).

[SPARQL query files](validation/sparql/) · [Four Protégé examples](validation/queries/) · [Assessment link counts](validation/assessment-links.rq) · [Key notions and rationale](key-notions/key-notions-and-rationale.md)

## Reproduce the measurements

The measurements use the segmentation archive from [IDRiD](https://idrid.grand-challenge.org/Data/). The command below uses the original archive at its downloaded resolution.

```sh
python -m pip install numpy scipy Pillow
python scripts/measure_hard_exudates.py "A_Segmentation.zip"
```

The [Python script](scripts/measure_hard_exudates.py) counts marked pixels in each hard-exudate mask and estimates the visible retinal field from the matching photograph. The [saved measurements](validation/hard-exudate-coverage.csv) give the pixel counts and coverage for each image.
