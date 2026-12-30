# D08 block readiness (2026-12-30)

Required block checks passed. Die-level fill remains with the Chipathon committee.

| Check | Status | Required | Detail |
|---|---|---|---|
| info.project fields | PASS | yes | all readiness fields present |
| export control document exists | PASS | yes | Export_Control_GF_Rev8.2_signed.docx exists |
| info.pins count | PASS | yes | 16 pins listed |
| pin io_type valid for template | NOT RUN | no | template file not found; pin io_types not checked against it |
| analog pins carry secondary_esd | PASS | yes | 14 analog pins; without secondary_esd: none |
| info.pins match routed DEF pins | PASS | yes | identical sets of 16 names |
| routing layers within Metal1-Metal5 | PASS | yes | layers used: ['Metal1', 'Metal2', 'Metal3', 'Metal4', 'Metal5'] |
| info.project.lvs_config names this file | PASS | yes | info says 'lvs_config.json', checked lvs_config.json |
| lvs_config layout and netlist paths exist | PASS | yes | all exist |
| single top cell | PASS | yes | top cells: ['mbg_d08'] |
| top cell name equals GDS file name | PASS | yes | top cell ['mbg_d08'] vs file stem 'mbg_d08' |
| verified GDS is this GDS | PASS | yes | SHA-256 prefix `611275085db9cbcd` matches the layout and verification records |
| PR boundary equals committee DEF DIEAREA | PASS | yes | DEF DIEAREA (0.0, 0.0, 605.0, 1110.0) um; exactly one top-level (0,0) boundary, (0.0, 0.0, 605.0, 1110.0) |
| Zero-area geometry | PASS | yes | Removed one zero-width Metal2 box. All 22 cells and 28 layers are clear. XOR area is 0 µm². |
| Block DRC | PASS | yes | Magic and KLayout each reported 0 violations. KLayout ran all decks except density. |
| LVS | PASS | yes | Netgen matched `mbg-d08_lvs.spice` uniquely with 31/31 top-level devices and 39/39 nets. |
| pex_coupled | PASS | yes | Magic mode 2 extracted 462 C and 0 R. Only the timestamp comment changed. |
| pex_full_rc | FAIL | no | FAIL: Magic PEX stops after its start message (open) [waived: D08 team decisions 2026-11-23: the team owns the block area only; full-RC PEX not pursued; power pads, density fill and wafer.space frame confirmation are handled by the Chipathon committee; post-layout results are scored by the committee testbench; NEURO1B replaces the temperature sensor on temp_out/W12 with the pin name kept] |
| landing_connectivity | PASS | yes | All 124 Metal2 rectangles match the labels for 16 pins in distinct clusters against `D08_BV.def`. |
| post-layout simulation smoke run | NOT RUN | no | See the 2026-12-17 results in `mbg-d08_report.md`. The extracted circuit is unchanged by the zero-area fix. |
| fab DRC MIMTM.10 (issue #210) | NOT RUN | no | fixed and checked locally 2026-12-17; needs the fab's Calibre re-run to confirm |
| lvs through lvs_config.json | NOT RUN | no | needs the $LVS_ROOT flow |
| Full KLayout DRC including density | FAIL | no | 62 density violations before committee fill. Both layouts produced identical reports with 54 DCF.1a markers and one each for DCF.1b, PL.8, M1.4 through M5.4 and MT.3. |
| wafer.space frame decision | PARTIAL | no | no record in the repository of whether the wafer.space frame is targeted [waived: D08 team decisions 2026-11-23: the team owns the block area only; full-RC PEX not pursued; power pads, density fill and wafer.space frame confirmation are handled by the Chipathon committee; post-layout results are scored by the committee testbench; NEURO1B replaces the temperature sensor on temp_out/W12 with the pin name kept] |
| power pad cells (VDD/VSS) in the GDS | PARTIAL | no | no gf180mcu_fd_io__vdd / __vss instances in the top cell; the pad rule is not confirmed [waived: D08 team decisions 2026-11-23: the team owns the block area only; full-RC PEX not pursued; power pads, density fill and wafer.space frame confirmation are handled by the Chipathon committee; post-layout results are scored by the committee testbench; NEURO1B replaces the temperature sensor on temp_out/W12 with the pin name kept] |
| W12 temp_out signal confirmed by organizer | PARTIAL | no | NEURO1B uses temp_out_core; organizer confirmation not recorded [waived: D08 team decisions 2026-11-23: the team owns the block area only; full-RC PEX not pursued; power pads, density fill and wafer.space frame confirmation are handled by the Chipathon committee; post-layout results are scored by the committee testbench; NEURO1B replaces the temperature sensor on temp_out/W12 with the pin name kept] |
| extracted specifications (post-layout) | NOT RUN | no | not part of the readiness gate in this check; see the benchmark report [waived: D08 team decisions 2026-11-23: the team owns the block area only; full-RC PEX not pursued; power pads, density fill and wafer.space frame confirmation are handled by the Chipathon committee; post-layout results are scored by the committee testbench; NEURO1B replaces the temperature sensor on temp_out/W12 with the pin name kept] |
