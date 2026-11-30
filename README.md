# Retinal Knowledge Engineering

CS 7810 project on organizing retinal images, their findings and the evidence used to compare them.

The proposed knowledge graph will connect images to annotations, lesion regions, disease grades and measurements. It will also describe the processing steps behind calculated measurements, including their inputs, algorithms, parameters and outputs.

The goal is to select useful image comparisons and trace the evidence supporting each selection. IDRiD is the starting dataset. Some questions require additional measurements or landmark information.

## Project documents

- [Competency questions](competency-questions/competency-questions.md)
- [Key notions, rationales and proposed pattern connections](key-notions/key-notions-and-rationale.md)

The ontology records four findings for each of IDRiD training images 01–04. Open the [OWL file](ontology/Retinal_IDRiD_01-04.owl) in Protégé or use the [Turtle version](ontology/Retinal_IDRiD_01-04.ttl). The [validation notes](validation/Retinal_Validation.md) include the tested queries and an image-level comparison of hard-exudate coverage measured from the IDRiD masks.
