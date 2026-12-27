<!-- Tool: not recorded (imported from research/investigations/specialists/results/engineering-examples-audit.md) · Model: not recorded · Date: 2026-12-26 -->

# Technical audit of eleven engineering examples (A to K)

Research date: 26 December 2026. Written in British English.

**What this is.** A desk check against codes, official reports, guidance and textbooks. I am an AI system, not an engineer, and I claim no site, laboratory or audit experience. Where I say what an engineer "would object to", I am inferring it from the cited source, not reporting what engineers have told me.

**How to read the citations.** The link comes first and the claim second. "Seen" means I looked at the page itself. "Extract" means I read the source through a text-extraction tool, which can miss tables and figures. Section 6 says which applies to each work and what I could not open.

**Marks.** *My view* and *my inference* are labelled as such. Everything else rests on the linked source.

---

## 1. RISK OVERVIEW

Most serious first.

- **K (sensor labelled "pain"):** calibration links an instrument to a quantity, and "pain" as an output label is a category, so the item confuses calibration with validation.
- **C (cylinders and cubes):** standard-cured specimens check the concrete as supplied, not the strength of the finished column or beam.
- **G (50-year bridges):** 50 years fits much of the older United States stock, but current bridge figures are typically 75, 100 or 120 years depending on the country.
- **F (settlement):** two whole structures on different soils is not in itself differential settlement, and a simply supported beam is not stressed by a support settling.
- **E (failure reports):** "probable cause, not blame" describes certain public investigators, not every report, and some official inquiries have named the engineers at fault.
- **B (safety factors):** the aircraft factor of 1.5 is applied to loads, and NASA engineers say in print that it is not there to cover scatter in material strength.
- **H (optimisation):** stating an objective and constraints is necessary for an optimum to mean anything, but it does not guarantee that there is only one.
- **A (missing reinforcement):** the statement is fair, but it leaves out the main safeguard, which is inspection before the concrete is placed.
- **I (codes and models):** codes change through routine revision as well as after disasters, and I found no figure for how often junior engineers use rules they cannot derive.
- **J (nonconformity reports):** the logic is sound, but audit reports and product reports are different documents and are easily mixed up.
- **D (fatigue):** the statement is correct and needs only the mechanism, a growing crack, to stop it sounding mysterious.

---

## 2. ANSWERS

### Question 1. Technical audit of A to K

| Item | Judgement | Verdict | Confidence |
|---|---|---|---|
| A. Omitted reinforcement | Simplified but fair | Confirmed | High |
| B. Safety factors | Simplified; one point needs correcting | Corrected | High |
| C. Cylinder and cube tests | Inaccurate as worded | Corrected | High |
| D. Metal fatigue | Technically correct | Confirmed | High |
| E. Failure reports | Simplified; too general | Corrected | High |
| F. Settlement | Simplified; mechanism misdescribed | Corrected | High |
| G. Service life, replicas, aesthetics | Mixed: first part inaccurate for current bridges, the rest fair | Corrected | High (service life), medium (rest) |
| H. Optimisation | Correct but incomplete | Corrected | High |
| I. Codes and models | Simplified but fair; one claim unevidenced | Confirmed in part, not found in part | Medium |
| J. Nonconformity reports | Technically correct | Confirmed | High |
| K. Sensor calibration | Inaccurate as worded | Corrected | High |

#### A. Omitted reinforcement in a column

- [IAEA guidebook on non-destructive testing of concrete, 2002](https://www.osti.gov/etdeweb/servlets/purl/20305546): of the cover meter, "The maximum range of the instrument for practical purposes is about 100 mm" (p. 27). It adds that closely spaced bars, laps and transverse steel affect the reading.
- [US Federal Highway Administration page on ground-penetrating radar](https://infotechnology.fhwa.dot.gov/ground-penetrating-radar-locating-reinforcement): accuracy is limited in the lower half of a bridge deck, because the upper mat of bars makes it hard to read. This is evidence about decks, not columns.
- [Ohio Building Code, chapter 17, based on the International Building Code](https://codes.ohio.gov/assets/laws/administrative-code/rules/4101/1/4101$1-17-01_eff_10_15_25.pdf): Table 1705.3 lists "Inspect reinforcement and verify placement", and marks steel reinforcement for periodic special inspection. This is United States practice.
- [CROSS-UK report 906, 2020](https://www.cross-safety.org/uk/safety-information/cross-safety-report/missing-punching-shear-reinforcement-concrete-slabs-906): an engineer on site noticed omitted punching shear reinforcement in a slab that was about to be poured.
- [NIST transcript on Champlain Towers South, June 2026](https://www.nist.gov/disaster-and-failure-studies/video-transcript-nists-technical-findings-ncst-investigation-june-24): in one example, "only two bars in each direction passed over the columns, half the number required". These were bars in a slab, not a column, and the finding came from the investigation after the collapse.

**Likely objection.** The omission should be caught before the pour, so an example in which nobody could have known is weak. A scan also gives an indication to be interpreted. It is not a picture of the bars.

**Only an engineer can judge** whether a given omission in a given column matters, and whether a scan is good enough or the concrete must be opened up.

#### B. Safety factors

- [14 CFR 25.303, United States](https://www.law.cornell.edu/cfr/text/14/25.303): "Unless otherwise specified, a factor of safety of 1.5 must be applied to the prescribed limit load which are considered external loads on the structure."
- [Zipay, Modlin and Larsen, NASA](https://ntrs.nasa.gov/api/citations/20150003482/downloads/20150003482.pdf): in section 3, the ultimate factor "does not cover poor design practice" and "does not cover for statistical material property variations". Material scatter is handled separately, through statistically based allowable strengths.

**Likely objection.** The item gives uncertain material strength as a reason and then uses 1.5 as the example. That pairing is wrong for aircraft on the NASA authors' account. It is right for structural codes that put a separate factor on material strength (see question 2). The second half of the item, that a factor does not rescue a flawed design, is confirmed.

**Only an engineer can judge** whether the margin in a particular design is adequate.

#### C. Concrete cylinder and cube testing

- [ASTM C31/C31M-19, licensed copy posted by the California Department of Transportation](https://dot.ca.gov/-/media/dot-media/programs/construction/documents/policies-procedures-publications/cpd/cpd20-2-attachment-3-astm-c31-c31m-19.pdf): clause 4.2 ties standard-cured specimens to acceptance testing, mixture checks and quality control. Clause 4.3 ties field-cured specimens to questions about the structure, such as when it may be put in service.
- [Minnesota DOT, Laboratory Manual 1407, 2021](https://www.dot.state.mn.us/materials/manuals/laboratory/1407.pdf): of the cylinder strength result, "It is used as an indication of the potential of the materials used in a structure."
- [FHWA-HIF-18-001](https://www.fhwa.dot.gov/PAVEMENT/concrete/trailer/resources/hif18001.pdf): cylinder testing "Measures the strength of concrete delivered to the project."
- [NRMCA, CIP 10, 2014](https://www.nrmca.org/wp-content/uploads/2021/01/10pr.pdf): strength in the structure "will not be equivalent to that measured on standard cylinders and will generally be lower." NRMCA is the United States ready-mixed concrete trade body.

**Likely objection.** The specimen is a sample of the batch, made and cured under controlled conditions. It is not a piece of the element. Mislabelling breaks the link between one result and one pour. It does not show that the pour is bad.

**Only an engineer can judge** what to do about the element once a result is low or cannot be attributed.

#### D. Metal fatigue

- [Anand and Parks, MIT course notes, 2004](https://www.ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/db45866e2fc0cf164d96828936748e8f_lec21_notes.pdf): fatigue is failure under "repeated fluctuating stresses or strains", and in high-cycle fatigue the stress amplitude is typically below the cyclic yield strength.
- [NTSB AAR-19/03, Southwest Airlines flight 1380](https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR1903.pdf): the blade "fractured due to a low-cycle fatigue crack that initiated in the dovetail" (p. viii). The set of fan blades had 32,636 cycles since new (p. 14).

**Likely objection.** Very little. The applied load may be unchanged, but a crack has been growing, so the part is no longer the same part. The same MIT notes say that most ferritic and martensitic steels show an endurance limit, and that aluminium alloy 7075-T6 "does not show a true endurance limit". So "any metal will eventually fail at any stress" would be wrong.

**Only an engineer can judge** the remaining life of a real component, or whether a crack found in service can be tolerated.

#### E. Failure investigation reports

- [49 CFR 831.4, United States](https://www.law.cornell.edu/cfr/text/49/831.4): NTSB investigations are "not conducted for the purpose of determining the rights, liabilities, or blame of any person or entity".
- [Rail Accident Investigation Branch, United Kingdom](https://www.gov.uk/government/organisations/rail-accident-investigation-branch/about): "We are not a prosecuting body and do not apportion blame or liability."
- [Royal Commission, Quebec Bridge Inquiry, Canada, 1908](https://publications.gc.ca/collections/collection_2016/bcp-pco/Z1-1907-5-1-1-eng.pdf): the counter-example. "The failure cannot be attributed directly to any cause other than errors in judgment on the part of these two engineers" (p. 9, finding e). Findings (c) and (d) name them.

**Likely objection.** The rule belongs to particular bodies with particular legal duties. Even the NTSB names firms whose errors it finds causal, as in the Florida International University bridge report (question 5). It stops short of legal liability.

**Only an engineer can judge** how far a report's evidence supports its stated cause, and what a private report prepared for a client or a court would normally say.

#### F. Soil and settlement

- [Crawford, Canadian Building Digest 148, 1972](https://web.mit.edu/parmstr/Public/NRCan/CanBldgDigests/cbd148_e.html): uniform settlement and tilt "do not greatly affect a structure", while differential settlement matters more, and one cause is "local variations in soil compressibility". It also warns that a crack does not by itself prove foundation movement.
- [Delft University of Technology, structural mechanics course](https://oit.tudelft.nl/CEG-mechanics-BSc/NL/statically_inderminate/support_settlement.html): "Support settlements don't influence the force distribution for statically determinate structures."
- [NCHRP Project 12-103 report, United States](https://www.nap.edu/read/25041/chapter/2): it cites AASHTO commentary limits on angular distortion of 0.008 rad for simple spans and 0.004 rad for continuous spans.
- [NIST, 2012](https://www.nist.gov/node/573896): soil–structure interaction analysis "evaluates the collective response of three linked systems: the structure, the foundation, and the soil." The report concerns buildings and earthquakes.

**Likely objection.** Differential settlement happens between the supports of one structure. The example needs one continuous beam whose supports settle unequally, and a twin whose supports do not. "Soil–structure interaction" is a broader term than the item needs.

**Only an engineer can judge** the cause of a real crack.

#### G. Service life, replicas and aesthetics

*Service life*

- [ASCE Infrastructure Report Card, bridges, 2021](https://infrastructurereportcard.org/wp-content/uploads/2020/12/Bridges-2021.pdf): "Most of the country's bridges were designed for a service life of approximately 50 years". This is about the United States.
- [Bridges for Service Life Beyond 100 Years, United States, 2014](https://www.nap.edu/read/22441/chapter/3): the AASHTO rules refer to "the specified 75-year design life".
- [Simon and others, on the second-generation Eurocode for timber bridges](https://www.proceedings.com/content/080/080513-0006open.pdf): "Irrespective of the material employed, bridges should achieve a design service life of 100 years." They cite EN 1990:2023, Table A.2.2, and say countries may deviate. I read EN 1990 only through these authors.
- [CD 350, revision 0, United Kingdom, 2020, now superseded](https://www.standardsforhighways.co.uk/tses/attachments/19858eae-6dd2-4669-90a7-38aa8c85a1dd): Table 7.1 puts bridges in the category "typically >120 years design working life".

*Replicas*

- [Masi, Digrisolo and Santarsiero, 2019](https://www.mdpi.com/1996-1944/12/12/1985): 1,572 cores from 346 public buildings in southern Italy. Strength varied widely inside single buildings, and most buildings with at least five cores had a coefficient of variation above 15%.
- [NIST news release, June 2026](https://www.nist.gov/news-events/news/2026/06/nist-releases-technical-findings-what-caused-2021-partial-collapse): it refers to "the difficulty of recreating concrete that matched what was used in the original building".

These support the claim about replicas. The stronger claim, that no replica is *strictly* identical at the scale of the microstructure, is reasonable, but I found no source stating it as a finding. *My view:* it is a philosophical premise resting on well-documented variability.

*Aesthetics*

- [Wisconsin Department of Transportation, Bridge Manual, chapter 4, January 2026](https://wisconsindot.gov/dtsdManuals/strct/manuals/bridge/ch4.pdf): "The designer makes an aesthetic decision as well as a structural decision when sizing a girder or locating a pier" (p. 4-3). It ranks simplicity, proportion and fit with the surroundings, and says good aesthetics "do not necessarily need to cost much, if any, additional money" (p. 4-2).
- [Maryland State Highway Administration, Aesthetic Bridges, revised 2005](https://www.roads.maryland.gov/OBD/oos-aesthetics-guide.pdf): "it is in these subjective decisions that the differences will be found between what is and is not beautiful." It also says "aesthetics can be evaluated as a criterion with all the others." **This address now returns "File Not Found".** I read a stored copy.

**Likely objection.** A design life is a target used in design, not an expiry date. On aesthetics, if appearance was one of the project's criteria, the two bridges did not meet identical criteria. The example works only if load and cost were the only ones compared.

**Only an engineer can judge** whether two real bridges are equivalent in load and cost, including upkeep.

#### H. Optimisation

- [Martins and Ning, Engineering Design Optimization, publisher's excerpt](https://assets.cambridge.org/97811088/33417/excerpt/9781108833417_excerpt.pdf): "The choice of objective function is crucial for successful design optimization" (p. 10). A poor formulation can give the "right answer to the wrong question" (p. 6). Multi-objective optimisation "does not yield a single design but rather a range of designs" (p. 10).

**Likely objection.** The item implies that defining the problem yields one optimum. It may yield several equally good ones, or none. *My own example:* minimising (x² − 1)² has two equally good answers, x = 1 and x = −1.

**Only an engineer can judge** which objective and constraints are the right ones for a real project.

#### I. Codes and models

- [Hansard, House of Commons, 9 March 1970](https://api.parliament.uk/historic-hansard/commons/1970/mar/09/building-regulations): after the Ronan Point collapse, a minister explained that "buildings of five storeys and above must meet certain requirements designed to guard against progressive collapse" (col. 1076). A member objected that a four-storey building was just as much at risk.
- [NIST, World Trade Center recommendations](https://www.nist.gov/world-trade-center-investigation/recommendations): the recommendations "impact about 37 specific national standards, codes, and practice guidelines or regulations." The page lists changes approved by the International Code Council in 2008 and 2010.
- [Udoeyo, Structural Analysis, open textbook](https://eng.libretexts.org/Bookshelves/Civil_Engineering/Structural_Analysis_(Udoeyo)/01%3A_Chapters/1.01%3A_Introduction_to_Structural_Analysis): in trusses, "members are assumed to be connected at the joints using frictionless pins." It also says that the response predicted by the idealised model must match that of the real structure.
- [Lynch and Norman, 2023](https://arrow.tudublin.ie/cgi/viewcontent.cgi?article=1068&context=sefi2023_respap): 14 interviews with qualified engineers in the United Kingdom and Ireland. The authors conclude that students "must become well-versed in design codes and the origins of these factors". This shows what 14 people think graduates need. It does not measure what graduates know.

**Not found:** any measured rate at which junior engineers apply clauses they cannot derive.

**Likely objection.** "Strictly false" is fair as logic but can sound like "wrong". A model is judged on whether its predictions are good enough, or safely wrong, for the purpose. Structures do not stand by luck in spite of the model. Codes are also revised on a routine cycle.

**Only an engineer can judge** whether an idealisation is safe for a particular structure.

#### J. Nonconformity reports

- [ISO 9001 Auditing Practices Group, documenting a nonconformity, 2016](https://committee.iso.org/files/live/sites/tc176/files/PDF%20APG%20New%20Disclaimer%2012-2023/ISO-TC%20176-TF_APG-DocumentNonconformity.pdf): "There are three parts to a well-documented nonconformity:" the audit evidence, the requirement and the statement of nonconformity. It also says "If there is no audit evidence – there is no nonconformity."
- [European Union Agency for Railways glossary, quoting ISO/IEC 17021-1:2015](https://www.era.europa.eu/era-railway-terminology-collection/nonconformity/term_1/international_standard): a nonconformity is "Non-fulfilment of a requirement".

**Likely objection.** Little to the logic. A report measures something against a requirement, so it cannot also be the test of that requirement. *My inference from the definition.* A quality engineer may add that it does not show the item is unsafe or unusable either, since "use as is" is a recognised outcome (question 4).

**Only an engineer can judge** the seriousness of a real nonconformity and the right disposition.

#### K. Sensor calibration

- [International Vocabulary of Metrology (VIM), clause 2.1, note 1](https://www.iso.org/sites/JCGM/VIM/JCGM_200e_FILES/MAIN_JCGM_200e/02_e.html): "Measurement does not apply to nominal properties." Clause 2.3 defines a measurand as a "quantity intended to be measured", and clause 2.39 defines calibration as relating values from measurement standards to an instrument's indications.
- [VIM, clause 1.30](https://www.iso.org/sites/JCGM/VIM/JCGM_200e_FILES/MAIN_JCGM_200e/01_e.html): a nominal property is one that has no magnitude.
- [Raja and others, revised IASP definition of pain, 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7680716): "Pain cannot be inferred solely from activity in sensory neurons."
- [De Sario and others, review of facial pain detection, 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10215219): in this field "ground truth refers to the labels that are used to train and evaluate pain recognition systems". The review tabulates 15 experimental studies.

**Likely objection.** A device can be perfectly calibrated for pressure, temperature or skin conductance and still print a baseless word. The word comes from a decision rule added afterwards. That rule is trained, or set by a threshold, and then validated against a reference judgement. It is not calibrated.

**The dispute.** Developers of pain recognisers often use a facial-expression score as ground truth. The same review says self-report is "widely considered the gold standard for measuring pain intensity", and that the facial score "does not reflect the experienced pain severity in all cases". The IASP definition treats pain as an experience. *My view:* the IASP position fits a philosophy text better.

**Only an engineer can judge** whether a particular sensing chain has been calibrated and validated well enough for its use.

---

### Question 2. Safety factors across disciplines

**Verdict:** corrected. "Safety factor" is not one idea with one number. **Confidence:** high for the values listed, medium for the summary of what they cover outside aerospace.

#### Terms and typical values

| Field | Usual terms | Typical values | Source |
|---|---|---|---|
| Structural steel, United States, load and resistance factor design (LRFD) | Load factors; resistance factor φ | Resistance: 0.90 (yielding), 0.75 (rupture). Load combination (D dead, L live): 1.2D + 1.6L + 0.5 × roof, snow or rain load | [AISC design cards](https://www.aisc.org/globalassets/aisc/manual/basic-design-value-cards/p325-23aw.pdf); [Udoeyo, citing ASCE 7-16](https://eng.libretexts.org/Bookshelves/Civil_Engineering/Structural_Analysis_(Udoeyo)/01%3A_Chapters/1.02%3A_Structural_Loads_and_Loading_System) |
| Structural steel, United States, allowable strength design (ASD) | Safety factor Ω | About 1.67 (yielding), 2.00 (rupture) | Same AISC cards. They print the allowable coefficients 0.6 and 0.5; I took the reciprocals. The cards' address now returns 404, so check these values against AISC 360-22, which [AISC's site](https://www.aisc.org/aisc/publications/current-standards/aisc-360/) lists as a PDF at no charge |
| Structures, Europe and United Kingdom (Eurocodes) | Partial factors γ, applied separately to actions and materials | Permanent actions 1.35; variable actions 1.50; road traffic 1.35 | [Malakatas, 2013](https://eurocodes.jrc.ec.europa.eu/sites/default/files/2022-06/D1.7Malakatas.pdf); 1.35 and 1.5 also in [The Concrete Centre, 2017](https://concretecentre.com/TCC/media/TCCMediaLibrary/PDF%20attachments/Lecture-1-Intro-and-background.pdf), for the United Kingdom |
| Concrete structures, Europe and United Kingdom | Material partial factors | Concrete 1.5; reinforcement 1.15. Lower values are allowed with tighter quality control | [Institution of Structural Engineers](https://istructe.org/resources/guidance/reduced-reinforcement-material-partial-factors) |
| Large aeroplanes, United States | Limit load, ultimate load, factor of safety | 1.5 on limit load. The structure must carry ultimate load without failure for at least 3 seconds | [14 CFR 25.303](https://www.law.cornell.edu/cfr/text/14/25.303); [14 CFR 25.305](https://www.law.cornell.edu/cfr/text/14/25.305) |
| Human spaceflight, United States | Ultimate factor of safety | 1.4 as the minimum for metallic structures | [Zipay and others, section 5](https://ntrs.nasa.gov/api/citations/20150003482/downloads/20150003482.pdf) |
| Lifting accessories, European Union | "Working coefficient" | Wire rope 5; chain 4; textile slings 7; metal sling components 4, each "as a general rule" | [Directive 2006/42/EC, Annex I, 4.1.2.5](https://legislation.gov.uk/eudr/2006/42/annex/I/division/1/division/n8) |
| Wire rope slings, United States | "Design factor" | 5 in the rated-load tables | [OSHA sling guidance](https://www.osha.gov/safe-sling-use/wire) |

**Regional and dating notes**

- The European aeroplane rules (CS-25) have a matching clause, CS 25.303. I could see only its title in the [EASA contents page](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=66), so I have not confirmed its wording.
- [Germany's Federal Institute for Occupational Safety and Health](https://www.baua.de/EN/Topics/Work-design/Machine-and-operational-safety/Machinery/Machinery-Directive-Revision): Regulation (EU) 2023/1230 takes over from Directive 2006/42/EC on 20 January 2027. I could not open the Regulation, so check that the coefficients carry over before printing them.
- **Do not rank fields by these numbers.** They multiply different things: a load, a strength, or a rope's guaranteed breaking load. *My inference:* 5 for a rope and 1.5 for a wing do not show that ropes are "safer".

#### What the factors cover and do not cover

The clearest published statement I found is for aerospace. [Zipay and others](https://ntrs.nasa.gov/api/citations/20150003482/downloads/20150003482.pdf) say the ultimate factor is **intended to cover** (section 2):

1. accidental in-service loads above the design limit load;
2. deflections above limit load that could threaten the structure;
3. parts that are within tolerance but thinner than the stress analysis assumed.

They say it **does not cover** (section 3):

1. errors in the structural analysis or model;
2. poor design practice;
3. statistical variation in material properties;
4. "process escapes", such as misdrilled holes or out-of-tolerance parts.

In building and bridge codes the split differs, because material uncertainty has its own factor. The Institution of Structural Engineers page above says the standard values assume a normal level of workmanship and inspection.

**A real case where the margin did not help.** [National Bureau of Standards, Hyatt Regency walkways, 1982](https://nvlpubs.nist.gov/nistpubs/Legacy/BSS/nbsbuildingscience143.pdf): the maximum load on a critical connection was "only 31 percent of the ultimate capacity expected of a connection designed under the Kansas City Building Code" (abstract, p. iii). The connection as built fell so far short of the code that the expected margin was not there.

---

### Question 3. Concrete specimens, failures and mislabelling

**Verdict:** corrected. The tests check the concrete supplied, and I found no code clause that says a mislabelled specimen automatically voids a pour. **Confidence:** high for United States practice, low for the detail of EN 12390, which I could not open in full.

#### How specimens are made and tested

| Step | United States | Europe and United Kingdom |
|---|---|---|
| Specimen | Cylinder. A strength test is the average of at least two 6 × 12 in. or three 4 × 8 in. cylinders ([ACI](https://www.concrete.org/frequentlyaskedquestions.aspx?faqid=13)) | "a cube, cylinder or core" ([BS EN 12390-3:2019 preview](https://webstore.ansi.org/preview-pages/BSI/preview_30360097.pdf)) |
| Initial curing | Up to 48 hours at 16 to 27 °C for concrete below 40 MPa ([ASTM C31-19, 10.1.2](https://dot.ca.gov/-/media/dot-media/programs/construction/documents/policies-procedures-publications/cpd/cpd20-2-attachment-3-astm-c31-c31m-19.pdf)) | Covered by EN 12390-2. **Not opened** |
| Final curing | Free water kept on the surfaces at all times, in a tank or moist room (same, 10.1.3.1) | **Not opened** |
| Labelling | "Mark the specimens to positively identify them and the concrete they represent." Mark them again when the moulds come off (same, 9.6) | **Not opened** |
| Record sent to the laboratory | Identification number, location of the concrete, date, time, and name of the person who moulded the specimens, plus fresh-concrete results and curing method (same, 12.1) | **Not opened** |
| Test | Loaded to failure in compression. Minnesota's manual records load, fracture type, defects and age at break ([MnDOT 1407](https://www.dot.state.mn.us/materials/manuals/laboratory/1407.pdf)) | "Specimens are loaded to failure in a compression testing machine" ([same preview](https://webstore.ansi.org/preview-pages/BSI/preview_30360097.pdf)) |
| Usual age | 28 days unless the documents say otherwise ([ACI](https://www.concrete.org/frequentlyaskedquestions.aspx?faqid=13)) | **Not opened** |

**Sampling frequency:** not found in a source I could open.

**A recent change.** [BS EN 206-1:2026, preview](https://webstore.ansi.org/preview-pages/BSI/preview_30493231.pdf): EN 206-1:2026, with parts 2 and 3, supersedes EN 206:2013+A2:2021. Any text that cites "EN 206" should give the edition.

#### When a result is low

These steps are United States practice.

1. **Check the rule.** [ACI, quoting ACI 318-19, 26.12.3.1](https://www.concrete.org/frequentlyaskedquestions.aspx?faqid=13): every average of three consecutive tests must reach the specified strength. No single test may fall more than 500 psi (3.5 MPa) below it, or more than 10% below it when the specified strength is over 5,000 psi. One low cylinder is therefore not automatically a failure.
2. **Check the testing.** [NRMCA, CIP 9](https://www.nrmca.org/wp-content/uploads/2021/01/09pr.pdf): "Almost all deficiencies in handling and testing cylinders will result in a lower measured strength." It also says about one test in 100 will fail through normal variation.
3. **Ask whether the structure is still adequate.** The same document says a single test below the limit calls for this, and that an investigation may be pointless if the strength exceeds what the member needs.
4. **Take cores if needed.** [NRMCA, CIP 10](https://www.nrmca.org/wp-content/uploads/2021/01/10pr.pdf), citing ACI 318: the concrete is considered structurally adequate if three cores average at least 85% of the specified strength and none is below 75%.

NRMCA represents producers, so it has an interest in stressing testing error. The acceptance numbers match those on ACI's own page.

#### When a specimen is mislabelled

- [Minnesota Department of Transportation, 1407](https://www.dot.state.mn.us/materials/manuals/laboratory/1407.pdf): check the identity card against the markings on the cylinder. If they do not match, notify the Lab Supervisor and contact project staff if clarification is needed.
- [NIST Handbook 150-5, 2020](https://nvlpubs.nist.gov/nistpubs/hb/2020/NIST.HB.150-5-2020.pdf): for accredited construction-materials laboratories, clauses 7.4 (handling of test items) and 7.10 (nonconforming work) add nothing to ISO/IEC 17025. I did not open ISO/IEC 17025.

**Not found:** a clause in ASTM, ACI or EN stating a fixed consequence for mislabelling.

*My inference:* if records can restore the identity, the result stands with a note. If not, it cannot be attributed to that pour, and the acceptance evidence has a gap to be filled from companion specimens or from the structure itself. Question 5 in section 7 asks an engineer about this.

---

### Question 4. Nonconformity reports

**Verdict:** confirmed, with one clarification: there are two kinds of report. **Confidence:** high for form and process, medium for the exact ISO 9001 wording, which I could not open.

**Edition.** [ISO](https://www.iso.org/quality-management/iso-9001-2026): ISO 9001:2026 "now replaces ISO 9001:2015", with a transition period for certified organisations. The guidance cited below was written for the 2015 edition.

**The term.** [National Standards Authority of Ireland slides](https://www.nsai.ie/download/certification/Overview-9001-2015-presentation-23-Sep-15-Web-Compatibility-Mode.pdf): for nonconforming outputs under the 2015 edition there is "No requirement for a documented procedure", but there is a requirement to keep documented information. The layout of the form is the organisation's own choice.

#### Fields

| Audit report: a system fails a requirement | Product report: an item fails a requirement |
|---|---|
| Report number, client, site, file number | Report number |
| Function, area or process | Piece mark or part number, quantity, project number |
| Standard and clause number | Clear description of the nonconformance |
| Description, with evidence | Cause code |
| Auditor, auditee's acknowledgement, category, date | Written or issued by, and date |
| Root cause analysis | Disposition, and the action to be performed |
| Correction, with completion date | Inspection signature and date |
| Corrective action, with completion date | Accept or reject after rework or repair |
| Verification of implementation and of effectiveness | Approval signature for "use as is" |
| Close-out date and name | Whether further corrective action is needed |
| [ISO 9001 Auditing Practices Group, Annex A](https://committee.iso.org/files/live/sites/tc176/files/PDF%20APG%20New%20Disclaimer%2012-2023/ISO-TC%20176-TF_APG-DocumentNonconformity.pdf) | [American Institute of Steel Construction sample form](https://www.aisc.org/globalassets/certification/files/nonconformance-sample-form.docx) |

#### Who raises it and who responds

- **Product.** [NASA Ames, APR 8735.3, 2023](https://assets.science.nasa.gov/content/dam/science/cds/ames-directives/documents/APR8735.3.pdf): all personnel must identify and segregate suspect items and notify a manager. A Material Review Board, made up of quality assurance, design engineers and a manager, "controls and dispositions non-conforming products". This is one organisation's rule.
- **Audit.** The auditor writes the report. The audited organisation answers it. [ISO 9001 Auditing Practices Group, review and closing, 2016](https://committee.iso.org/files/live/sites/tc176/files/PDF%20APG%20New%20Disclaimer%2012-2023/ISO-TC%20176-TF_APG-ReviewNonconformity.pdf): the response has three parts, namely correction, analysis of cause, and corrective action. The auditor then verifies it, and "Only once the situation is satisfactory, should the nonconformity be closed."

#### Dispositions

| Disposition | Meaning | Source |
|---|---|---|
| Rework | Corrected so that it fully meets the original requirement | AISC form; NASA |
| Repair | Made functional or acceptable, but may not fully meet the original requirement | AISC form; NASA |
| Use as is | Accepted without correction, with approval | AISC form; NASA |
| Regrade | Assigned to a less demanding use | NASA |
| Return to supplier | Sent back | NASA (listed, not defined) |
| Scrap | Removed from its intended use | AISC form; NASA |

In United States federal contracts, acceptance can carry a price. [FAR 46.407](https://www.law.cornell.edu/cfr/text/48/46.407): where a critical or major nonconformance is accepted, the contracting officer must modify the contract to provide "an equitable price reduction or other consideration."

#### What would look amateur

From the two Auditing Practices Group papers:

- no requirement identified, or no evidence recorded;
- a statement that is not self-explanatory, or that does not point to specific documents;
- softening a real nonconformity into an "observation" or "opportunity for improvement";
- treating a systematic failure as "an accidental one-off occurrence";
- closing on promises, since evidence of completion should show past dates, not future ones.

*My inferences from the forms and definitions above:*

- using "rework" and "repair" as if they meant the same thing;
- writing a verdict on a person ("careless welder") where a finding belongs;
- having the person who raised the report also approve "use as is" alone;
- confusing correction (fix this item) with corrective action (remove the cause).

---

### Question 5. Public failure reports

**Verdict:** confirmed. All three outcomes exist in public reports. **Confidence:** high.

**A warning about words.** The NTSB calls its conclusion a "probable cause" even when the evidence is strong. *My reading:* the phrase does not by itself signal doubt in that setting. I have classified each report by its own wording.

#### (a) A cause stated outright

1. [Royal Commission, Quebec Bridge Inquiry, Canada, 1908](https://publications.gc.ca/collections/collection_2016/bcp-pco/Z1-1907-5-1-1-eng.pdf): "The collapse of the Quebec bridge resulted from the failure of the lower chords in the anchor arm near the main pier. The failure of these chords was due to their defective design" (p. 9, finding a).
2. [Presidential Commission on the Space Shuttle Challenger Accident, United States, 1986, chapter IV](https://www.nasa.gov/history/rogersrep/v1ch4.htm): "the cause of the Challenger accident was the failure of the pressure seal in the aft field joint of the right Solid Rocket Motor." It adds that this was due to "a faulty design unacceptably sensitive to a number of factors."

#### (b) A probable cause

1. [National Bureau of Standards, Hyatt Regency walkways, United States, 1982](https://nvlpubs.nist.gov/nistpubs/Legacy/BSS/nbsbuildingscience143.pdf): "the most probable cause of failure was insufficient load capacity of the box beam-hanger rod connections" (abstract, p. iii). *My view:* this is the best single example, because here "most probable" is a chosen degree of confidence.
2. [NTSB HAR-08/03, I-35W bridge, Minneapolis, 2008](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR0803.pdf): the probable cause was "inadequate load capacity, due to a design error" in the gusset plates at the U10 nodes (p. xiii).
3. [NTSB HAR-19/02, Florida International University bridge, 2019](https://www.ntsb.gov/investigations/accidentreports/reports/har1902.pdf): the probable cause was "the load and capacity calculation errors made by FIGG Bridge Engineers, Inc." (executive summary). It names a firm without ruling on legal liability.

#### (c) Undetermined

1. [Health and Safety Executive overview, Canary Wharf tower crane, London, 21 May 2000](http://www.hse.gov.uk/construction/crane/overview.pdf): after considering several hypotheses, HSE "found no convincing explanation to account for the precise cause of the collapse" (S23). **This address now returns "page not found".** I read a stored copy. A live report of the same finding is at [Vertikal.net, 27 June 2005](https://vertikal.net/en/news/story/1655/hse-publishes-report-on-tower-crane-accident).
2. [NTSB AAR-01/01, United Airlines flight 585, United States, 2001](https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR0101.pdf): it records that the Board's 1992 report "could not identify conclusive evidence to explain the loss of United Airlines flight 585" (p. ix). The 2001 report then gives a probable cause involving the rudder (p. xv), after evidence from other flights. I read the 1992 finding through this later report.

**Why the second case is useful.** The same accident moved from "undetermined" to "probable cause" when new evidence came in. "Undetermined" described the state of the evidence, not a permanent fact about the world.

**A current case that mixes certainty levels.** [NIST, Champlain Towers South, June 2026](https://www.nist.gov/disaster-and-failure-studies/video-transcript-nists-technical-findings-ncst-investigation-june-24): the team identifies where the failure began, yet says "There is no way to know precisely which path these failures took". The full final report was still being written when NIST announced these findings, and I have not found it published.

---

### Question 6. Weakest analogy

**Verdict:** K is the weakest. **Confidence:** high that K is technically wrong as worded, medium that it is the weakest of the eleven, which is *my judgement*.

**Why K.** It uses the vocabulary of metrology (calibration, measurand, reference standard) for something metrology says it does not cover. [The VIM](https://www.iso.org/sites/JCGM/VIM/JCGM_200e_FILES/MAIN_JCGM_200e/02_e.html) is explicit: "Measurement does not apply to nominal properties." An engineering reader could also draw the wrong lesson, that better calibration would make the label "pain" meaningful.

**Close behind.** C, because the claim about the element is wrong but easily fixed. G, because one number needs changing.

**Replacement: a strain-gauge load cell with an "OVERLOAD" light.**

- [Guide to the Measurement of Force, NPL and the Institute of Measurement and Control](https://www.instmc.org/_userfiles/pages/files/npl%20gpg/guide_to_the_measurement_of_force.pdf): in such a cell, strain gauges are bonded to an elastic element, and "the measurement of force is determined from a combination of these individual measurements of strain" (p. 9). It also says "A specification is not the same as a calibration, and is no substitute for one" (p. 4).

There are three separate steps, and only the first is calibration:

1. **Signal to force.** Calibration against a known reference relates the electrical signal to a force.
2. **Force to "OVERLOAD".** Someone sets a threshold. Calibration cannot say whether it is the right one.
3. **"OVERLOAD" to danger.** Whether that force would harm the structure depends on a separate engineering judgement about the structure.

This keeps the philosophical point, that a label does not acquire meaning from the sensor alone, and makes it with standard equipment. The three-step layout is *my own construction* from the cited definitions.

**If the text must keep "pain",** say that the sensor is calibrated for a physical quantity, and that the word "pain" comes from a classification rule which has to be validated against what people report.

---

## 3. DOS AND DON'TS

The sentences in quotation marks in this table are my own illustrations of wording to avoid or use. They are not quotations from anyone. The evidence is in section 2.

| Item | Technical error or oversimplification | Why | Accurate formulation |
|---|---|---|---|
| A | "Nobody can tell once it is poured." | Scanning can find bars within limits, and inspection comes before the pour | "Missing bars usually cannot be seen from the surface. Inspection before the pour is the main safeguard. Afterwards, a cover meter or radar may show the omission, within limits of depth and bar spacing." |
| B | "Aircraft use 1.5 because materials vary." | The factor is applied to limit load. NASA authors say material scatter is handled separately | "In large aeroplanes, the maximum expected (limit) load is multiplied by 1.5. Variation in material strength is dealt with separately, in the strength values used." |
| B | "The bigger the factor, the safer the design." | Factors multiply different things in different fields | "Factors are comparable only within the same design method." |
| C | "The cylinder proves the column's strength." | Standard-cured specimens represent the concrete supplied | "The cylinder or cube shows whether the concrete supplied can reach its specified strength under standard curing." |
| C | "A mislabelled specimen means the pour fails." | What is lost is the link to the pour. No fixed consequence was found in the codes | "If the label is wrong and cannot be corrected from records, the result cannot be used as evidence about that pour." |
| D | "The metal got tired", or "it failed for no reason." | A crack starts and grows under repeated load | "The load was no greater than before. A crack had been growing, so the part was no longer the same." |
| D | "Every metal fails eventually, however small the load." | Many steels show an endurance limit; aluminium alloy 7075-T6 does not show a true one | "Whether there is a stress low enough to be repeated indefinitely depends on the metal and the conditions." |
| E | "Failure reports never assign blame." | True of bodies such as the NTSB and RAIB. The Quebec Bridge commission named two engineers | "Many public safety investigators are required to find causes without determining legal liability." |
| E | "Probable cause means they were not sure." | It is the NTSB's standard term | "Read 'probable cause' as that body uses it, and look for separate statements of confidence." |
| F | "One of two identical beams cracked because its soil was softer." | Uniform settlement does little harm. Uneven settlement stresses a continuous structure, not a simply supported one | "Of two identical continuous beams, one had supports that settled by different amounts. That added stress and cracked it." |
| G | "Bridges are designed for 50 years." | Current figures are commonly 75 years (US), 100 (Eurocode, as reported) or 120 (UK) | "Bridges are designed for a stated life, often 75 to 120 years today and about 50 for many older US bridges." |
| G | "After its design life, a bridge is unsafe." | The figure is a target used in design | "Design life is a planning assumption. Actual life depends on use, upkeep and assessment." |
| G | "The two bridges are equal in every respect except beauty." | Appearance can itself be a project criterion | "The two bridges meet the same load and cost criteria, and those criteria do not settle which looks better." |
| H | "Once you define the objective, there is one best answer." | There may be several optima, none, or a range of trade-offs | "Without an objective and constraints, 'optimal' has no definite meaning. With them, there may be one optimum, several or none." |
| I | "Codes are written in blood." | Failures do prompt changes, but codes are also revised routinely | "Codes are revised on a regular cycle, and some major changes followed failures." |
| I | "The models are false, so engineering is guesswork." | Models are chosen and checked for a purpose | "Every model leaves things out. It is acceptable when its errors are small enough, or on the safe side, for the purpose." |
| J | "The report proves the product is bad", or "the standard is right." | It records only that a requirement was not met | "The report shows that a stated requirement was not met. Whether the item is usable, or the requirement sensible, are separate questions." |
| K | "The sensor was calibrated to detect pain." | Calibration applies to quantities, and "pain" as an output is a category | "The sensor was calibrated for pressure. A separate rule turns the reading into the word 'pain', and that rule needs its own validation." |

---

## 4. DETAILS

1. [ASTM C31-19, 9.6](https://dot.ca.gov/-/media/dot-media/programs/construction/documents/policies-procedures-publications/cpd/cpd20-2-attachment-3-astm-c31-c31m-19.pdf): "Do not mark the removable caps." A concrete cylinder is identified on something that will not come off.
2. [Washington State materials manual, January 2026](https://wsdot.wa.gov/publications/manuals/fulltext/M46-01/R100.pdf): local practice can differ. Here the identification data goes "on the cylinder mold and lid".
3. [ASTM C31-19, 12.1](https://dot.ca.gov/-/media/dot-media/programs/construction/documents/policies-procedures-publications/cpd/cpd20-2-attachment-3-astm-c31-c31m-19.pdf): the information sent to the laboratory includes the name of the person who moulded the specimens.
4. [NRMCA, CIP 9](https://www.nrmca.org/wp-content/uploads/2021/01/09pr.pdf): about one strength test in 100 is expected to miss the criteria through normal variation, even when the mix is right.
5. [MnDOT 1407](https://www.dot.state.mn.us/materials/manuals/laboratory/1407.pdf): the technician records how a cylinder broke, choosing from named types such as cone, cone and split, and columnar.
6. [AISC sample form](https://www.aisc.org/globalassets/certification/files/nonconformance-sample-form.docx): in steel fabrication, "repair" can leave extra holes in a part that still works, while "rework" must bring it fully back to the drawing.
7. [Directive 2006/42/EC, Annex I, 4.1.2.5](https://legislation.gov.uk/eudr/2006/42/annex/I/division/1/division/n8): the general coefficient for a textile sling is 7, higher than the 4 for a chain.
8. [NTSB AAR-19/03, pp. 13–14](https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR1903.pdf): an engine's 24 fan blades were tracked as a set, with hours and cycles since new and cycles since last relubrication.
9. [Zipay and others, section 1](https://ntrs.nasa.gov/api/citations/20150003482/downloads/20150003482.pdf): the 1.5 factor entered United States Air Corps requirements in 1930, and the authors say "there isn't a single origin for the value of 1.5."
10. [Quebec Bridge commission, 1908, p. 10](https://publications.gc.ca/collections/collection_2016/bcp-pco/Z1-1907-5-1-1-eng.pdf): the commissioners said a safe bridge could be built, but with "a considerably larger amount of metal" than would be needed "if our knowledge were more exact." It is an early, plain statement that margin stands in for knowledge.

---

## 5. NEVER

- **Never write that a safety factor of 2 means "it can take twice the load".** The factor may apply to load, strength or both, and it assumes the design and construction are sound. NASA authors list analysis errors and poor design among the things it does not cover ([Zipay and others](https://ntrs.nasa.gov/api/citations/20150003482/downloads/20150003482.pdf)).
- **Never treat the margin as spare capacity.** [OSHA](https://www.osha.gov/safe-sling-use/wire) says slings should not be used with loads above the rated capacities in its tables, and the design factor of 5 is already inside those numbers.
- **Never write that engineers "crush a piece of the building" to test it.** Cylinders and cubes are cast separately from the same concrete. Cores are cut from the structure, and that is a different test ([FHWA](https://www.fhwa.dot.gov/PAVEMENT/concrete/trailer/resources/hif18001.pdf)).
- **Never say one low cylinder condemns a structure.** The ACI rules use averages and a tolerance, and a low result starts an investigation ([ACI](https://www.concrete.org/frequentlyaskedquestions.aspx?faqid=13); [NRMCA](https://www.nrmca.org/wp-content/uploads/2021/01/09pr.pdf)).
- **Never present radar or a cover meter as X-ray vision.** Depth, bar spacing and upper layers of steel all limit what can be found ([IAEA](https://www.osti.gov/etdeweb/servlets/purl/20305546); [FHWA](https://infotechnology.fhwa.dot.gov/ground-penetrating-radar-locating-reinforcement)).
- **Never use "metal fatigue" to mean old or weak metal.** It is progressive damage from repeated loading ([MIT notes](https://www.ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/db45866e2fc0cf164d96828936748e8f_lec21_notes.pdf)).
- **Never treat a crack as proof of settlement.** Foundation movement is one possible cause among others ([Crawford](https://web.mit.edu/parmstr/Public/NRCan/CanBldgDigests/cbd148_e.html)).
- **Never treat "undetermined" as incompetence or a cover-up.** The Canary Wharf overview set out and weighed several hypotheses before saying the evidence did not settle the matter (question 5).
- **Never suggest that meeting the code proves safety, or that breaching it proves danger.** In the Champlain Towers case NIST blamed severe departures from the codes, but also "some limitations in those codes and standards" ([NIST](https://www.nist.gov/news-events/news/2026/06/nist-releases-technical-findings-what-caused-2021-partial-collapse)).
- **Never write that ISO 9001 certifies a product.** It sets requirements for a management system ([ISO](https://www.iso.org/quality-management/iso-9001-2026)).

---

## 6. SOURCES

All opened on 26 December 2026. **Seen** = I viewed the page or page image. **Extract** = read through a text-extraction tool, some of it from the tool's stored copy. For long reports I read the parts cited, not the whole. No DOI is given where I did not see one.

**Dead or failing links.** I opened many of the links, though not all, in a live browser as a last check. Four addresses are dead: the HSE crane overview, the Maryland bridge guide and the two AISC files. One gave a server error: FHWA-HIF-18-001. Three sites timed out, which may be a fault at my end: NASA's report server, the JRC Eurocodes site and ACI. In each case the claim rests on a copy read through the text-extraction tool. Find a working copy of each before you cite it in print.

### Laws, standards and official guidance

| Work | What I opened |
|---|---|
| United States, *14 CFR 25.303, Factor of safety*. Cornell Legal Information Institute. [Link](https://www.law.cornell.edu/cfr/text/14/25.303) | Seen, full section |
| United States, *14 CFR 25.305, Strength and deformation*. Cornell LII. [Link](https://www.law.cornell.edu/cfr/text/14/25.305) | Extract |
| United States, *49 CFR 831.4*. Cornell LII. [Link](https://www.law.cornell.edu/cfr/text/49/831.4) | Extract |
| United States, *FAR 46.407, Nonconforming supplies or services*. Cornell LII. [Link](https://www.law.cornell.edu/cfr/text/48/46.407) | Extract |
| European Union, *Directive 2006/42/EC, Annex I, part 4*, 2006. legislation.gov.uk. [Link](https://legislation.gov.uk/eudr/2006/42/annex/I/division/1/division/n8) | Extract |
| BAuA (Germany), *The new European Machinery Regulation*. [Link](https://www.baua.de/EN/Topics/Work-design/Machine-and-operational-safety/Machinery/Machinery-Directive-Revision) | Seen |
| EASA, *Easy Access Rules for Large Aeroplanes (CS-25)*, 2023 revision. [Link](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=66) | Extract, **contents list only** |
| State of Ohio, *Building Code, chapter 17*, effective 15 October 2025. [Link](https://codes.ohio.gov/assets/laws/administrative-code/rules/4101/1/4101$1-17-01_eff_10_15_25.pdf) | Seen, all four pages. They set out Ohio's changes to the 2021 International Building Code, not the whole chapter |
| ASTM International, *C31/C31M-19, Making and Curing Concrete Test Specimens in the Field*, 2019. Licensed copy on the California DOT site. [Link](https://dot.ca.gov/-/media/dot-media/programs/construction/documents/policies-procedures-publications/cpd/cpd20-2-attachment-3-astm-c31-c31m-19.pdf) | First page seen, rest extract. The pages carry an ASTM copyright notice, so do not redistribute the file |
| BSI, *BS EN 12390-3:2019*. [Preview](https://webstore.ansi.org/preview-pages/BSI/preview_30360097.pdf) | Extract, **free preview only** |
| BSI, *BS EN 206-1:2026*. [Preview](https://webstore.ansi.org/preview-pages/BSI/preview_30493231.pdf) | Extract, **free preview only** |
| JCGM, *International Vocabulary of Metrology*, JCGM 200:2008, hosted by ISO. [Section 1](https://www.iso.org/sites/JCGM/VIM/JCGM_200e_FILES/MAIN_JCGM_200e/01_e.html), [section 2](https://www.iso.org/sites/JCGM/VIM/JCGM_200e_FILES/MAIN_JCGM_200e/02_e.html) | Section 2 seen; section 1 extract. A 2012 version exists that I did not compare |
| National Highways (UK), *CD 350, The design of highway structures*, revision 0, 2020. [Link](https://www.standardsforhighways.co.uk/tses/attachments/19858eae-6dd2-4669-90a7-38aa8c85a1dd) | Extract. **Superseded**; I did not open the current revision |
| ISO, *ISO 9001:2026: What businesses need to know*, 2026. [Link](https://www.iso.org/quality-management/iso-9001-2026) | Seen. An article about the standard, **not the standard** |
| ISO 9001 Auditing Practices Group, *Nonconformity – documenting*, 2016. [Link](https://committee.iso.org/files/live/sites/tc176/files/PDF%20APG%20New%20Disclaimer%2012-2023/ISO-TC%20176-TF_APG-DocumentNonconformity.pdf) | First page seen, rest extract |
| ISO 9001 Auditing Practices Group, *Nonconformity – review and closing*, 2016. [Link](https://committee.iso.org/files/live/sites/tc176/files/PDF%20APG%20New%20Disclaimer%2012-2023/ISO-TC%20176-TF_APG-ReviewNonconformity.pdf) | First page seen, rest extract |
| European Union Agency for Railways, *Terminology: nonconformity*. [Link](https://www.era.europa.eu/era-railway-terminology-collection/nonconformity/term_1/international_standard) | Extract. ISO/IEC 17021-1 read through this page |
| Tighe, J., *ISO 9001:2015 overview* (slides), National Standards Authority of Ireland. [Link](https://www.nsai.ie/download/certification/Overview-9001-2015-presentation-23-Sep-15-Web-Compatibility-Mode.pdf) | Extract |
| Hettenhouser, T. and Rasinski, T., *NIST Handbook 150-5*, NIST, 2020. [Link](https://nvlpubs.nist.gov/nistpubs/hb/2020/NIST.HB.150-5-2020.pdf) | Extract |
| NASA Ames Research Center, *APR 8735.3, Control of Nonconforming Products and Services*, 2023. [Link](https://assets.science.nasa.gov/content/dam/science/cds/ames-directives/documents/APR8735.3.pdf) | Extract |
| American Institute of Steel Construction, *Nonconformance Report sample form*. [Link](https://www.aisc.org/globalassets/certification/files/nonconformance-sample-form.docx) | Extract **from a stored copy; the live address now returns 404** |
| American Institute of Steel Construction, *Basic Design Value Cards* (2022 Specification). [Link](https://www.aisc.org/globalassets/aisc/manual/basic-design-value-cards/p325-23aw.pdf) | Extract **from a stored copy; the live address now returns 404** |
| American Institute of Steel Construction, *Specification for Structural Steel Buildings (ANSI/AISC 360-22)*, 2022. [Web page](https://www.aisc.org/aisc/publications/current-standards/aisc-360/) | Seen, **the web page only, not the specification** |
| American Concrete Institute, *Frequently asked question 13*. [Link](https://www.concrete.org/frequentlyaskedquestions.aspx?faqid=13) | Extract. The site timed out in my browser. **ACI 318-19 read only through this page** |
| NRMCA, *CIP 9, Low Concrete Cylinder Strength*. [Link](https://www.nrmca.org/wp-content/uploads/2021/01/09pr.pdf) | Extract. Trade body; no year seen |
| NRMCA, *CIP 10, Strength of In-Place Concrete*, 2014. [Link](https://www.nrmca.org/wp-content/uploads/2021/01/10pr.pdf) | Extract. Trade body |
| Federal Highway Administration, *Concrete Strength Testing Practices for Acceptance*, FHWA-HIF-18-001. [Link](https://www.fhwa.dot.gov/PAVEMENT/concrete/trailer/resources/hif18001.pdf) | Extract from a stored copy; no date seen. **The address gave a server error when I opened it in a browser** |
| Federal Highway Administration, *Ground-penetrating radar: locating reinforcement*. [Link](https://infotechnology.fhwa.dot.gov/ground-penetrating-radar-locating-reinforcement) | Extract |
| Washington State DOT, *Materials Manual M 46-01, R 100*, January 2026. [Link](https://wsdot.wa.gov/publications/manuals/fulltext/M46-01/R100.pdf) | Extract |
| Minnesota DOT, *Laboratory Manual 1407*. [Link](https://www.dot.state.mn.us/materials/manuals/laboratory/1407.pdf) | Seen. Dated 19 January 2021 |
| OSHA (United States), *Guidance on Safe Sling Use: wire rope slings*. [Link](https://www.osha.gov/safe-sling-use/wire) | Extract |
| International Atomic Energy Agency, *Guidebook on Non-destructive Testing of Concrete Structures*, IAEA-TCS-17, 2002. [Link](https://www.osti.gov/etdeweb/servlets/purl/20305546) | Extract, first part. The radar chapter was not in it |
| Institution of Structural Engineers, *Reduced reinforcement through reduced material partial factors*. [Link](https://istructe.org/resources/guidance/reduced-reinforcement-material-partial-factors) | Seen; no date on the page |
| Wisconsin Department of Transportation, *Bridge Manual, chapter 4: Aesthetics*, January 2026. [Link](https://wisconsindot.gov/dtsdManuals/strct/manuals/bridge/ch4.pdf) | Seen: pp. 4-1 to 4-3 |
| Maryland State Highway Administration, *Aesthetic Bridges*, 1993, revised 2005. [Link](https://www.roads.maryland.gov/OBD/oos-aesthetics-guide.pdf) | Extract **from a stored copy; the live address now returns "File Not Found"** |
| NPL and Institute of Measurement and Control, *Guide to the Measurement of Force*, 1998, reissued 2025. [Link](https://www.instmc.org/_userfiles/pages/files/npl%20gpg/guide_to_the_measurement_of_force.pdf) | Extract |
| Rail Accident Investigation Branch (UK), *About us*. [Link](https://www.gov.uk/government/organisations/rail-accident-investigation-branch/about) | Extract |

### Investigation reports and parliamentary record

| Work | What I opened |
|---|---|
| Holgate, H., Kerry, J. G. G. and Galbraith, J., *Royal Commission: Quebec Bridge Inquiry, Report*, Ottawa, 1908. [Link](https://publications.gc.ca/collections/collection_2016/bcp-pco/Z1-1907-5-1-1-eng.pdf) | Seen: pp. 9 to 11. The link may open a notice first; choose "Continue to publication" |
| National Bureau of Standards, *Investigation of the Kansas City Hyatt Regency Walkways Collapse*, Building Science Series 143, 1982. [Link](https://nvlpubs.nist.gov/nistpubs/Legacy/BSS/nbsbuildingscience143.pdf) | Seen: abstract, p. iii |
| Presidential Commission on the Space Shuttle Challenger Accident, *Report*, vol. 1, ch. IV, 1986. [Link](https://www.nasa.gov/history/rogersrep/v1ch4.htm) | Seen: opening pages and conclusion |
| NTSB, *Collapse of I-35W Highway Bridge*, HAR-08/03, 2008. [Link](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR0803.pdf) | Extract, executive summary, from a stored copy of the Minnesota DOT edition. The link is to the NTSB's own copy, which I opened |
| NTSB, *Pedestrian bridge collapse, Florida International University*, HAR-19/02, 2019. [Link](https://www.ntsb.gov/investigations/accidentreports/reports/har1902.pdf) | Extract, executive summary |
| NTSB, *United Airlines flight 585*, AAR-01/01, 2001. [Link](https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR0101.pdf) | Extract, introduction and executive summary. **The 1992 report was read only through this one** |
| NTSB, *Southwest Airlines flight 1380*, AAR-19/03, 2019. [Link](https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR1903.pdf) | Extract, executive summary and factual section |
| Health and Safety Executive (UK), *Overview: tower crane collapse, Canada Square*, about 2005. [Link](http://www.hse.gov.uk/construction/crane/overview.pdf) | Extract **from a stored copy; the live page now returns 404** |
| Vertikal.net, *HSE publishes report on tower crane accident*, 27 June 2005 (trade journalism). [Link](https://vertikal.net/en/news/story/1655/hse-publishes-report-on-tower-crane-accident) | Extract |
| NIST, *Technical findings on the 2021 partial collapse of Champlain Towers South*, 22 June 2026. [News](https://www.nist.gov/news-events/news/2026/06/nist-releases-technical-findings-what-caused-2021-partial-collapse), [transcript](https://www.nist.gov/disaster-and-failure-studies/video-transcript-nists-technical-findings-ncst-investigation-june-24) | News seen; transcript extract |
| NIST, *World Trade Center Investigation: Recommendations*. [Link](https://www.nist.gov/world-trade-center-investigation/recommendations) | Extract |
| CROSS-UK, *Missing punching shear reinforcement in concrete slabs*, report 906, 2020. [Link](https://www.cross-safety.org/uk/safety-information/cross-safety-report/missing-punching-shear-reinforcement-concrete-slabs-906) | Extract. Anonymous first-person report |
| House of Commons, *Building Regulations debate*, Hansard, 9 March 1970. [Link](https://api.parliament.uk/historic-hansard/commons/1970/mar/09/building-regulations) | Extract |

### Books, papers, courses and reviews

| Work | What I opened |
|---|---|
| Zipay, J. J., Modlin, C. T. and Larsen, C. E., *The Ultimate Factor of Safety for Aircraft and Spacecraft: Its History, Applications and Misconceptions*, NASA, report 20150003482. [Link](https://ntrs.nasa.gov/api/citations/20150003482/downloads/20150003482.pdf) | Extract; no date seen in the text. The site timed out in my browser |
| Anand, L. and Parks, D. M., *Defect-Free Fatigue*, notes for course 2.002, MIT, 2004. [Link](https://www.ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/db45866e2fc0cf164d96828936748e8f_lec21_notes.pdf) | Extract |
| Crawford, C. B., *Foundation Movements*, Canadian Building Digest 148, National Research Council Canada, 1972. [Link](https://web.mit.edu/parmstr/Public/NRCan/CanBldgDigests/cbd148_e.html) | Seen. An old source, used for basic mechanism |
| Delft University of Technology, *Solve structures subjected to support settlement*. [Link](https://oit.tudelft.nl/CEG-mechanics-BSc/NL/statically_inderminate/support_settlement.html) | Extract |
| *Bridge Superstructure Tolerance to Total and Differential Foundation Movements*, NCHRP Project 12-103, National Academies Press. [Link](https://www.nap.edu/read/25041/chapter/2) | Extract, one chapter; authors and date not seen. AASHTO limits read through it |
| *Soil-Structure Interaction for Building Structures*, NIST, 2012. [Link](https://www.nist.gov/node/573896) | **Abstract only** |
| *Bridges for Service Life Beyond 100 Years: Service Limit State Design*, National Academies Press, 2014. [Link](https://www.nap.edu/read/22441/chapter/3) | Extract, one chapter. AASHTO LRFD read through it |
| American Society of Civil Engineers, *2021 Infrastructure Report Card: Bridges*, 2021. [Link](https://infrastructurereportcard.org/wp-content/uploads/2020/12/Bridges-2021.pdf) | Extract |
| Simon, A., Gerold, M., Burkart, H. and Müller, A., *The 2nd Generation of the Eurocode for Timber Bridges*, World Conference on Timber Engineering, Brisbane, 2025. [Link](https://www.proceedings.com/content/080/080513-0006open.pdf) | First page seen, rest extract. **EN 1990 read through these authors** |
| Malakatas, N., *Actions on bridge decks and piers (EN 1991)*, slides, 2013. [Link](https://eurocodes.jrc.ec.europa.eu/sites/default/files/2022-06/D1.7Malakatas.pdf) | Extract. The site timed out in my browser |
| Burridge, J., *Practical Design to Eurocode 2, lecture 1: Introduction, Background and Codes* (slides), The Concrete Centre, 2017. [Link](https://concretecentre.com/TCC/media/TCCMediaLibrary/PDF%20attachments/Lecture-1-Intro-and-background.pdf) | First page seen, rest extract |
| Masi, A., Digrisolo, A. and Santarsiero, G., *Analysis of a Large Database of Concrete Core Tests with Emphasis on Within-Structure Variability*, Materials 12(12), 1985, 2019. DOI [10.3390/ma12121985](https://www.mdpi.com/1996-1944/12/12/1985) | Extract. Italy, 1,572 cores |
| Martins, J. R. R. A. and Ning, A., *Engineering Design Optimization*, Cambridge University Press. [Excerpt](https://assets.cambridge.org/97811088/33417/excerpt/9781108833417_excerpt.pdf) | Extract, **publisher's excerpt only** |
| Udoeyo, F., *Structural Analysis*, open textbook on LibreTexts. [1.1](https://eng.libretexts.org/Bookshelves/Civil_Engineering/Structural_Analysis_(Udoeyo)/01%3A_Chapters/1.01%3A_Introduction_to_Structural_Analysis), [1.2](https://eng.libretexts.org/Bookshelves/Civil_Engineering/Structural_Analysis_(Udoeyo)/01%3A_Chapters/1.02%3A_Structural_Loads_and_Loading_System) | Extract. **ASCE 7-16 read through 1.2** |
| Lynch, L. and Norman, J., *Preparing Structural Engineering Graduates to Increase their Positive Impact*, SEFI 2023. DOI 10.21427/JVGB-RK30. [Link](https://arrow.tudublin.ie/cgi/viewcontent.cgi?article=1068&context=sefi2023_respap) | Extract. Qualitative, 14 interviews, UK and Ireland |
| Raja, S. N. and others, *The revised IASP definition of pain*, Pain 161(9), 1976–1982, 2020. DOI 10.1097/j.pain.0000000000001939. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7680716) | Extract |
| De Sario, G. D. and others, *Using AI to Detect Pain through Facial Expressions: A Review*, Bioengineering 10(5), 548, 2023. DOI 10.3390/bioengineering10050548. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10215219) | Extract. 15 studies tabulated |

### Not opened

I did not read these, in most cases because they are sold or could not be reached, so nothing above should be taken as a direct reading of them:

- the full texts of ISO 9001 (either edition), ISO 9000 and ISO/IEC 17025;
- the full texts of ACI 318, ASTM C39 and ASCE 7;
- the full text of AISC 360-22, which AISC's site lists as a PDF at no charge, through its shop. I did not place an order for it;
- the full texts of EN 1990, EN 206, EN 12390-2 and EN 12390-3;
- the wording of EASA CS 25.303;
- Regulation (EU) 2023/1230;
- the full HSE report on the Canary Wharf crane.

---

## 7. ONLY A PERSON

Six questions, two for each engineer, ready to send as they are.

**To a structural engineer**

1. If you learned after a pour that some reinforcement might be missing from a column, what would you do first, and what would make you decide that scanning was not enough and the concrete had to be opened up?
2. Which rule or factor in the code you use most did you apply for years before you understood where it came from, if any, and did understanding it change how you design?

**To a mechanical engineer**

3. When a part breaks in service under a load it has carried many times before, how do you explain that to someone who is not an engineer, and what do people most often misunderstand?
4. If a device shows a word such as "fault" or "overload" instead of a number, what would you want to know about how that word is produced before you relied on it?

**To a quality engineer**

5. If a test specimen or its paperwork turned out to be mislabelled, what would happen next where you work, who would decide, and when would you treat the result as lost?
6. When you read a nonconformity report written by someone else, what tells you within the first minute that the writer knows the job, and have you ever raised one against a requirement that you thought was itself wrong?
