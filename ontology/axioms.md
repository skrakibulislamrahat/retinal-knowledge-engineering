# Retinal ontology axioms

The [current ontology](Retinal_IDRiD_01-04.owl) uses these class restrictions and property definitions from the reviewed schema. The [validation notes](../validation/Retinal_Validation.md) show how they apply to the four IDRiD images.

## Added class axioms

Expressions below use Manchester syntax. Each row except PresenceStatus is a SubClassOf axiom. Cardinalities are explicit modeling choices added to the diagram, not requirements inferred merely from an arrow.

| Class | Formal expression | Meaning and rationale |
|---|---|---|
| FindingAssessment | `(assessesImage exactly 1 RetinalImage) and (forFindingType exactly 1 FindingType) and (hasStatus exactly 1 PresenceStatus)` | One assessment concerns one image, one finding type and one status. Different findings or assessment occasions use separate records. |
| Measurement | `(hasNumericValue exactly 1 xsd:decimal) and (hasQuantityKind exactly 1 QuantityKind) and (hasUnit exactly 1 MeasurementUnit)` | A measurement is an atomic scalar value with its quantity kind and unit. Ratios can use a dimensionless unit; vectors or repeated measurements need separate records or an extension. |
| LesionRegion | `(regionOf exactly 1 RetinalImage) and (hasType some FindingType)` | Each image-specific region belongs to one image and has at least one finding type. Multiple types remain possible. |
| Annotation | `annotates some RetinalImage` | An annotation concerns at least one image. It need not mark a lesion region because image-level annotations are possible. |
| LandmarkLocation | `inCoordinateFrame exactly 1 CoordinateFrame` | A location is interpreted in one frame. A transformed location is a separate record. |
| DiseaseGrade | `inGradingScheme exactly 1 GradingScheme` | Each grade record is interpreted within one grading scheme. |
| ProcessingStep | `(usesInput some InputData) and (usesAlgorithm some Algorithm) and (producesOutput some OutputData)` | A completed processing step has input, an algorithm and output. This interpretation does not cover planned or failed steps without outputs. |
| ComparisonGroup | `definedBy some ComparisonRule` | A group has at least one defining rule. Empty groups are allowed; membership is not forced. |
| PresenceStatus | EquivalentTo `{Present, Absent, Unknown}` | The status vocabulary has exactly these three individuals. All three are typed PresenceStatus and declared mutually different using AllDifferent. |

## Property mapping

Each row has a domain and range axiom. Domains and ranges infer types; they are not closed-world field validation rules.

| Property | Domain | Range |
|---|---|---|
| annotates | Annotation | RetinalImage |
| marks | Annotation | LesionRegion |
| regionOf | LesionRegion | RetinalImage |
| hasCoverage | Annotation | AnnotationCoverage |
| hasType | LesionRegion | FindingType |
| coversFindingType | AnnotationCoverage | FindingType |
| supports | Annotation | FindingAssessment |
| assessesImage | FindingAssessment | RetinalImage |
| forFindingType | FindingAssessment | FindingType |
| hasStatus | FindingAssessment | PresenceStatus |
| determinedBy | FindingAssessment | ComparisonRule |
| hasMeasurement | RetinalImage or LesionRegion or ComparisonGroup | Measurement |
| hasQuantityKind | Measurement | QuantityKind |
| hasUnit | Measurement | MeasurementUnit |
| hasRecordedGrade | RetinalImage | DiseaseGrade |
| inGradingScheme | DiseaseGrade | GradingScheme |
| hasLandmarkLocation | RetinalImage | LandmarkLocation |
| inCoordinateFrame | LandmarkLocation | CoordinateFrame |
| relativeToLandmark | Measurement | LandmarkLocation |
| usesCoordinateFrame | RetinalImage | CoordinateFrame |
| usesInput | ProcessingStep | InputData |
| usesAlgorithm | ProcessingStep | Algorithm |
| producesOutput | ProcessingStep | OutputData |
| usesParameter | ProcessingStep | Parameter |
| produces | ProcessingStep | Measurement |
| representedIn | Measurement | OutputData |
| hasMember | ComparisonGroup | RetinalImage |
| definedBy | ComparisonGroup | ComparisonRule |
| assignedTo | RetinalImage | DatasetSplit |
| specifiesRequiredSplit | ComparisonRule | DatasetSplit |
| hasCondition | ComparisonRule | SelectionCondition |
| hasNumericValue (data property) | Measurement | xsd:decimal |

The hasMeasurement domain is one union, not three separate domain axioms. Three separate domains would infer that every subject is simultaneously an image, a lesion region and a comparison group.
