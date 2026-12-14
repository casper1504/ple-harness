I have successfully completed the structural design and documentation for the roof deck of Building A, DC-2 Data Centre, and packaged the complete deliverable into `/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`.

### Summary of Deliverables in `submission.zip`

1. **`deck_design.xlsx`**
   - **Zones:** Defines 13 non-overlapping axis-aligned rectangular zones covering the $240\text{ ft} \times 180\text{ ft}$ roof (origin at grid 1-A) net of all framed roof openings (`RO-1`, `RO-2`, `RO-3`), complying strictly with the 6 ft joist/sidelap module and rectangle limits ($\le 14$ rectangles, $\le 2$ gages, $\le 3$ attachment patterns). Uses ex-stock **NORDECK B-36** 22-gage and 20-gage steel deck.
   - **DesignBasis:** Complete key-value parameters including $p_g = 63\text{ psf}$ (SNOW-2026-014), $p_f = 43.66\text{ psf}$, $S_{DS} = 0.44$, $I_e = 1.25$, $R = 3.25$, effective seismic weight $W = 26.73\text{ psf}$, diaphragm design force $F_{px} = 742\text{ kips}$, wind forces ($118\text{ kips}$ X, $152\text{ kips}$ Y), and semi-rigid diaphragm classification.
   - **Drifts:** Full surcharge peaks and bands for `MEP-PH-1` (face W), `SCR-N` (face S), `PARAPET` (face N), and `RTU-1` (face E).
   - **CalcSummary:** Governing scenario (`S02`) and peak demand-to-capacity comparisons for gravity, diaphragm shear, and uplift across all zones.
   - **Diaphragm:** In-plane shear, deflection ($0.45\text{--}0.65\text{ in}$ vs $1.60\text{ in}$ limit), chord forces, and amplified collector forces for lateral scenarios S05–S08 and S10.
   - **BOM:** Quantities in square feet for each gage and total piece counts for support fasteners and sidelap connectors.

2. **`roof_deck_plan.dxf`**
   - Drawn in feet using project grid coordinates, featuring closed `LWPOLYLINE` zones on layer `S-DECK-ZONE` and corresponding `TEXT` zone ID labels on layer `S-DECK-TEXT`, alongside structural framing and opening layers (`S-FRAMING`, `S-OPENING`).

3. **`constraint_register.xlsx`**
   - Sheet `Register` containing 20 governing code and standard clauses (IBC 2024, UFC 3-301-01, EOR-DC-RD-01 Rev 2, LAT-2026-003, SNOW-2026-014, and NORDECK catalogue) with exact numerical values and application scope.

4. **`design_basis.md`**
   - Comprehensive engineering narrative addressing document precedence (transmittal T-118 governing over superseded Rev B/Rev 1 documents), snow drift buildup, wind uplift zones, semi-rigid diaphragm modeling, and procurement constructability constraints.