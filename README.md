## Competency questions

1. Which images contain both hemorrhages and hard exudates, only one, or neither, according to their annotations?

   Key notions: Retinal image; Finding type; Annotation; Finding assessment; Comparison group.

2. Which two finding types cannot be compared separately because there are no annotated examples of one without the other?

   Key notions: Retinal image; Finding type; Finding assessment; Comparison group.

3. Which images have the same disease grade but differ in one finding while matching on the other assessed findings?

   Key notions: Retinal image; Disease grade; Finding type; Finding assessment; Comparison rule.

4. Which images must be excluded from a comparison because the required annotations are incomplete?

   Key notions: Retinal image; Annotation; Annotation coverage; Finding assessment; Comparison rule.

5. Which findings have enough present and absent examples in both the development and evaluation sets?

   Key notions: Finding type; Finding assessment; Dataset split; Comparison group; Comparison rule.

6. Which images change groups when the target changes from hemorrhage to any included lesion type?

   Key notions: Retinal image; Finding type; Finding assessment; Comparison rule; Comparison group.

7. Which images contain the same finding types but differ in the proportion of retinal area covered by a chosen finding?

   Key notions: Retinal image; Lesion region; Finding type; Annotation; Measurement; Measurement unit; Comparison rule.

8. What annotation evidence and rule support calling a chosen finding absent in each image?

   Key notions: Retinal image; Finding type; Annotation; Annotation coverage; Finding assessment; Comparison rule.

9. Which findings have the largest difference in presence rate between two image groups, with unknown cases counted separately?

   Key notions: Finding type; Finding assessment; Comparison group; Measurement.

10. Which finding combinations occur in development data but have too few examples in evaluation data?

   Key notions: Finding type; Finding assessment; Dataset split; Comparison group; Comparison rule.

11. Which hemorrhage regions have similar measured shapes but different colors or contrast?

   Key notions: Retinal image; Lesion region; Finding type; Measurement; Comparison rule; Processing step.

12. Which lesion regions have similar measured areas but different roundness or elongation?

   Key notions: Lesion region; Measurement; Measurement unit; Comparison rule; Processing step.

13. Which images have the same disease grade and finding types but different brightness, contrast or sharpness?

   Key notions: Retinal image; Disease grade; Finding type; Finding assessment; Measurement; Comparison rule.

14. Which lesions have the same type and similar areas but different distances from the fovea, where its location is available?

   Key notions: Lesion region; Finding type; Landmark location; Measurement; Measurement unit; Comparison rule.

15. Which descriptive labels cannot be assigned because the required measurements or rules are missing?

   Key notions: Lesion region; Finding type; Annotation; Measurement; Comparison rule; Processing step.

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
