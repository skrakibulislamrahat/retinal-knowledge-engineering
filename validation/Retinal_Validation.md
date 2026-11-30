# Retinal ontology validation

**CS 7810 · IDRiD training images 01–04 · November 30, 2026**

Both ontology exports gave the same answers. Each image has four assessments, one per finding. Thirteen are `Present` and three are `Unknown`. The four older `Demo_` individuals are examples of the status vocabulary and are excluded from all image counts.

| Training image | Microaneurysm | Haemorrhage | Hard exudate | Soft exudate |
| --- | --- | --- | --- | --- |
| 01 | Present | Present | Present | Unknown |
| 02 | Present | Present | Present | Unknown |
| 03 | Present | Present | Present | Present |
| 04 | Present | Present | Present | Unknown |

The prior mask check found marked pixels for each positive entry. Only image 03 had a verified soft-exudate mark. There was no explicit evidence of absence for 01, 02 or 04.

## Results for the 15 competency questions

The question numbers follow the [original list](https://github.com/skrakibulislamrahat/retinal-knowledge-engineering/blob/237a78df2d44475d711fe82ad2daff185dda399c/competency-questions/competency-questions.md). An unresolved comparison means that the required records or comparison rule are missing from the saved ontology. A zero below counts explicit records in these files.

| | Question | Result for these four images |
| --- | --- | --- |
| **CQ1** | Which images have both haemorrhages and hard exudates, only one, or neither? | All four have both. The other groups are empty. |
| **CQ2** | Which findings always occur together in this sample? | Microaneurysms, haemorrhages and hard exudates are present in all four images. Any pair of the three has the same four positive examples. The three unknown soft-exudate results prevent the same conclusion for soft exudates. |
| **CQ3** | Which images have the same disease grade but differ in one finding only? | Undetermined. None of the four images has a recorded disease grade. The only variation in the status table is soft exudate, where `Present` and `Unknown` do not establish a confirmed difference in the finding. |
| **CQ4** | Which images should be excluded if the comparison requires complete annotations? | For a comparison requiring a known soft-exudate status, exclude 01, 02 and 04. Only 03 qualifies. All four qualify if the comparison requires only haemorrhage and hard-exudate statuses. |
| **CQ5** | Which findings have enough present and absent examples in development and evaluation? | No finding has even one confirmed absent example in these four training images. There are no evaluation images in this project and no minimum count is specified. Counts across the two splits remain open. |
| **CQ6** | Which images change groups when haemorrhage is replaced by any present finding? | None. The haemorrhage group and the any-finding group both contain 01, 02, 03 and 04. |
| **CQ7** | Which images share findings but differ in the proportion of retina covered? | Images 01, 02 and 04 have the same recorded profile: three findings present and soft exudates unknown. Hard exudates cover approximately 1.34%, 1.60% and 0.06% of their respective estimated retinal fields. At a 1% demonstration cutoff, 01 and 02 qualify. Image 03 has a different profile because soft exudates are present. |
| **CQ8** | What evidence and rule support an absent finding? | There are zero `Absent` assessments linked to these four images. The `Absent` demonstration record belongs to no image. There is therefore no real-image absence claim to trace. |
| **CQ9** | Which finding shows the largest difference in presence rate between two groups? | As a small numerical check, compare 01–02 with 03–04. For microaneurysms, haemorrhages and hard exudates, both groups are 2/2 present, a difference of zero. For soft exudates, 01–02 have two unknowns. Images 03–04 have one present and one unknown. With only known results in the denominator, the first group has no rate. A largest difference across all four findings cannot be determined. |
| **CQ10** | Which development-set finding combinations are too rare in evaluation? | Image 03 has all four findings confirmed. The other three training images each have three confirmed findings and a fourth unknown. Comparing frequencies needs evaluation images and a minimum count for “too rare.” |
| **CQ11** | Which haemorrhage regions have similar shapes but different colour or contrast? | Undetermined. All four images contain haemorrhages, but no individual region has a shape, colour or contrast measurement. The comparison also needs a rule for how close two shapes must be. |
| **CQ12** | Which lesion regions have similar areas but different roundness or elongation? | Undetermined. There are no named lesion regions with area, roundness or elongation values, and no tolerance for matching areas. |
| **CQ13** | Which images match in grade and findings but differ in brightness, contrast or sharpness? | Undetermined. This comparison needs image-level disease grades, comparable finding statuses and at least one of those image-quality measurements. The image-level hard-exudate measurements do not supply grades or image-quality measurements. |
| **CQ14** | Which lesions match in type and area but differ in distance from the fovea? | Undetermined. This requires individual lesions with type and area, a fovea coordinate in the same image frame, and a defined distance, such as lesion-centre to fovea-centre. None of those distances is recorded. |
| **CQ15** | Which descriptive labels lack the measurements or rules needed to assign them? | For example, “large lesion” needs an area and a size cutoff. “Near the fovea” needs a distance and a cutoff. The new areas describe the total hard-exudate marking per image. Neither label can be assigned to individual lesions here. These are examples. The ontology has no list of candidate labels or populated rules for an exhaustive check. |

For CQ9, the split by image number is an illustration. The ontology defines no clinical groups. The rate is the number present divided by the number with a known status. Unknowns are counted separately.

## Checks on both files

- The OWL and Turtle files contain the same 341 axioms, including 221 logical axioms. HermiT 1.4.3.456 classified both as consistent, with zero unsatisfiable named classes.
- All 16 image–finding pairs occur once. Each has one explicit `assessesImage`, one `forFindingType` and one `hasStatus` value. Logical consistency alone cannot establish that every link was explicitly entered.
- In a temporary copy, adding `Absent` to image 04’s `Unknown` soft-exudate assessment made the ontology inconsistent. Both saved exports retain the original single status.
- The graph has 12 image-level measurements: a hard-exudate mask area, a retinal-field area estimate and a coverage percentage for each image. Image grades, split memberships, fovea locations and individual lesion regions have no explicit links. It also contains no named comparison groups, rules or selection conditions. Those checks establish which comparisons currently lack inputs.

## Four live queries in Protégé

Open `Retinal_IDRiD_01-04.owl`. Select **Reasoner → HermiT → Start reasoner**. Open **DL Query**, select **Instances**, paste one expression at a time and select **Execute**. These queries return images. The expression `inverse assessesImage` follows the link from an image back to its assessment.

### CQ1. Both findings present

```text
RetinalImage
and inverse assessesImage some
    (forFindingType value Haemorrhage and hasStatus value Present)
and inverse assessesImage some
    (forFindingType value HardExudate and hasStatus value Present)
```

**Returned** 01, 02, 03 and 04. The two conditions can match two different assessments of the same image.

### CQ4. Images excluded from a soft-exudate comparison

```text
RetinalImage
and inverse assessesImage some
    (forFindingType value SoftExudate and hasStatus value Unknown)
```

**Returned** 01, 02 and 04. Each has a recorded `Unknown`. If the comparison requires a known soft-exudate status, 03 is the only eligible image.

### CQ6. Change the target and compare the results

First select the images with haemorrhage present.

```text
RetinalImage and inverse assessesImage some
    (forFindingType value Haemorrhage and hasStatus value Present)
```

Then select images with any assessment marked present.

```text
RetinalImage and inverse assessesImage some
    (FindingAssessment and hasStatus value Present)
```

**Both returned** 01, 02, 03 and 04. No image entered or left the group.

### CQ7. How much of the retinal field do hard exudates cover?

Images 01, 02 and 04 have the same recorded finding statuses. To compare them, select the images in that group where hard exudates cover more than 1% of the estimated visible retinal field. All four images already have microaneurysms, haemorrhages and hard exudates recorded as present, so the soft-exudate status distinguishes the two observed profiles.

```text
RetinalImage
and inverse assessesImage some
    (forFindingType value SoftExudate and hasStatus value Unknown)
and hasMeasurement some
    (hasQuantityKind value HardExudateCoverage
     and hasNumericValue some xsd:decimal[> 1.0])
```

**Returned** `iDRiD_01` and `iDRiD_02` in both exports. Image 04 falls below the cutoff. Image 03 has the highest overall coverage but belongs to the other profile. The 1% cutoff is an example for this query. It has no clinical interpretation.

| Image | Hard-exudate pixels | Estimated retinal-field pixels | Coverage | Soft exudates |
| --- | ---: | ---: | ---: | --- |
| 01 | 113,286 | 8,472,370 | 1.3371% | Unknown |
| 02 | 135,394 | 8,436,327 | 1.6049% | Unknown |
| 03 | 301,586 | 8,444,496 | 3.5714% | Present |
| 04 | 5,557 | 9,705,716 | 0.0573% | Unknown |

**Measurement method.** Pair each training photograph (`IDRiD_01.jpg` through `IDRiD_04.jpg`) with its matching `_EX.tif` expert mask from the [IDRiD segmentation dataset](https://idrid.grand-challenge.org/Data/). Both files in every pair are 4,288 × 2,848 pixels. Count pixels with mask index 1. To estimate the visible retinal field, keep pixels with red-channel intensity above 20 on the original 8-bit image, retain the largest 8-connected component, and fill its enclosed holes. The field boundary was checked against each photograph. All marked hard-exudate pixels were inside the estimated field.

Coverage is 100 × marked pixels / estimated field pixels. The ontology stores the percentage to six decimal places. Changing the red-channel threshold to 15 or 25 returned the same two images at the 1% cutoff. The pixel totals refer to all hard-exudate markings in an image, not to the area of an individual lesion.

## Repeat the explicit-link check

Run this SPARQL query against either export. Every `iDRiD_` assessment returns `1, 1, 1`. The four `Demo_` rows have deliberately incomplete links.

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>
SELECT ?ass (COUNT(DISTINCT ?im) AS ?images)
            (COUNT(DISTINCT ?f) AS ?findings)
            (COUNT(DISTINCT ?s) AS ?statuses)
WHERE {
  ?ass a r:FindingAssessment .
  OPTIONAL { ?ass r:assessesImage ?im }
  OPTIONAL { ?ass r:forFindingType ?f }
  OPTIONAL { ?ass r:hasStatus ?s }
}
GROUP BY ?ass
ORDER BY ?ass
```

[OWL and Turtle files used for validation](https://github.com/skrakibulislamrahat/retinal-knowledge-engineering/tree/main/ontology)
