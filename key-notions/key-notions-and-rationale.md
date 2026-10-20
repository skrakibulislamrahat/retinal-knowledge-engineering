## Key notions and rationale

| Key notion | Rationale | Connected pattern |
| --- | --- | --- |
| Retinal image | The photograph that findings, grades and measurements refer to. | — |
| Lesion region | The affected area within an image whose size, shape or location is examined. | — |
| Finding type | Distinguishes findings such as hemorrhage and hard exudate, including any broader categories we define. | Explicit Typing |
| Annotation | Supplies recorded labels or pixel markings supporting an assessment of an image or region. | — |
| Finding assessment | Records whether a specified finding is present, absent or unknown in an image. | — |
| Disease grade | Allows images to be compared using their recorded severity category and grading scheme. | — |
| Measurement | Describes area, shape, color, brightness, contrast, sharpness, distance or a calculated group statistic using a stated method. | Quantity |
| Comparison rule | Defines group selection, exclusions, minimum example counts and the allowed differences for terms such as similar. | — |
| Dataset split | Distinguishes development and evaluation examples when checking coverage. | — |
| Comparison group | Collects images meeting stated conditions so their counts, finding rates or attributes can be compared. | — |
| Annotation coverage | States what was assessed so missing information is not automatically treated as absence. | — |
| Landmark location | Provides a matching image coordinate, such as the fovea location, for position and distance comparisons. | — |
| Processing step | Connects a particular calculation to the data, method, settings and result involved. | Data Transformation |
| Algorithm | Identifies the method executed by a processing step, such as counting marked pixels. | Data Transformation — algorithm component |
| Input data | Identifies the photograph, mask or other data consumed by a processing step. | Data Transformation — input role |
| Output data | Identifies the result produced, such as a mask or calculated area. | Data Transformation — output role |
| Parameter | Records a setting affecting a calculation, such as which mask pixel values are counted. | Data Transformation — parameter role |
| Measurement unit | Makes values interpretable and comparable, such as area in square image pixels or distance in pixels. | Quantity — unit component |

Pattern connections are proposed uses. A dash means no direct pattern is selected. The algorithm, input, output and parameter entries belong to the same Data Transformation pattern; they are not separate patterns.

Similarity rules, minimum counts and measurement methods still need to be defined. Annotation coverage and available examples must be checked before treating a question as answerable.

## Pattern references

- [Explicit Typing](https://github.com/kastle-lab/modular-ontology-design-library/blob/master/modl/explicit-typing/explicit-typing-pattern.pdf)
- [Quantity](https://github.com/kastle-lab/modular-ontology-design-library/blob/master/modl/quantity/quantity-pattern.pdf)
- [Data Transformation](https://github.com/kastle-lab/modular-ontology-design-library/blob/master/modl/data-transformation/data-transformation-pattern.pdf)
