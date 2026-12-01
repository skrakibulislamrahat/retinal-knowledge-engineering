# Retinal ontology validation

Four IDRiD training images (01–04) were assessed for four findings. Each of the 16 assessments has one image, one finding type and one status. The OWL and Turtle exports returned identical results for the 15 SPARQL queries below. Where the data cannot answer a question, the result identifies the missing inputs.

## Results by competency question

| Question | Result for IDRiD 01–04 |
| --- | --- |
| [CQ1. Both findings](#cq1) | Images 01, 02, 03 and 04 all have haemorrhages and hard exudates. |
| [CQ2. Findings that occur together](#cq2) | Microaneurysms, haemorrhages and hard exudates occur together in 4/4 images. Each pair involving soft exudates has three unknown comparisons. |
| [CQ3. Same grade, one different finding](#cq3) | 0 matching pairs. No image has a recorded disease grade, so the comparison is unresolved. |
| [CQ4. Incomplete soft-exudate annotations](#cq4) | Exclude 01, 02 and 04 when a known status is required. Only 03 qualifies. |
| [CQ5. Enough positives and negatives in both sets](#cq5) | No finding can be shown to qualify. All four have zero confirmed negatives, and the sample contains no evaluation images. |
| [CQ6. Change from haemorrhage to any finding](#cq6) | 0 images change groups. All four meet both selection criteria. |
| [CQ7. Hard-exudate coverage](#cq7) | Among the three images with the same recorded profile, 01 (1.34%) and 02 (1.60%) exceed 1%. Image 04 (0.06%) falls below it. |
| [CQ8. Evidence for absence](#cq8) | 0 image-linked assessments are marked Absent. There is no absence claim to trace. |
| [CQ9. Largest difference in presence rate](#cq9) | Microaneurysms, haemorrhages and hard exudates tie at 0 percentage points between groups 01–02 and 03–04. The soft-exudate difference is undefined because group 01–02 has no known statuses. |
| [CQ10. Rare finding combinations](#cq10) | Two training profiles occur, in three images and one image respectively. Rarity in evaluation is unresolved because there are no evaluation records or minimum frequency. |
| [CQ11. Haemorrhage shape and contrast](#cq11) | 0 named haemorrhage regions and 0 region measurements. No pair can be compared for shape and contrast. |
| [CQ12. Lesion area and shape](#cq12) | 0 named lesion regions and 0 region-level measurements. A comparison of lesion area, roundness or elongation is unresolved. |
| [CQ13. Image quality at the same grade](#cq13) | All four lack a recorded grade and measurements of brightness, contrast or sharpness. No same-grade quality comparison can be made. |
| [CQ14. Lesion distance to the fovea](#cq14) | All four have 0 typed lesion regions, 0 recorded landmarks and 0 landmark-relative measurements. The distances cannot be compared. |
| [CQ15. Labels without enough evidence](#cq15) | “Large lesion” and “near the fovea” are two unsupported labels. The required lesion measurements and rule thresholds are missing. |

## Findings in the four images

| Image | Microaneurysm | Haemorrhage | Hard exudate | Soft exudate |
| --- | --- | --- | --- | --- |
| 01 | Present | Present | Present | Unknown |
| 02 | Present | Present | Present | Unknown |
| 03 | Present | Present | Present | Present |
| 04 | Present | Present | Present | Unknown |

The masks support 13 positive assessments. Only image 03 had a verified soft-exudate marking. The evidence for 01, 02 and 04 did not establish absence. In the results below, a dash means the query returned no value for that field.

[Original competency questions](../competency-questions/competency-questions.md) · [Schema diagram](../schema/Retinal_Schema_Connected.pdf) · [OWL](../ontology/Retinal_IDRiD_01-04.owl) · [Turtle](../ontology/Retinal_IDRiD_01-04.ttl)

<a id="cq1"></a>

## CQ1. Which images contain both hemorrhages and hard exudates, only one, or neither, according to their annotations?

**Result.** All four images have both findings. None falls into the haemorrhage-only, hard-exudate-only or neither group.

**SPARQL output**

| Image | Haemorrhage | Hard exudate | Group |
| --- | --- | --- | --- |
| 01 | Present | Present | both |
| 02 | Present | Present | both |
| 03 | Present | Present | both |
| 04 | Present | Present | both |

The query puts each image in a group using its two recorded statuses. An unknown status stays separate from a confirmed negative.

**Example.** Image 01 has a Present assessment for each finding, so its group is **both**.

[Query file](sparql/cq01.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?image ?haemorrhage ?hardExudate ?group WHERE {
  VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  ?h r:assessesImage ?image ; r:forFindingType r:Haemorrhage ; r:hasStatus ?haemorrhage .
  ?e r:assessesImage ?image ; r:forFindingType r:HardExudate ; r:hasStatus ?hardExudate .
  BIND(IF(?haemorrhage = r:Unknown || ?hardExudate = r:Unknown, "unknown",
       IF(?haemorrhage = r:Present && ?hardExudate = r:Present, "both",
       IF(?haemorrhage = r:Present, "haemorrhage only",
       IF(?hardExudate = r:Present, "hard exudates only", "neither")))) AS ?group)
} ORDER BY ?image
```

</details>

<a id="cq2"></a>

## CQ2. Which two finding types cannot be compared separately because there are no annotated examples of one without the other?

**Result.** Microaneurysm–haemorrhage, microaneurysm–hard exudate and haemorrhage–hard exudate occur together in all four images. There is no image in this sample that separates any of these three pairs. Each pair involving soft exudates has three unknown comparisons.

**SPARQL output**

| Finding A | Finding B | Both present | Exactly one confirmed | Unknown |
| --- | --- | --- | --- | --- |
| Haemorrhage | Hard exudate | 4 | 0 | 0 |
| Haemorrhage | Microaneurysm | 4 | 0 | 0 |
| Haemorrhage | Soft exudate | 1 | 0 | 3 |
| Hard exudate | Microaneurysm | 4 | 0 | 0 |
| Hard exudate | Soft exudate | 1 | 0 | 3 |
| Microaneurysm | Soft exudate | 1 | 0 | 3 |

The query checks each unordered pair of findings once. It counts images with both present, with one confirmed present and the other confirmed absent, and with either status unknown.

**Example.** Haemorrhage and hard exudate occur together in 4/4 images. Haemorrhage and soft exudate are confirmed together only in image 03.

[Query file](sparql/cq02.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?first ?second
       (SUM(IF(?s1 = r:Present && ?s2 = r:Present, 1, 0)) AS ?both)
       (SUM(IF((?s1 = r:Present && ?s2 = r:Absent) ||
               (?s1 = r:Absent && ?s2 = r:Present), 1, 0)) AS ?oneOnly)
       (SUM(IF(?s1 = r:Unknown || ?s2 = r:Unknown, 1, 0)) AS ?unknown)
WHERE {
  VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  ?a r:assessesImage ?image ; r:forFindingType ?first ; r:hasStatus ?s1 .
  ?b r:assessesImage ?image ; r:forFindingType ?second ; r:hasStatus ?s2 .
  FILTER(STR(?first) < STR(?second))
} GROUP BY ?first ?second ORDER BY ?first ?second
```

</details>

<a id="cq3"></a>

## CQ3. Which images have the same disease grade but differ in one finding while matching on the other assessed findings?

**Result.** No qualifying pair. None of the four images has a recorded grade, so the same-grade comparison cannot be evaluated.

**SPARQL output**

0 rows.

The query pairs images with the same recorded grade. A pair qualifies only if all four findings have known statuses in both images and exactly one status differs.

**Example.** Images 01 and 03 also differ in how completely soft exudates were annotated. Unknown in 01 versus Present in 03 does not establish a confirmed difference in the finding.

[Query file](sparql/cq03.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?left ?right ?grade
WHERE {
  VALUES ?left  { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  VALUES ?right { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  FILTER(STR(?left) < STR(?right))
  ?left r:hasRecordedGrade ?grade .
  ?right r:hasRecordedGrade ?grade .
  VALUES ?finding { r:Microaneurysm r:Haemorrhage r:HardExudate r:SoftExudate }
  ?a r:assessesImage ?left ; r:forFindingType ?finding ; r:hasStatus ?s1 .
  ?b r:assessesImage ?right ; r:forFindingType ?finding ; r:hasStatus ?s2 .
  FILTER(?s1 IN (r:Present, r:Absent) && ?s2 IN (r:Present, r:Absent))
}
GROUP BY ?left ?right ?grade
HAVING(COUNT(DISTINCT ?finding) = 4 && SUM(IF(?s1 != ?s2, 1, 0)) = 1)
ORDER BY ?left ?right
```

</details>

<a id="cq4"></a>

## CQ4. Which images must be excluded from a comparison because the required annotations are incomplete?

**Result.** Exclude 01, 02 and 04. Image 03 is eligible. A comparison that requires only haemorrhage and hard-exudate statuses can use all four images.

**SPARQL output**

| Image | Soft-exudate status |
| --- | --- |
| 01 | Unknown |
| 02 | Unknown |
| 04 | Unknown |

For a comparison that requires a known soft-exudate status, the query selects images with an explicitly unknown or missing status.

**Example.** Image 02 has a soft-exudate assessment, but its value is Unknown. Treating it as Absent would change the meaning of the comparison.

[Query file](sparql/cq04.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?image ?status WHERE {
  VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  OPTIONAL {
    ?a r:assessesImage ?image ; r:forFindingType r:SoftExudate ; r:hasStatus ?status .
  }
  FILTER(!BOUND(?status) || ?status = r:Unknown)
} ORDER BY ?image
```

</details>

<a id="cq5"></a>

## CQ5. Which findings have enough present and absent examples in both the development and evaluation sets?

**Result.** None of the four findings can be shown to qualify. All four images came from the training archive, every finding has zero confirmed absent examples, and there are no evaluation records. A larger study would also need a minimum count for “enough.”

**SPARQL output**

| Finding | Split | Present | Absent | Unknown |
| --- | --- | --- | --- | --- |
| Haemorrhage | — | 4 | 0 | 0 |
| Hard exudate | — | 4 | 0 | 0 |
| Microaneurysm | — | 4 | 0 | 0 |
| Soft exudate | — | 1 | 0 | 3 |

The query counts Present, Absent and Unknown assessments for each finding and recorded split. A blank split means the ontology contains no split assignment for that image.

**Example.** Microaneurysms have four positives and zero confirmed negatives. Soft exudates have one positive and three unknowns.

[Query file](sparql/cq05.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?finding ?split
       (SUM(IF(?s = r:Present, 1, 0)) AS ?present)
       (SUM(IF(?s = r:Absent, 1, 0)) AS ?absent)
       (SUM(IF(?s = r:Unknown, 1, 0)) AS ?unknown)
WHERE {
  VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  ?a r:assessesImage ?image ; r:forFindingType ?finding ; r:hasStatus ?s .
  OPTIONAL { ?image r:assignedTo ?split }
} GROUP BY ?finding ?split ORDER BY ?finding ?split
```

</details>

<a id="cq6"></a>

## CQ6. Which images change groups when the target changes from hemorrhage to any included lesion type?

**Result.** The two groups are identical. All four images qualify for both, so zero images change groups.

**SPARQL output**

| Image | Haemorrhage target | Any-finding target |
| --- | --- | --- |
| 01 | true | true |
| 02 | true | true |
| 03 | true | true |
| 04 | true | true |

The first membership test looks for a Present haemorrhage assessment. The second looks for any Present finding assessment on the same image.

**Example.** Image 04 has haemorrhages present and therefore also qualifies for the broader target.

[Query file](sparql/cq06.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?image ?haemorrhageTarget ?anyFindingTarget WHERE {
  VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  BIND(EXISTS { ?a r:assessesImage ?image ; r:forFindingType r:Haemorrhage ;
                   r:hasStatus r:Present } AS ?haemorrhageTarget)
  BIND(EXISTS { ?b r:assessesImage ?image ; r:hasStatus r:Present } AS ?anyFindingTarget)
} ORDER BY ?image
```

</details>

<a id="cq7"></a>

## CQ7. Which images contain the same finding types but differ in the proportion of retinal area covered by a chosen finding?

**Result.** Images 01 (1.34%) and 02 (1.60%) exceed the example cutoff. Image 04 has the same recorded profile and only 0.06% coverage. Image 03 has the highest coverage overall (3.57%) and a different profile because soft exudates are Present.

**SPARQL output**

| Image | Hard-exudate coverage (%) | Above 1% |
| --- | --- | --- |
| 01 | 1.337123 | true |
| 02 | 1.604893 | true |
| 04 | 0.057255 | false |

The query selects the profile shared by images 01, 02 and 04: microaneurysms, haemorrhages and hard exudates Present, soft exudates Unknown. It retrieves the hard-exudate coverage percentage for each image and tests whether it exceeds 1%.

**Example.** Image 02 and image 04 both have hard exudates. The masks show how much that simple label leaves out: about 1.60% of the estimated retinal field in 02 versus 0.06% in 04.

[Query file](sparql/cq07.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?image ?coverage (?coverage > 1.0 AS ?aboveOnePercent) WHERE {
  VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  ?ma r:assessesImage ?image ; r:forFindingType r:Microaneurysm ; r:hasStatus r:Present .
  ?he r:assessesImage ?image ; r:forFindingType r:Haemorrhage ; r:hasStatus r:Present .
  ?ex r:assessesImage ?image ; r:forFindingType r:HardExudate ; r:hasStatus r:Present .
  ?se r:assessesImage ?image ; r:forFindingType r:SoftExudate ; r:hasStatus r:Unknown .
  ?image r:hasMeasurement ?m .
  ?m r:hasQuantityKind r:HardExudateCoverage ; r:hasUnit r:Percent ;
     r:hasNumericValue ?coverage .
} ORDER BY ?image
```

</details>

<a id="cq8"></a>

## CQ8. What annotation evidence and rule support calling a chosen finding absent in each image?

**Result.** Zero rows. There is no real-image absence claim in these files for which evidence or a rule can be traced.

**SPARQL output**

0 rows.

The query selects assessments explicitly marked Absent on a study image. For each match it retrieves the supporting annotation and the rule, when recorded.

**Example.** Image 04’s soft-exudate status is Unknown. It does not appear in the absence query.

[Query file](sparql/cq08.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?image ?finding ?assessment ?annotation ?rule WHERE {
  VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  ?assessment r:assessesImage ?image ; r:forFindingType ?finding ; r:hasStatus r:Absent .
  OPTIONAL { ?annotation r:supports ?assessment }
  OPTIONAL { ?assessment r:determinedBy ?rule }
} ORDER BY ?image ?finding
```

</details>

<a id="cq9"></a>

## CQ9. Which findings have the largest difference in presence rate between two image groups, with unknown cases counted separately?

**Result.** For the three findings with known statuses in both groups, each rate is 2/2 in A and 2/2 in B. All three tie at a difference of zero percentage points. The soft-exudate difference is undefined, so there is no ranking across all four findings.

**SPARQL output**

| Group | Finding | Present | Known | Unknown |
| --- | --- | --- | --- | --- |
| A | Haemorrhage | 2 | 2 | 0 |
| A | Hard exudate | 2 | 2 | 0 |
| A | Microaneurysm | 2 | 2 | 0 |
| A | Soft exudate | 0 | 0 | 2 |
| B | Haemorrhage | 2 | 2 | 0 |
| B | Hard exudate | 2 | 2 | 0 |
| B | Microaneurysm | 2 | 2 | 0 |
| B | Soft exudate | 1 | 1 | 1 |

For this worked comparison, group A is 01–02 and group B is 03–04. The query counts positive, known and unknown statuses. Presence rate is positive divided by known; a group with zero known statuses has no rate.

**Example.** For soft exudates, group A has 0 known and 2 unknown. Group B has 1 present out of 1 known and 1 unknown. Group A’s rate cannot be called 0%.

[Query file](sparql/cq09.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?group ?finding
       (SUM(IF(?s = r:Present, 1, 0)) AS ?present)
       (SUM(IF(?s != r:Unknown, 1, 0)) AS ?known)
       (SUM(IF(?s = r:Unknown, 1, 0)) AS ?unknown)
WHERE {
  VALUES (?image ?group) { (r:iDRiD_01 "A") (r:iDRiD_02 "A")
                           (r:iDRiD_03 "B") (r:iDRiD_04 "B") }
  ?a r:assessesImage ?image ; r:forFindingType ?finding ; r:hasStatus ?s .
} GROUP BY ?group ?finding ORDER BY ?group ?finding
```

</details>

<a id="cq10"></a>

## CQ10. Which finding combinations occur in development data but have too few examples in evaluation data?

**Result.** Two profiles occur in the training sample. Three images share the three-present/one-unknown profile, and one image has four findings present. Evaluation frequencies and a cutoff for ‘too few’ are unavailable.

**SPARQL output**

| Split | Microaneurysm | Haemorrhage | Hard exudate | Soft exudate | Images |
| --- | --- | --- | --- | --- | --- |
| — | Present | Present | Present | Present | 1 |
| — | Present | Present | Present | Unknown | 3 |

The query groups images by their complete four-status profile and any recorded dataset split, then counts images in each group.

**Example.** Only image 03 has all four findings confirmed. Whether that combination is rare in evaluation remains open.

[Query file](sparql/cq10.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?split ?micro ?haem ?hard ?soft (COUNT(DISTINCT ?image) AS ?images)
WHERE {
  VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  ?ma r:assessesImage ?image ; r:forFindingType r:Microaneurysm ; r:hasStatus ?micro .
  ?he r:assessesImage ?image ; r:forFindingType r:Haemorrhage ; r:hasStatus ?haem .
  ?ex r:assessesImage ?image ; r:forFindingType r:HardExudate ; r:hasStatus ?hard .
  ?se r:assessesImage ?image ; r:forFindingType r:SoftExudate ; r:hasStatus ?soft .
  OPTIONAL { ?image r:assignedTo ?split }
} GROUP BY ?split ?micro ?haem ?hard ?soft ORDER BY ?soft
```

</details>

<a id="cq11"></a>

## CQ11. Which hemorrhage regions have similar measured shapes but different colors or contrast?

**Result.** Each image returns zero named haemorrhage regions and zero region measurements. The proposed region pairs cannot be identified from these files.

**SPARQL output**

| Image | Haemorrhage regions | Region measurements |
| --- | --- | --- |
| 01 | 0 | 0 |
| 02 | 0 | 0 |
| 03 | 0 | 0 |
| 04 | 0 | 0 |

This is a prerequisite check. It counts named haemorrhage regions and their linked measurements on each image. The intended comparison needs region-level shape and colour or contrast values, plus a shape-similarity criterion.

**Example.** Image 01 has a positive haemorrhage assessment. That record supplies no region identifier, contour or contrast value to compare.

[Query file](sparql/cq11.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?image (COUNT(DISTINCT ?region) AS ?haemorrhageRegions)
              (COUNT(DISTINCT ?measure) AS ?regionMeasurements) WHERE {
  VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  OPTIONAL {
    ?region r:regionOf ?image ; r:hasType r:Haemorrhage .
    OPTIONAL { ?region r:hasMeasurement ?measure }
  }
} GROUP BY ?image ORDER BY ?image
```

</details>

<a id="cq12"></a>

## CQ12. Which lesion regions have similar measured areas but different roundness or elongation?

**Result.** No named lesion regions or region-level numeric values occur on the four images. There is no measured pair to compare.

**SPARQL output**

| Image | Measurement kind | Lesion regions | Distinct values |
| --- | --- | --- | --- |
| 01 | — | 0 | 0 |
| 02 | — | 0 | 0 |
| 03 | — | 0 | 0 |
| 04 | — | 0 | 0 |

This prerequisite check counts lesion regions and lists the kinds of numeric measurements attached to them. A comparison of similar areas also needs an area tolerance and a roundness or elongation measure.

**Example.** The 135,394 marked hard-exudate pixels in image 02 are the total across its mask. They do not give the area or roundness of any individual lesion.

[Query file](sparql/cq12.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?image ?kind (COUNT(DISTINCT ?region) AS ?lesionRegions)
                    (COUNT(DISTINCT ?value) AS ?recordedValues) WHERE {
  VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  OPTIONAL {
    ?region r:regionOf ?image .
    OPTIONAL {
      ?region r:hasMeasurement ?m .
      ?m r:hasQuantityKind ?kind ; r:hasNumericValue ?value .
    }
  }
} GROUP BY ?image ?kind ORDER BY ?image ?kind
```

</details>

<a id="cq13"></a>

## CQ13. Which images have the same disease grade and finding types but different brightness, contrast or sharpness?

**Result.** The grade is unrecorded for every image. The only recorded kinds are hard-exudate mask area, retinal-field area estimate and hard-exudate coverage. Brightness, contrast and sharpness are unmeasured.

**SPARQL output**

| Image | Grade | Measurement kind |
| --- | --- | --- |
| 01 | — | Hard-exudate coverage |
| 01 | — | Hard-exudate mask area |
| 01 | — | Retinal-field area estimate |
| 02 | — | Hard-exudate coverage |
| 02 | — | Hard-exudate mask area |
| 02 | — | Retinal-field area estimate |
| 03 | — | Hard-exudate coverage |
| 03 | — | Hard-exudate mask area |
| 03 | — | Retinal-field area estimate |
| 04 | — | Hard-exudate coverage |
| 04 | — | Hard-exudate mask area |
| 04 | — | Retinal-field area estimate |

The query lists each image’s recorded grade and available numeric measurement kinds. The proposed match needs a shared grade, comparable finding statuses and at least one image-quality measure.

**Example.** Images 01 and 02 share a finding profile. Their coverage values are available, while a same-grade brightness comparison is still unresolved.

[Query file](sparql/cq13.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT DISTINCT ?image ?grade ?kind WHERE {
  VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  OPTIONAL { ?image r:hasRecordedGrade ?grade }
  OPTIONAL {
    ?image r:hasMeasurement ?m .
    ?m r:hasQuantityKind ?kind ; r:hasNumericValue ?value .
  }
} ORDER BY ?image ?kind
```

</details>

<a id="cq14"></a>

## CQ14. Which lesions have the same type and similar areas but different distances from the fovea, where its location is available?

**Result.** The three counts are zero on all four images. No lesion pair can be selected by area and distance to the fovea.

**SPARQL output**

| Image | Typed regions | Image landmarks | Landmark-relative measurements |
| --- | --- | --- | --- |
| 01 | 0 | 0 | 0 |
| 02 | 0 | 0 | 0 |
| 03 | 0 | 0 | 0 |
| 04 | 0 | 0 | 0 |

The query counts typed lesion regions, image landmarks and numeric region measurements linked to a landmark. A fovea comparison needs lesion type and area, a fovea location in the same coordinate frame, and a distance definition.

**Example.** Image 03 has an estimated retinal-field area. That number gives neither a lesion centre nor a fovea coordinate.

[Query file](sparql/cq14.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?image (COUNT(DISTINCT ?region) AS ?typedRegions)
              (COUNT(DISTINCT ?landmark) AS ?imageLandmarks)
              (COUNT(DISTINCT ?distance) AS ?landmarkMeasurements) WHERE {
  VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
  OPTIONAL { ?image r:hasLandmarkLocation ?landmark }
  OPTIONAL {
    ?region r:regionOf ?image ; r:hasType ?type .
    OPTIONAL {
      ?region r:hasMeasurement ?distance .
      ?distance r:relativeToLandmark ?reference ; r:hasNumericValue ?value .
    }
  }
} GROUP BY ?image ORDER BY ?image
```

</details>

<a id="cq15"></a>

## CQ15. Which descriptive labels cannot be assigned because the required measurements or rules are missing?

**Result.** Two examples are unsupported: “large lesion” needs an individual lesion area and a size threshold; “near the fovea” needs a lesion-to-fovea distance and a proximity threshold. The files have none of the three checked record types.

**SPARQL output**

| Record type | Count |
| --- | --- |
| landmark-relative measurement | 0 |
| lesion measurement | 0 |
| rule condition | 0 |

This prerequisite check counts lesion-level measurements on the four images, landmark-relative measurements, and recorded rule conditions. The ontology does not enumerate a complete vocabulary of candidate descriptive labels.

**Example.** The 1% threshold in CQ7 is a filter on total image-level coverage. It supplies no rule for labelling a single lesion as large.

[Query file](sparql/cq15.rq)

<details>
<summary>SPARQL</summary>

```sparql
PREFIX r: <http://www.semanticweb.org/iraki/ontologies/2026/10/untitled-ontology-5#>

SELECT ?item (COUNT(DISTINCT ?record) AS ?records) WHERE {
  VALUES ?item { "lesion measurement" "landmark-relative measurement" "rule condition" }
  OPTIONAL {
    { ?region r:regionOf ?image ; r:hasMeasurement ?record .
      VALUES ?image { r:iDRiD_01 r:iDRiD_02 r:iDRiD_03 r:iDRiD_04 }
      BIND("lesion measurement" AS ?item) }
    UNION
    { ?record r:relativeToLandmark ?landmark .
      BIND("landmark-relative measurement" AS ?item) }
    UNION
    { ?rule r:hasCondition ?record . BIND("rule condition" AS ?item) }
  }
} GROUP BY ?item ORDER BY ?item
```

</details>

## Assessment links and consistency

Each of the 16 IDRiD assessments had exactly one explicit `assessesImage`, `forFindingType` and `hasStatus` value. For example, `iDRiD_01_MA_Assessment` links to `iDRiD_01`, `Microaneurysm` and `Present`. The [link-count query](assessment-links.rq) returned 16 rows, each with counts of 1, 1 and 1.

HermiT 1.4.3.456 found both exports consistent, with 341 axioms, 221 logical axioms and zero unsatisfiable named classes. Adding `Absent` to image 04’s `Unknown` soft-exudate assessment in a temporary copy produced an inconsistency. The saved assessment has one status. The four synthetic `Demo_` individuals belong to the earlier status tests and are outside the image sample.

## Measurement behind CQ7

The [Python script](../scripts/measure_hard_exudates.py) counted pixels with index 1 in each hard-exudate expert mask. To estimate the visible retinal field, it kept pixels with red intensity above 20 in the matching 4,288 × 2,848 photograph, retained the largest 8-connected component, and filled its enclosed holes. The field outlines were checked against the photographs. All marked hard-exudate pixels fell inside the estimated fields.

| Image | Hard-exudate pixels | Estimated retinal-field pixels | Coverage |
| --- | ---: | ---: | ---: |
| 01 | 113,286 | 8,472,370 | 1.337123% |
| 02 | 135,394 | 8,436,327 | 1.604893% |
| 03 | 301,586 | 8,444,496 | 3.571391% |
| 04 | 5,557 | 9,705,716 | 0.057255% |

Coverage is 100 × marked pixels / estimated retinal-field pixels. Changing the red threshold from 20 to 15 or 25 gave the same two matches at the illustrative 1% cutoff. These are image-level measurements. The cutoff has no clinical interpretation.

[Measurement CSV](hard-exudate-coverage.csv) · [Source photographs and expert masks](https://idrid.grand-challenge.org/Data/)

## Protégé DL queries

| Competency question | DL query | Returned images |
| --- | --- | --- |
| CQ1 | [Haemorrhage and hard exudates present](queries/cq1-both-findings.txt) | 01, 02, 03, 04 |
| CQ4 | [Soft exudates unknown](queries/cq4-unknown-soft-exudates.txt) | 01, 02, 04 |
| CQ6 | [Haemorrhage present](queries/cq6-haemorrhage.txt) / [Any finding present](queries/cq6-any-finding.txt) | Both returned 01, 02, 03, 04 |
| CQ7 | [Unknown soft exudates and hard-exudate coverage above 1%](queries/cq7-hard-exudate-coverage.txt) | 01, 02 |

In the CQ7 DL query, the unknown soft-exudate status identifies the shared profile in this sample because the other three findings are Present in all four images. The SPARQL version spells out all four statuses and also shows the below-cutoff image.
