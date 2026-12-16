### Summary of Deliverables

1. **Primary Deliverable (`output/solution.py`)**: A fully self-contained, deterministic Python script built with `ifcopenshell==0.8.4` and NumPy that reconstructs the data hall coordination background (128 server racks with correct facings, structural columns, CRAHs, PDUs, access floor, containment, and sprinkler grid) and routes all three overhead MEP services (telecom cable tray, power busway, chilled-water pipe including 25.4 mm insulation) clash-free, fully connected, and fully code-compliant.
2. **Generated IFC Model (`output/model.ifc`)**: A strict IFC4 BIM model adhering to the required spatial hierarchy, exact element classes (e.g. racks as `IfcFurniture`/`USERDEFINED`/`"Rack"`), and millimetre project units with placement-matrix translations in millimetres/metres as verified.
3. **Diagnostic Sidecar (`output/reconciliation.json`)**: (Optional side file generated alongside the model) detailing extracted drawing notes, achieved clearances, under-floor vs. overhead lengths, service elevations, and support/drop data.

### Key Results
- **Schema Gate**: Passed IFC4 validation via `ifcopenshell.validate`.
- **Clash Gate**: Zero hard clashes (> 2 mm overlap) across columns, racks, trays, busways, CHW pipes (with insulation), PDUs, and sprinklers.
- **Connectivity Gate**: All three services form fully connected networks reaching their service entries, serving every rack row along ≥ 80% of its length within 2500 mm, and reaching every CRAH within 2500 mm.
- **Code Compliance Gate**: Headroom ≥ 2600 mm, 460 mm clear below sprinkler deflectors with NFPA 13 obstruction rules respected, ≥ 300 mm tray-busway separation, and zero CHW pipes in the 1800 mm dedicated space above PDUs.