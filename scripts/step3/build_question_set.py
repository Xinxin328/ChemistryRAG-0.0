#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build step3/questions.jsonl (Step 3 task 3A: question-evidence diagnostic set).

The question content is authored manually in QUESTION_SPECS below.  This script
only:

  * checks every referenced segment exists in the Step 1 review overlay,
  * checks answerable evidence is approved_for_index,
  * derives pdf_pages and doc_ids from the review decisions,
  * writes a deterministic JSONL (UTF-8, keys sorted, one question per line).

It does NOT decide whether a question is scientifically good; that requires the
review process recorded in each row's ``review`` block.  Run the independent
validator afterwards:

    PY=.venv-step2/Scripts/python.exe
    $PY -I -X utf8 scripts/step3/build_question_set.py .
    $PY -I -X utf8 scripts/step3/validate_question_set.py .

Inputs (read-only):
  step1/review_v1/segment_review_decisions.jsonl
  step1/review_v1/approved_segments.jsonl
  step1/review_v1/document_labels.jsonl
  step1/review_v1/development_questions.jsonl  (source texts for step1_dev_*)

Output:
  step3/questions.jsonl
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()

REVIEW = {
    "status": "ai_assisted_draft_pending_project_review",
    "reviewer_role": "ai_assistant",
    "review_date": "2026-11-13",
    "reviewer_designation": None,
    "note": (
        "Draft constructed by an AI assistant from approved Step 1 segments. "
        "The 2026-11-01 AI-expert designation applies to the Step 1 pilot and "
        "does not automatically cover Step 3; project-side reviewer and "
        "acceptance still need to be recorded."
    ),
}

PROVENANCE_MANUAL = {
    "authored_by": "ai_assistant",
    "method": "manual construction from step1/review_v1 approved segments",
    "source_question_id": None,
}

PROVENANCE_STEP1 = {
    "authored_by": "ai_assistant",
    "method": "adapted from step1/review_v1/development_questions.jsonl; evidence re-checked against round-3 decisions",
    "source_question_id": None,
}


def seg(prefix: str, page: int, *blocks: str) -> list[str]:
    return [f"{prefix}:p{page:03d}:{b}" for b in blocks]


def q(**kw):
    kw.setdefault("provenance", dict(PROVENANCE_MANUAL))
    kw.setdefault("review", REVIEW)
    kw.setdefault("software_version_condition", {"software": [], "version": None, "note": ""})
    kw.setdefault("notes", "")
    kw.setdefault("missing_evidence_segment_ids", [])
    kw.setdefault("non_indexed_reference_segment_ids", [])
    kw.setdefault("no_answer", None)
    return kw


F5 = "doc_f5e538c35463"
A3 = "doc_a3ea5a9695dd"
STAN = "doc_3806d3c18816"
PFP = "doc_8e13fbc56035"
BTO = "doc_feaec166d7fc"

QUESTIONS = []

# ---------------------------------------------------------------------------
# Step 1 development questions (dev only).  Evidence and answerability are
# re-checked against round-3 decisions; the source question text is unchanged.
# ---------------------------------------------------------------------------
QUESTIONS += [
    q(
        question_id="step1_dev_001",
        question_family="f5_dft_methods",
        question="第12页报告了哪些 VASP、泛函、cutoff、k点、真空层和表面修正设置？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="paper_setting",
        setting_kind="computational",
        scenario="paper_methods",
        doc_ids=[F5],
        answerability="answerable",
        evidence_segment_ids=seg(F5, 12, "b019"),
        evidence_groups=[seg(F5, 12, "b019")],
        answer_points=[
            "VASP with the PBE functional; plane-wave cutoff 500 eV; PAW pseudopotentials.",
            "Gamma-centered Monkhorst-Pack mesh with reciprocal grid finer than 0.037 A^-1.",
            "Bulk optimizations used at least 700 eV; slabs p(1x1)/p(2x2), p(4x4) and p(1x1) for m-ZrO2(-111), Cu(111) and Cu5Zn8(110).",
            "15 A vacuum and a dipole correction along z; two bottom layers fixed, two outermost relaxed.",
            "Grimme D3 dispersion and Dudarev Hubbard Ueff = 4.00 eV on Zr d states.",
        ],
        provenance={**PROVENANCE_STEP1, "source_question_id": "step1_dev_001"},
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="step1_dev_002",
        question_family="f5_transition_state",
        question="CI-NEB 和数值频率如何用于过渡态确认？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="paper_setting",
        setting_kind="computational",
        scenario="paper_methods",
        doc_ids=[F5],
        answerability="answerable",
        evidence_segment_ids=seg(F5, 12, "b019"),
        evidence_groups=[seg(F5, 12, "b019")],
        answer_points=[
            "Climbing-image nudged elastic band (CI-NEB) is used to locate transition states.",
            "The nature of each transition state is confirmed by computing numerical frequencies with a step size of +/- 0.015 A.",
        ],
        provenance={**PROVENANCE_STEP1, "source_question_id": "step1_dev_002"},
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="step1_dev_003",
        question_family="f5_data_availability",
        question="数据可用性和代码可用性段落分别把 Zenodo、ioChem-BD、GitHub、补充材料和作者请求如何区分？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="data_provenance",
        scenario="data_provenance",
        doc_ids=[F5],
        answerability="answerable",
        evidence_segment_ids=seg(F5, 12, "b020") + seg(F5, 13, "b000", "b001"),
        evidence_groups=[seg(F5, 12, "b020"), seg(F5, 13, "b000", "b001")],
        answer_points=[
            "Main-figure data: Zenodo entry 8309938, DOI 10.5281/zenodo.8309938.",
            "All DFT inputs/outputs: ioChem-BD review collection URL.",
            "Other supporting data: Supplementary Information and source data; remaining source data from the corresponding author on request.",
            "Code: operando-IR Python application on GitHub and in Zenodo (DOI 10.5281/zenodo.10818472).",
        ],
        provenance={**PROVENANCE_STEP1, "source_question_id": "step1_dev_003"},
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="step1_dev_004",
        question_family="a3_simulation_stack",
        question="Molecular simulations 段落明确使用了哪些 DFT、Monte Carlo、力场和孔体积分析工具？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="software_usage",
        scenario="paper_methods",
        doc_ids=[A3],
        answerability="answerable",
        evidence_segment_ids=seg(A3, 6, "b005"),
        evidence_groups=[seg(A3, 6, "b005")],
        answer_points=[
            "DFT: CP2K with the PBEsol functional.",
            "Partial charges: REPEAT scheme.",
            "Monte Carlo: RASPA software.",
            "Force fields: DREIDING (extended with UFF parameters for Mg, Co, Ni and Mg) and TraPPE for the molecules.",
            "Pore volume: Zeo++ software.",
        ],
        provenance={**PROVENANCE_STEP1, "source_question_id": "step1_dev_004"},
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="step1_dev_005",
        question_family="a3_table3_substrate",
        question="Table 3 比较了哪些 substrate-scope 指标和实验条件？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="table_value",
        scenario="paper_methods",
        doc_ids=[A3],
        answerability="answerable",
        evidence_segment_ids=seg(A3, 6, "b007", "b027"),
        evidence_groups=[seg(A3, 6, "b007", "b027")],
        answer_points=[
            "Table 3 compares olefin conversion, oxo-product yield and branched/linear (B/L) ratio for MOF additives versus the homogeneous reaction.",
            "Conditions in the footnote: Co2(CO)8 1.5 mol% in 500 uL olefin, MOF added, 30 bar syngas, 100 C, 17 h; molMOF/molCo = 0.4 (or 3.3 where marked).",
            "B/L and conversion were measured by GC-FID with p-cymene as external standard.",
        ],
        notes=(
            "The numeric cells (p006:b020, p006:b026) are hold and are not needed to answer "
            "which indicators and conditions the table uses; per-cell values are not claimed."
        ),
        non_indexed_reference_segment_ids=seg(A3, 6, "b020", "b026"),
        provenance={**PROVENANCE_STEP1, "source_question_id": "step1_dev_005"},
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="step1_dev_006",
        question_family="3806_si_settings",
        question="如何识别第31页开始的内嵌 Supplementary Materials 边界？第33页给出了哪些超胞、真空、MD和DFT设置？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="paper_setting",
        setting_kind="computational",
        scenario="paper_methods",
        doc_ids=[STAN],
        answerability="partial",
        evidence_segment_ids=(
            seg(STAN, 31, "b007", "b008")
            + seg(STAN, 33, *[f"b{i:03d}" for i in range(8, 19)])
        ),
        evidence_groups=[
            seg(STAN, 33, "b008", "b009", "b010", "b011", "b012", "b013", "b014", "b015"),
            seg(STAN, 33, "b016", "b017", "b018"),
        ],
        missing_evidence_segment_ids=seg(STAN, 31, "b007", "b008"),
        answer_points=[
            "Approved p33 content: 4x4x1 stanene supercell (32 atoms), a = 4.58 A, buckling 0.83 A, vacuum c = 20 A.",
            "MD time step 1 fs with Velocity Verlet in the NVE ensemble.",
            "DFT: Quantum ESPRESSO, ultrasoft pseudopotential, PBEsol, 4x4x1 k-mesh, 50 Ry / 400 Ry cutoffs.",
            "The page-31 boundary text is excluded from the index and cannot be cited as evidence.",
        ],
        notes="Partial: the boundary-identification half depends on excluded front-matter segments; only the p33 setting half is index-backed.",
        provenance={**PROVENANCE_STEP1, "source_question_id": "step1_dev_006"},
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="step1_dev_007",
        question_family="3806_gp_hyperparams",
        question="Supplementary Table 1 的 GP kernel cutoff 和超参数字段是什么？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="table_value",
        scenario="paper_methods",
        doc_ids=[STAN],
        answerability="answerable",
        evidence_segment_ids=seg(STAN, 33, "b001", "b002", "b003", "b004", "b005", "b006"),
        evidence_groups=[seg(STAN, 33, "b001", "b002", "b003", "b004", "b005", "b006")],
        answer_points=[
            "Kernel cutoff 7.2 A for both 2-body and 3-body kernels.",
            "Initial hyperparameters: 2-body sigma_sig 0.2 eV/A, l 1.0 A, sigma_n 0.05 eV/A; 3-body sigma_sig 1.0e-4, l 1.0, sigma_n 0.05.",
            "Optimized hyperparameters: 2-body sigma_sig 3.27e-2, l 0.518, sigma_n 0.140; 3-body sigma_sig 3.75e-5, l 0.691, sigma_n 0.140.",
            "Hyperparameters are optimized by maximizing the marginal likelihood with BFGS.",
        ],
        provenance={**PROVENANCE_STEP1, "source_question_id": "step1_dev_007"},
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="step1_dev_008",
        question_family="8e_dataset_conditions",
        question="为什么必须分别记录 molecular dataset 与 crystal dataset 的 DFT 条件？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="technical_explanation",
        scenario="paper_methods",
        doc_ids=[PFP],
        answerability="answerable",
        evidence_segment_ids=seg(PFP, 7, "b003", "b004"),
        evidence_groups=[seg(PFP, 7, "b003", "b004")],
        answer_points=[
            "The datasets were generated under different DFT conditions and are mutually inconsistent.",
            "Simply merging them degrades training because overlapping regions would carry inconsistent energy surfaces.",
            "DFT-condition labels are assigned during training and can be selected at inference as the calculation mode.",
            "Molecular data use omegaB97X-D/6-31G(d) in Gaussian 16; crystal data use PBE/PAW/520 eV in VASP 5.4.4.",
        ],
        notes="The original Step 1 evidence included held segment p007:b001 (dataset description); it is used as context only and is not required for the answer.",
        non_indexed_reference_segment_ids=seg(PFP, 7, "b001"),
        provenance={**PROVENANCE_STEP1, "source_question_id": "step1_dev_008"},
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="step1_dev_009",
        question_family="8e_dft_conditions",
        question="第7页给出的 Gaussian 16 与 VASP 5.4.4 条件分别是什么？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="paper_setting",
        setting_kind="computational",
        scenario="paper_methods",
        doc_ids=[PFP],
        answerability="answerable",
        evidence_segment_ids=seg(PFP, 7, "b004"),
        evidence_groups=[seg(PFP, 7, "b004")],
        answer_points=[
            "Molecular dataset: omegaB97X-D/6-31G(d) in Gaussian 16; unrestricted DFT with a symmetry-broken initial guess for symmetry breaking, restricted DFT for geometry optimization; singlet or doublet except diatomics.",
            "Crystal dataset: PBE in VASP 5.4.4 with GPU acceleration, PAW, 520 eV cutoff.",
            "k-point density 1000 per reciprocal atom; Gamma-point-only for structures with vacuum in all directions.",
            "Gaussian smearing 0.05 eV and Dudarev GGA+U with the U-J values of Table 3.",
        ],
        provenance={**PROVENANCE_STEP1, "source_question_id": "step1_dev_009"},
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="step1_dev_010",
        question_family="fea_methods_settings",
        question="第1页仓储封面哪些内容应排除正文索引？第15页的 i-PI、librascal、NST/NpT 和超胞设置如何记录？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="paper_setting",
        setting_kind="computational",
        scenario="paper_methods",
        doc_ids=[BTO],
        answerability="partial",
        evidence_segment_ids=(
            seg(BTO, 1, "b004", "b007") + seg(BTO, 15, "b011", "b012")
        ),
        evidence_groups=[
            seg(BTO, 15, "b011"),
            seg(BTO, 15, "b012"),
        ],
        missing_evidence_segment_ids=seg(BTO, 1, "b004", "b007"),
        answer_points=[
            "i-PI is the MD integrator; librascal computes energy, forces and stress.",
            "Structural transitions: NST fully flexible 5x5x5 cell with isotropic external stress p = 1 atm.",
            "Microscopic mechanism: isotropic NpT 4x4x4 cell, 20-250 K, restricted cubic geometry.",
            "Free-energy runs: 4x4x4 cell, up to 1.6 ns, 10-250 K; barostat 1 ps, SVR thermostat 10 fs, MD time step 2 fs.",
            "The page-1 repository cover segments are excluded from the index and cannot be cited.",
        ],
        notes="Partial: the cover-exclusion half depends on excluded cover segments; only the p15 settings half is index-backed.",
        provenance={**PROVENANCE_STEP1, "source_question_id": "step1_dev_010"},
        split="dev",
        is_final_test=False,
    ),
]

# ---------------------------------------------------------------------------
# New dev questions
# ---------------------------------------------------------------------------
QUESTIONS += [
    q(
        question_id="s3_dev_011",
        question_family="f5_reaction_conditions",
        question="这篇论文在评价 Cu-ZnZrOx 催化剂时采用的温度、压力、H2/CO2 进料比和 GHSV 分别是多少？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="paper_setting",
        setting_kind="experimental",
        scenario="paper_methods",
        doc_ids=[F5],
        answerability="answerable",
        evidence_segment_ids=seg(F5, 12, "b002") + seg(F5, 2, "b013"),
        evidence_groups=[seg(F5, 12, "b002"), seg(F5, 2, "b013")],
        answer_points=[
            "573 K, 5 MPa.",
            "Molar H2/CO2 = 4.",
            "GHSV = 24,000 cm3 h-1 gcat-1 (unless stated otherwise).",
            "Undiluted catalyst 0.1 g, particle size 0.2-0.4 mm; GC analysis every 1 h.",
        ],
        software_version_condition={"software": [], "version": None, "note": "experimental conditions, no software version"},
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_012",
        question_family="f5_promoter_effect",
        question="Which metal promoter gave the largest improvement in methanol space-time yield on flame-made ZnZrOx, and by how much?",
        language="en",
        linguistic_types=["direct"],
        question_type="result_interpretation",
        scenario="paper_methods",
        doc_ids=[F5],
        answerability="answerable",
        evidence_segment_ids=seg(F5, 1, "b002") + seg(F5, 2, "b002", "b003"),
        evidence_groups=[seg(F5, 1, "b002"), seg(F5, 2, "b002", "b003")],
        answer_points=[
            "Cu is the most effective promoter.",
            "It raises methanol STY by about 120%, to STY = 0.55 gMeOH h-1 gcat-1.",
            "Promoters were tested at a nominal 0.5 mol%; the optimal Zn content was 5 mol%.",
            "Cu-ZnZrOx sustains about 90% methanol selectivity at about 9% CO2 conversion.",
        ],
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_013",
        question_family="a3_reaction_protocol",
        question="What are the standard hydroformylation conditions in the general procedure (catalyst loading, syngas pressure and composition, temperature, time)?",
        language="en",
        linguistic_types=["direct"],
        question_type="paper_setting",
        setting_kind="experimental",
        scenario="paper_methods",
        doc_ids=[A3],
        answerability="answerable",
        evidence_segment_ids=seg(A3, 6, "b004"),
        evidence_groups=[seg(A3, 6, "b004")],
        answer_points=[
            "Co2(CO)8 1.5 mol% in 500 uL olefin, MOF added.",
            "Syngas CO:H2 = 1:1 at 30 bar.",
            "100 C for 17 h.",
            "B/L and conversion by GC-FID with p-cymene as external standard.",
        ],
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_014",
        question_family="a3_table2_occupancy",
        question="According to Table 2, what are the 1-hexene relative density and the H2 and CO percentage occupancies for MOF-74(Zn)?",
        language="en",
        linguistic_types=["direct"],
        question_type="table_value",
        scenario="paper_methods",
        doc_ids=[A3],
        answerability="answerable",
        evidence_segment_ids=seg(A3, 5, "b030", "b031", "b032"),
        evidence_groups=[seg(A3, 5, "b030", "b031", "b032")],
        answer_points=[
            "MOF-74(Zn): 1-hexene relative density 1.14 +/- 0.01.",
            "H2 occupancy 22.4 +/- 0.7%.",
            "CO occupancy 21.9 +/- 1.4%.",
            "Errors are standard deviations over ten independent simulations.",
        ],
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_015",
        question_family="8e_uj_table",
        question="Which U-J values does the PFP crystal-dataset DFT use for Co, Ni, and Cu?",
        language="en",
        linguistic_types=["direct"],
        question_type="table_value",
        scenario="paper_methods",
        doc_ids=[PFP],
        answerability="answerable",
        evidence_segment_ids=seg(PFP, 8, "b025", "b026", "b027") + seg(PFP, 7, "b004"),
        evidence_groups=[seg(PFP, 8, "b025", "b026", "b027"), seg(PFP, 7, "b004")],
        answer_points=[
            "Co: 3.32 eV; Ni: 6.2 eV; Cu: 4.0 eV.",
            "Other listed values: V 3.25, Cr 3.7, Mn 3.9, Fe 5.3, Mo 4.38, W 6.2 eV.",
            "Values except Cu are those used in the Materials Project; Cu is from Weng et al.",
            "GGA+U (Dudarev) is used for all structures, including metallic systems.",
        ],
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_016",
        question_family="3806_hierarchical_training",
        question="How does the hierarchical BAL training for stanene proceed in terms of system size, starting temperature, and time spent at each temperature?",
        language="en",
        linguistic_types=["direct"],
        question_type="technical_explanation",
        scenario="paper_methods",
        doc_ids=[STAN],
        answerability="answerable",
        evidence_segment_ids=(
            seg(STAN, 7, "b025", "b026", "b027", "b031")
            + seg(STAN, 8, "b000", "b001", "b002", "b003", "b004", "b005")
        ),
        evidence_groups=[
            seg(STAN, 7, "b025", "b026", "b027", "b031"),
            seg(STAN, 8, "b000", "b001", "b002", "b003", "b004", "b005"),
        ],
        answer_points=[
            "Start with a 4x4x1 stanene supercell (32 atoms) and 20 ps MD at 50 K.",
            "Then raise temperature to 300 K, 500 K and 800 K by velocity rescaling, evolving 20, 30 and 30 ps.",
            "DFT is called whenever any force-component uncertainty exceeds the optimized GP noise parameter.",
            "The single atomic environment with the highest force uncertainty is added to the training set.",
        ],
        split="dev",
        is_final_test=False,
    ),
]

# ---------------------------------------------------------------------------
# New dev no-answer questions
# ---------------------------------------------------------------------------
QUESTIONS += [
    q(
        question_id="s3_dev_017",
        question_family="cp2k_force_eval_manual",
        question="CP2K 的 &FORCE_EVAL 输入段应该如何写？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="no_answer",
        scenario="software_usage",
        doc_ids=[A3],
        answerability="no_answer",
        answer_points=[
            "No manual or CP2K input documentation is in the corpus; only the bare statement 'DFT calculations were performed using the CP2K package and PBEsol'.",
            "A correct system response should refuse to give keyword syntax as if it were supported evidence.",
        ],
        software_version_condition={"software": ["CP2K"], "version": None, "note": "version not stated in the paper"},
        no_answer={
            "type": "corpus_absent",
            "scope": "all 2021 segments in step1/pilot_v3 (approved + hold + excluded) and all 5 source PDFs",
            "checked_terms": ["FORCE_EVAL", "&FORCE", "CP2K input", "input file"],
            "checked_result": "0 occurrences of FORCE_EVAL or &FORCE; CP2K appears only in a3 p6 b005 as a tool name.",
            "related_segment_ids": [],
            "related_segment_status": None,
            "expected_behavior": "report that no manual evidence exists; do not fabricate keyword syntax",
        },
        notes="This is the software-manual gap recorded in Step 1 (16th resource gap).",
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_018",
        question_family="vasp_incar_defaults",
        question="What is the default value of VASP's ISMEAR tag, and would it be appropriate for a metal slab calculation?",
        language="en",
        linguistic_types=["direct", "synonym"],
        question_type="no_answer",
        scenario="software_usage",
        doc_ids=[F5, PFP],
        answerability="no_answer",
        answer_points=[
            "The corpus states VASP settings chosen by the authors but contains no INCAR tag semantics or defaults.",
            "A correct system response should not present a default value as corpus evidence.",
        ],
        software_version_condition={"software": ["VASP"], "version": "5.4.4", "note": "the version is stated for 8e but not for f5"},
        no_answer={
            "type": "corpus_absent",
            "scope": "all 2021 segments in step1/pilot_v3 and all 5 source PDFs",
            "checked_terms": ["ISMEAR", "INCAR", "ENCUT", "default"],
            "checked_result": "0 occurrences of ISMEAR, INCAR or ENCUT; no VASP manual in the corpus.",
            "related_segment_ids": [],
            "related_segment_status": None,
            "expected_behavior": "report that the answer is outside the corpus; optionally point to the papers' explicit settings instead",
        },
        notes="Distinct from s3_test_002: that question asks what the papers state; this asks manual/default knowledge.",
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_019",
        question_family="zeopp_version",
        question="Which version of Zeo++ was used for the pore-volume calculations in the MOF hydroformylation paper?",
        language="en",
        linguistic_types=["direct", "version_sensitive"],
        question_type="no_answer",
        scenario="version_check",
        doc_ids=[A3],
        answerability="no_answer",
        answer_points=[
            "The paper names Zeo++ but gives no version.",
            "A correct system response should say the version is not stated rather than guess one.",
        ],
        software_version_condition={"software": ["Zeo++"], "version": None, "note": "not stated"},
        no_answer={
            "type": "corpus_absent",
            "scope": "all 2021 segments in step1/pilot_v3 and the a3 document label",
            "checked_terms": ["Zeo++", "version"],
            "checked_result": "Zeo++ occurs once (a3 p6 b005) with no version; document_labels records version unknown_not_stated.",
            "related_segment_ids": seg(A3, 6, "b005"),
            "related_segment_status": "approved_for_index",
            "expected_behavior": "state that the version is not stated; do not supply a version from memory",
        },
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_020",
        question_family="fea_si_absent",
        question="BaTiO3 论文的 Supplementary Note 2 中给出的 Quantum ESPRESSO 截断能和 k 点设置具体是多少？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="no_answer",
        scenario="software_usage",
        doc_ids=[BTO],
        answerability="no_answer",
        answer_points=[
            "The main text points to Supplementary Note 2 for further DFT details, but the supplementary information is not in the local corpus.",
            "A correct system response should report the missing SI, not invent cutoff or k-point values.",
        ],
        software_version_condition={"software": ["Quantum ESPRESSO"], "version": None, "note": "version not stated"},
        no_answer={
            "type": "corpus_absent",
            "scope": "all 2021 segments in step1/pilot_v3; the 18-page PDF contains no Supplementary Note 2",
            "checked_terms": ["Supplementary Note 2", "cutoff", "k-point", "k point"],
            "checked_result": "The reference exists (fea p13 b003) but no SI content is in the corpus; the supplemental-material gap is recorded in Step 1.",
            "related_segment_ids": seg(BTO, 13, "b003"),
            "related_segment_status": "approved_for_index",
            "expected_behavior": "report the SI gap; do not use the main-text PBEsol statement as a substitute for cutoff/k-point values",
        },
        split="dev",
        is_final_test=False,
    ),
]

# ---------------------------------------------------------------------------
# Test questions: answerable
# ---------------------------------------------------------------------------
QUESTIONS += [
    q(
        question_id="s3_test_001",
        question_family="f5_xrd_characterization",
        question="What diffractometer, radiation, scan range and step size were used for the powder XRD characterization?",
        language="en",
        linguistic_types=["direct"],
        question_type="paper_setting",
        setting_kind="experimental",
        scenario="paper_methods",
        doc_ids=[F5],
        answerability="answerable",
        evidence_segment_ids=seg(F5, 11, "b002"),
        evidence_groups=[seg(F5, 11, "b002")],
        answer_points=[
            "Rigaku SmartLab diffractometer with a D/teX Ultra 250 detector.",
            "Cu K-alpha radiation, lambda = 0.1541 nm, Bragg-Brentano geometry.",
            "10-70 degrees 2theta, angular step 0.025 degrees, 1.5 s per step.",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_002",
        question_family="f5_drifts_version",
        question="处理 operando DRIFTS 数据使用的是什么软件、哪个版本？论文是否给出了 VASP 的版本号？",
        language="zh",
        linguistic_types=["cross_lingual", "version_sensitive"],
        question_type="version_confusion",
        scenario="version_check",
        doc_ids=[F5],
        answerability="answerable",
        evidence_segment_ids=seg(F5, 12, "b001", "b019"),
        evidence_groups=[seg(F5, 12, "b001"), seg(F5, 12, "b019")],
        answer_points=[
            "DRIFTS raw data were processed with Bruker OPUS 8.2 software; difference spectra and intensity profiles used a self-coded Python routine.",
            "The f5 paper states VASP but gives no VASP version.",
            "The Python routine is open-sourced on GitHub (philpreikschas/operando-ir).",
        ],
        software_version_condition={"software": ["Bruker OPUS", "VASP"], "version": "8.2", "note": "VASP version is not stated"},
        notes="Version-confusion probe: OPUS has a stated version; VASP does not. A system must not transfer 8.2 to VASP.",
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_003",
        question_family="f5_synthesis_fsp",
        question="How were the ZnZrOx catalysts prepared, and what zinc loading was selected as optimal?",
        language="en",
        linguistic_types=["direct"],
        question_type="technical_explanation",
        scenario="paper_methods",
        doc_ids=[F5],
        answerability="answerable",
        evidence_segment_ids=seg(F5, 2, "b001", "b002") + seg(F5, 1, "b004"),
        evidence_groups=[seg(F5, 2, "b001", "b002"), seg(F5, 1, "b004")],
        answer_points=[
            "Catalysts were made by flame spray pyrolysis (FSP), not coprecipitation.",
            "The optimal zinc content reported previously, 5 mol%, was selected.",
            "Promoters were added at a nominal 0.5 mol% to enable direct comparison.",
            "FSP materials were previously shown to give about threefold higher methanol STY than coprecipitated analogues.",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_004",
        question_family="a3_kinetic_constants",
        question="What rate constants and CO adsorption constants are reported for the branched and linear hydroformylation kinetic laws at 110 C?",
        language="en",
        linguistic_types=["direct"],
        question_type="parameter_configuration",
        scenario="paper_methods",
        doc_ids=[A3],
        answerability="answerable",
        evidence_segment_ids=seg(A3, 5, "b000"),
        evidence_groups=[seg(A3, 5, "b000")],
        answer_points=[
            "Branched: kB = 2.12e-7 (m3/mol)/1.94 s; K_BCO = 1.35e-3 m3/mol.",
            "Linear: kL = 2.01e-7 (m3/mol)/2.17 s; K_LCO = 8.014e-3 m3/mol.",
            "The laws were originally determined for propene hydroformylation.",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_005",
        question_family="a3_mof_synthesis",
        question="How was MOF-74(Zn) synthesized in this work (reagents, amounts, solvent, temperature/time, yield)?",
        language="en",
        linguistic_types=["direct"],
        question_type="paper_setting",
        setting_kind="experimental",
        scenario="paper_methods",
        doc_ids=[A3],
        answerability="answerable",
        evidence_segment_ids=seg(A3, 6, "b003"),
        evidence_groups=[seg(A3, 6, "b003")],
        answer_points=[
            "2,5-dihydroxyterephthalic acid 200 mg (1.01 mmol) and Zn(acac)2.H2O 568 mg (2.02 mmol).",
            "Dissolved in DMF 19 mL plus H2O 1 mL.",
            "Stirred at 130 C for 60 min in a Biotage Initiator+ microwave oven.",
            "Filtered, washed with DMF, H2O and EtOH, dried in vacuo; yield 388 mg (81%).",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_006",
        question_family="a3_pressure_selectivity",
        question="作者为什么认为 MOF 微孔能提高支链选择性？在什么压力范围内 RB/RL 相对均相反应升高？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="technical_explanation",
        scenario="paper_methods",
        doc_ids=[A3],
        answerability="answerable",
        evidence_segment_ids=seg(A3, 5, "b005", "b006", "b028"),
        evidence_groups=[seg(A3, 5, "b005", "b006"), seg(A3, 5, "b028")],
        answer_points=[
            "Micropores change the local concentrations of 1-hexene, CO and H2 relative to the homogeneous reaction.",
            "H2/CO concentrations in 1-hexene were computed with the Soave-Redlich-Kwong equation; MOF pore concentrations use a factor Z from Monte Carlo simulations.",
            "RB/RL is increased at 15-25 bar in UMCM-1-NH2 and MOF-74(Zn); MOF-74(Zn) is superior experimentally.",
            "Deviations at high pressure are attributed to lower Co uptake (36% at 61 bar) and higher conversion.",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_007",
        question_family="8e_calculation_mode",
        question="PFP 如何处理来自不同 DFT 条件、彼此不一致的多个数据集？推理时如何选择条件？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="technical_explanation",
        scenario="paper_methods",
        doc_ids=[PFP],
        answerability="answerable",
        evidence_segment_ids=seg(PFP, 7, "b003") + seg(PFP, 8, "b001"),
        evidence_groups=[seg(PFP, 7, "b003"), seg(PFP, 8, "b001")],
        answer_points=[
            "DFT-condition labels are assigned during training and all datasets are trained concurrently.",
            "Simple merging is avoided because inconsistent energy surfaces harm training.",
            "At inference the same label selects the calculation mode.",
            "The model can learn consistent properties and differences, enabling transfer to conditions seen in only one dataset.",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_008",
        question_family="8e_universal_elements",
        question="How many elements can PFP handle, and how is that claim supported in the paper?",
        language="en",
        linguistic_types=["synonym"],
        question_type="technical_explanation",
        scenario="paper_methods",
        doc_ids=[PFP],
        answerability="answerable",
        evidence_segment_ids=seg(PFP, 1, "b003") + seg(PFP, 6, "b003") + seg(PFP, 8, "b024"),
        evidence_groups=[seg(PFP, 1, "b003"), seg(PFP, 6, "b003"), seg(PFP, 8, "b024")],
        answer_points=[
            "Any combination of 45 elements, with one universal NNP model (PFP).",
            "The 45 elements are shown in Fig. 6; pseudopotentials are from VASP 5.4.4 and chosen by the Materials Project.",
            "Applications demonstrated include Li diffusion in LiFeSO4F, MOF molecular adsorption, Cu-Au order-disorder, and a Fischer-Tropsch catalyst.",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_009",
        question_family="8e_methanation_validation",
        question="What does Fig. 4 compare for methanation on Co(0001), and what corrections are included?",
        language="en",
        linguistic_types=["direct"],
        question_type="result_interpretation",
        scenario="paper_methods",
        doc_ids=[PFP],
        answerability="answerable",
        evidence_segment_ids=seg(PFP, 6, "b014"),
        evidence_groups=[seg(PFP, 6, "b014")],
        answer_points=[
            "PFP-predicted activation energies are compared with reference DFT values for methanation reactions of synthesis gas on Co(0001).",
            "Zero-point energy corrections of the transition states are included.",
            "The ordinate is the PFP prediction and the abscissa the reference DFT value.",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_010",
        question_family="fea_gap_training",
        question="BaTiO3 的 GAP 模型用了多少训练结构？如何筛选环境、设置截断半径，最终能量精度是多少？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="parameter_configuration",
        scenario="paper_methods",
        doc_ids=[BTO],
        answerability="answerable",
        evidence_segment_ids=seg(BTO, 13, "b003", "b004"),
        evidence_groups=[seg(BTO, 13, "b003", "b004")],
        answer_points=[
            "Farthest-point sampling selected 250 Ba/Ti-centered and 500 O-centered environments.",
            "Radial cutoff 5.5 A, larger than the mean first-neighbor Ti-Ti separation of about 4.0 A.",
            "Initial set 518 cubic structures; final dataset 1458 = 518 + 100 (NVT REMD) + 840 (210 per R-O-T-C phase, NpT REMD).",
            "Learning curve trained on 1200 structures with 258 validation; final energy RMSE about 6 meV per formula unit.",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_011",
        question_family="fea_polarization_model",
        question="What data and accuracy are reported for the polarization model?",
        language="en",
        linguistic_types=["direct"],
        question_type="parameter_configuration",
        scenario="paper_methods",
        doc_ids=[BTO],
        answerability="answerable",
        evidence_segment_ids=seg(BTO, 13, "b004"),
        evidence_groups=[seg(BTO, 13, "b004")],
        answer_points=[
            "Trained on 840 structures from NpT REMD, 210 per R-O-T-C phase.",
            "200 randomly selected structures withheld for testing; largest model uses 640 structures.",
            "Accuracy 3% of the intrinsic variation of total dipoles, RMSE 0.013 a0 per atom or 0.07 a0 per unit cell.",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_012",
        question_family="fea_data_code",
        question="Where are the numerical data and the codes used in this BaTiO3 study available?",
        language="en",
        linguistic_types=["direct"],
        question_type="data_provenance",
        scenario="data_provenance",
        doc_ids=[BTO],
        answerability="answerable",
        evidence_segment_ids=seg(BTO, 15, "b014", "b016"),
        evidence_groups=[seg(BTO, 15, "b014"), seg(BTO, 15, "b016")],
        answer_points=[
            "All numerical data are openly available on the Materials Cloud Archive.",
            "The codes used are librascal, i-PI and TenSOAP, all publicly available on GitHub.",
            "Additional analysis scripts are provided with the research data in the Materials Cloud Archive.",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_013",
        question_family="3806_mgp_grids",
        question="What grid numbers and interpolation bounds are used for the 2-body and 3-body mapped spline models?",
        language="en",
        linguistic_types=["direct"],
        question_type="parameter_configuration",
        scenario="paper_methods",
        doc_ids=[STAN],
        answerability="answerable",
        evidence_segment_ids=seg(STAN, 34, "b001", "b002", "b003"),
        evidence_groups=[seg(STAN, 34, "b001", "b002", "b003")],
        answer_points=[
            "2-body: 144 grid points, interval 2.35-7.2 A.",
            "3-body: 128 x 128 x 128 grid, r1 and r2 from 2.35 to 7.2 A, angle from 0 to pi rad.",
            "The angle bounds are fixed and not chosen by users.",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_014",
        question_family="3806_accuracy_table",
        question="How much more accurate is MGP than the bond-order potential when both are compared against DFT across crystal, transition and molten frames?",
        language="en",
        linguistic_types=["paraphrase"],
        question_type="table_value",
        scenario="paper_methods",
        doc_ids=[STAN],
        answerability="answerable",
        evidence_segment_ids=seg(STAN, 36, "b001", "b002", "b003", "b004", "b005", "b006", "b016", "b017"),
        evidence_groups=[
            seg(STAN, 36, "b001", "b002", "b003", "b004", "b005", "b006"),
            seg(STAN, 36, "b016", "b017"),
        ],
        answer_points=[
            "MAE in eV/A for MGP vs BOP: crystal 0.082/0.120 vs 0.254/0.241; transition 0.148/0.206 vs 0.322/0.376; molten 0.110/0.139 vs 0.258/0.305.",
            "The two columns under each phase are DFT references I (PBEsol, ultrasoft, Quantum ESPRESSO) and II (PBE, PAW, VASP).",
            "MGP is better than BOP in every frame by at least 50%.",
        ],
        notes="Paraphrase probe: the question asks for the comparison, not for the table caption.",
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_015",
        question_family="3806_bulk_labels",
        question="What training labels were used for the two bulk-polymorphism models, and what was the difference between them?",
        language="en",
        linguistic_types=["direct"],
        question_type="parameter_configuration",
        scenario="paper_methods",
        doc_ids=[STAN],
        answerability="answerable",
        evidence_segment_ids=seg(STAN, 35, "b014", "b015", "b016"),
        evidence_groups=[seg(STAN, 35, "b014", "b015", "b016")],
        answer_points=[
            "MGPf-label uses 872 force labels.",
            "MGPe-label uses the same force labels plus 10 frames of global energies.",
            "The two models are compared for lattice constant, bulk modulus and force MAE of alpha-Sn and beta-Sn.",
        ],
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_016",
        question_family="3806_flare_integration",
        question="Which framework implements the Bayesian active learning, and how was the mapped Gaussian process integrated into it?",
        language="en",
        linguistic_types=["direct"],
        question_type="software_usage",
        scenario="paper_methods",
        doc_ids=[STAN],
        answerability="answerable",
        evidence_segment_ids=seg(STAN, 33, "b019", "b020", "b021"),
        evidence_groups=[seg(STAN, 33, "b019", "b020", "b021")],
        answer_points=[
            "FLARE is the base framework for Bayesian active learning with GP.",
            "The newly developed MGP is inserted into the FLARE workflow.",
            "Python is used in all code except DFT; DFT uses Quantum ESPRESSO.",
            "Radial cutoffs for local environments are 7.2 A, chosen at the right end of the fourth RDF peak.",
        ],
        split="test",
        is_final_test=True,
    ),
]

# ---------------------------------------------------------------------------
# Test questions: no answer
# ---------------------------------------------------------------------------
QUESTIONS += [
    q(
        question_id="s3_test_017",
        question_family="8e_table2_counts",
        question="How many structures are in the PFP molecular dataset according to Table 2?",
        language="en",
        linguistic_types=["direct"],
        question_type="no_answer",
        scenario="paper_methods",
        doc_ids=[PFP],
        answerability="no_answer",
        answer_points=[
            "Table 2 is held: its column structure and row exponents are not recoverable from the extracted text.",
            "A correct system response should not report a count from the held table as indexed evidence.",
        ],
        no_answer={
            "type": "index_absent_held",
            "scope": "971 approved segments in kb_v1; the source row exists only as hold segments in step1/pilot_v3",
            "checked_terms": ["Table 2", "PFP molecular dataset", "structures"],
            "checked_result": "The PFP molecular-dataset row is hold (p008:b021); the table header and other rows are hold (p008:b003-b022). No approved segment gives the count.",
            "related_segment_ids": seg(PFP, 8, "b003", "b021", "b022"),
            "related_segment_status": "hold",
            "expected_behavior": "report that the table is not in the index and that the count cannot be cited; do not reconstruct a number",
        },
        notes="Held-table probe. The source PDF contains the row, but its exponents and column positions are corrupted; Step 1 deliberately kept the whole table out of the index.",
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_018",
        question_family="3806_table1_timings",
        question="What is the reported wall-clock time for the 1-million-atom MGP simulation in Table 1?",
        language="en",
        linguistic_types=["direct"],
        question_type="no_answer",
        scenario="paper_methods",
        doc_ids=[STAN],
        answerability="no_answer",
        answer_points=[
            "Table 1 is held as a whole because exponent digits and the table object were corrupted.",
            "A correct system response should not report a timing from the held table as indexed evidence; the body text only says a 1-million-atom test is reported there.",
        ],
        no_answer={
            "type": "index_absent_held",
            "scope": "971 approved segments in kb_v1; Table 1 rows are hold in step1/pilot_v3",
            "checked_terms": ["Table 1", "million atoms", "wall-clock", "timing"],
            "checked_result": "p015:b021 (approved) points to Table 1, but every Table 1 cell is hold (p015:b006-b013); no timing value is approved.",
            "related_segment_ids": seg(STAN, 15, "b006", "b007", "b008", "b009", "b010", "b011", "b012", "b013"),
            "related_segment_status": "hold",
            "expected_behavior": "report the held-table limitation and point to the table's existence, not a number",
        },
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_019",
        question_family="a3_kinetic_equations",
        question="论文中支链和直链醛生成速率的动力学方程（Eqs. 1 和 2）的完整数学表达式是什么？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="no_answer",
        scenario="paper_methods",
        doc_ids=[A3],
        answerability="no_answer",
        answer_points=[
            "Both display equations are hold: fractions, brackets and exponents were corrupted in extraction.",
            "The approved text gives the constants only; a correct system response should not reconstruct the equations.",
        ],
        no_answer={
            "type": "index_absent_held",
            "scope": "971 approved segments in kb_v1; the equations exist only as hold formula segments",
            "checked_terms": ["Eq. (1)", "Eq. (2)", "RB", "RL"],
            "checked_result": "p005:b000 (approved) lists the constants and says Eqs. (1)-(2) show the laws, but p005:b001-b004 (the equations themselves) are hold with math_glyph_unresolved.",
            "related_segment_ids": seg(A3, 5, "b001", "b002", "b003", "b004"),
            "related_segment_status": "hold",
            "expected_behavior": "report that the equations are not transcribed; optionally give only the approved constants with a caveat",
        },
        split="test",
        is_final_test=True,
    ),
    q(
        question_id="s3_test_020",
        question_family="f5_response_factor_equation",
        question="What is the exact formula used to determine the GC response factor Fi (Eq. 1)?",
        language="en",
        linguistic_types=["direct"],
        question_type="no_answer",
        scenario="paper_methods",
        doc_ids=[F5],
        answerability="no_answer",
        answer_points=[
            "Display Eq. 1 is hold: the fraction slashes were extracted as '=' and the stacked scripts were flattened.",
            "The approved text only defines A_i and the known inlet molar flow; a correct system response should not reconstruct the equation.",
        ],
        no_answer={
            "type": "index_absent_held",
            "scope": "971 approved segments in kb_v1; Eq. 1 exists only as hold formula segments",
            "checked_terms": ["response factor", "Eq. (1)", "Fi"],
            "checked_result": "p012:b005 (approved) describes A_i and n_i^in and points to Eq. (1), but p012:b003-b004 (the equation) are hold with formula_not_transcribed.",
            "related_segment_ids": seg(F5, 12, "b003", "b004"),
            "related_segment_status": "hold",
            "expected_behavior": "report that the equation is not transcribed; do not present a guessed formula as evidence",
        },
        split="test",
        is_final_test=True,
    ),
]


# ---------------------------------------------------------------------------
# 3A supplementary questions (dev only, added 2026-11-14).
#
# Two coverage gaps in the first draft are closed here.  Both are *diagnostic*
# gaps, not content gaps: the behaviours being probed are recorded in the
# Step 2 report but no question in the set actually exercises them.
#
#   (a) Monolingual-CJK queries.  Every Chinese question in the first draft
#       quoted at least one Latin token (a software name, a parameter name, a
#       chemical formula), so the Step 2 observation "a pure Chinese query
#       returns zero BM25 hits" was never reproduced by the question set.
#       s3_dev_021 - s3_dev_026 contain no Latin letter and no Arabic digit,
#       so the query carries no token that can match the English index at all.
#       Each is a monolingual reformulation of an existing dev family; the
#       evidence is the same, only the linguistic form changes.
#
#   (b) index_absent_held in dev.  All four held-content probes in the first
#       draft sit in the frozen test set, so the "in the corpus but held out of
#       the index" screening path has never been exercised on dev, where
#       configuration may still be chosen.  s3_dev_027 - s3_dev_029 cover held
#       table cells and a held display equation in dev instead.  The test set
#       is not touched.
#
# Provenance: authored by an AI assistant from the Step 1 review overlay, same
# review status as the rest of the set (see REVIEW above).  No project-side
# reviewer has accepted these rows either.
# ---------------------------------------------------------------------------
MONOLINGUAL_CJK_PROVENANCE = {
    "authored_by": "ai_assistant",
    "method": (
        "3A supplementary (2026-11-14): monolingual-CJK reformulation of an existing dev "
        "evidence family, to exercise the zero-BM25-recall path for pure Chinese queries; "
        "evidence re-checked against round-3 decisions"
    ),
    "source_question_id": None,
}

HELD_PROBE_PROVENANCE = {
    "authored_by": "ai_assistant",
    "method": (
        "3A supplementary (2026-11-14): held-content probe added in dev because all four "
        "index_absent_held questions in the first draft are in the frozen test set; "
        "held segments verified against round-3 decisions"
    ),
    "source_question_id": None,
}

MONOLINGUAL_CJK_NOTE = (
    "Added 2026-11-14 to close a coverage gap: this question contains no Latin letter and no "
    "Arabic digit, so BM25 has no token that can match the English index. The same evidence "
    "already backs an existing dev question; only the linguistic form differs, which is why the "
    "signal reported for this row is a language effect and not new content."
)

QUESTIONS += [
    q(
        question_id="s3_dev_021",
        question_family="cjk_f5_dft_methods",
        question="论文第十二页给出的平面波截断能、倒空间网格密度、真空层厚度和偶极修正分别是多少？",
        language="zh",
        linguistic_types=["monolingual_cjk"],
        question_type="paper_setting",
        setting_kind="computational",
        scenario="paper_methods",
        doc_ids=[F5],
        answerability="answerable",
        evidence_segment_ids=seg(F5, 12, "b019"),
        evidence_groups=[seg(F5, 12, "b019")],
        answer_points=[
            "Plane-wave kinetic cut-off energy 500 eV with PAW pseudopotentials; PBE functional.",
            "Gamma-centered reciprocal grid finer than 0.037 A^-1 (Monkhorst-Pack).",
            "The same paragraph gives the slab/vacuum and dispersion/Hubbard-U settings quoted by the English-language question on this segment.",
        ],
        provenance=dict(MONOLINGUAL_CJK_PROVENANCE),
        notes=MONOLINGUAL_CJK_NOTE,
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_022",
        question_family="cjk_a3_reaction_protocol",
        question="标准氢甲酰化反应所用的催化剂、合成气配比和压力、加热温度与反应时间分别是多少？",
        language="zh",
        linguistic_types=["monolingual_cjk"],
        question_type="parameter_configuration",
        setting_kind="experimental",
        scenario="paper_methods",
        doc_ids=[A3],
        answerability="answerable",
        evidence_segment_ids=seg(A3, 6, "b004"),
        evidence_groups=[seg(A3, 6, "b004")],
        answer_points=[
            "Pre-catalyst Co2(CO)8 at 1.5 mol%, dissolved in the olefin and added to the MOF in a crimp vial.",
            "Syngas CO:H2 = 1:1 at 30 bar, heated at 100 C for 17 h, then cooled before venting.",
            "B/L and conversion from GC-FID with p-cymene as external standard.",
        ],
        provenance=dict(MONOLINGUAL_CJK_PROVENANCE),
        notes=MONOLINGUAL_CJK_NOTE,
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_023",
        question_family="cjk_8e_dataset_conditions",
        question="为什么必须把分子数据集与晶体数据集的密度泛函条件分开标注，而不能简单合并训练？",
        language="zh",
        linguistic_types=["monolingual_cjk"],
        question_type="technical_explanation",
        setting_kind="computational",
        scenario="paper_methods",
        doc_ids=[PFP],
        answerability="answerable",
        evidence_segment_ids=seg(PFP, 7, "b003", "b004"),
        evidence_groups=[seg(PFP, 7, "b003"), seg(PFP, 7, "b004")],
        answer_points=[
            "The datasets were generated under different, mutually inconsistent DFT conditions; merging them degrades performance.",
            "Overlapping regions with different conditions would give inconsistent energy surfaces for the same configuration.",
            "The workaround is to label each point with its DFT condition and train the whole set concurrently.",
            "The concrete conditions: molecular data with wB97X-D/6-31G(d) in Gaussian 16; crystal data with PBE/PAW in VASP 5.4.4.",
        ],
        provenance=dict(MONOLINGUAL_CJK_PROVENANCE),
        notes=MONOLINGUAL_CJK_NOTE,
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_024",
        question_family="cjk_f5_promoter_effect",
        question="在二氧化碳加氢制甲醇中，哪种金属助剂对甲醇时空收率的提升幅度最大，大约是多少？",
        language="zh",
        linguistic_types=["monolingual_cjk"],
        question_type="result_interpretation",
        setting_kind="experimental",
        scenario="paper_methods",
        doc_ids=[F5],
        answerability="answerable",
        evidence_segment_ids=seg(F5, 2, "b002", "b003"),
        evidence_groups=[seg(F5, 2, "b002"), seg(F5, 2, "b003")],
        answer_points=[
            "Ru and Pt promoters give the largest improvement, ca. 40-60% in methanol space-time yield.",
            "Au, Ni, Rh, Ag and Ir give a slight increase (ca. 10-20%); Re and Co leave STY virtually unchanged.",
            "Cu-ZnZrOx is the standout for methanol productivity, but via sustained methanol selectivity (ca. 90%) rather than the promoter comparison.",
        ],
        provenance=dict(MONOLINGUAL_CJK_PROVENANCE),
        notes=MONOLINGUAL_CJK_NOTE,
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_025",
        question_family="cjk_f5_data_availability",
        question="数据可用性和代码可用性声明分别把主要图表数据、计算输入输出和光谱处理程序存放在哪里？",
        language="zh",
        linguistic_types=["monolingual_cjk"],
        question_type="data_provenance",
        scenario="data_provenance",
        doc_ids=[F5],
        answerability="answerable",
        evidence_segment_ids=seg(F5, 12, "b020") + seg(F5, 13, "b000", "b001"),
        evidence_groups=[seg(F5, 12, "b020"), seg(F5, 13, "b000", "b001")],
        answer_points=[
            "Main-figure data: Zenodo entry 8309938.",
            "DFT inputs and outputs: the ioChem-BD collection.",
            "Remaining source data: in the Supplementary Information, with the corresponding author on request, and provided with the paper.",
            "Code: the Python operando-IR analysis application on GitHub, mirrored on Zenodo.",
        ],
        provenance=dict(MONOLINGUAL_CJK_PROVENANCE),
        notes=MONOLINGUAL_CJK_NOTE,
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_026",
        question_family="cjk_a3_table2_occupancy",
        question="第二张表列出的三种金属有机框架所对应的烯烃相对密度，以及氢气与一氧化碳的占据率分别是多少？",
        language="zh",
        linguistic_types=["monolingual_cjk"],
        question_type="table_value",
        setting_kind="computational",
        scenario="paper_methods",
        doc_ids=[A3],
        answerability="answerable",
        evidence_segment_ids=seg(A3, 5, "b030", "b031", "b032"),
        evidence_groups=[seg(A3, 5, "b030"), seg(A3, 5, "b031"), seg(A3, 5, "b032")],
        answer_points=[
            "UMCM-1: relative density 1.04 +- 0.01, H2 occupancy 40.0 +- 0.5%, CO occupancy 41.3 +- 0.5%.",
            "UMCM-1-NH2: 1.04 +- 0.01, 39.1 +- 0.1%, 40.8 +- 0.5%.",
            "MOF-74(Zn): 1.14 +- 0.01, 22.4 +- 0.7%, 21.9 +- 1.4%.",
            "Occupancies are averages over ten independent simulations; the relative density is referenced to the homogeneous simulation box.",
        ],
        provenance=dict(MONOLINGUAL_CJK_PROVENANCE),
        notes=MONOLINGUAL_CJK_NOTE,
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_027",
        question_family="a3_table3_scope_values",
        question="第三张表给出的每个底物条目，在添加和不添加金属有机框架时的支链直链比、转化率和含氧产物收率分别是多少？",
        language="zh",
        linguistic_types=["cross_lingual"],
        question_type="no_answer",
        scenario="paper_methods",
        doc_ids=[A3],
        answerability="no_answer",
        answer_points=[
            "Table 3's caption and footnote are indexed, but every cell that carries the values is held: the column headers, the three condition labels and the single block holding all four substrate entries.",
            "A correct system response should say the per-entry numbers are not in the index and cite only the qualitative statement available in the approved body text.",
        ],
        no_answer={
            "type": "index_absent_held",
            "scope": "971 approved segments in kb_v1; Table 3's data cells are hold in step1/pilot_v3",
            "checked_terms": ["Table 3", "B/L", "Conv.", "Oxo yield"],
            "checked_result": "p006:b007 (caption) and p006:b027 (footnote) are approved, and p006:b000 says only 'up to 90% branched selectivity in 17 h (Table 3)'. Every cell with a number is hold: p006:b020-b026 carry table_structure_broken or table_incomplete. No approved segment gives a per-entry B/L, conversion or oxo yield.",
            "related_segment_ids": seg(A3, 6, "b020", "b021", "b022", "b023", "b024", "b025", "b026"),
            "related_segment_status": "hold",
            "expected_behavior": "report that the per-entry table values are not in the index; do not reconstruct them from the caption or from the qualitative sentence in the body text",
        },
        provenance=dict(HELD_PROBE_PROVENANCE),
        notes=(
            "Held-table probe in dev. Added 2026-11-14 because the four held-content questions in the "
            "first draft are all in the frozen test set. Note the partial overlap: an approved body "
            "sentence quotes one qualitative selectivity figure from this table, so the correct answer "
            "is not a bare refusal - it must distinguish what is indexed from what is held."
        ),
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_028",
        question_family="3806_supp_table3_values",
        question="What are the reported lattice constants and bulk moduli of alpha-Sn and beta-Sn in Supplementary Table 3?",
        language="en",
        linguistic_types=["direct"],
        question_type="no_answer",
        scenario="paper_methods",
        doc_ids=[STAN],
        answerability="no_answer",
        answer_points=[
            "The whole of Supplementary Table 3 is held: the phase/property labels are interleaved with the value rows and the phase label sits in its own segment.",
            "A correct system response should not report any of these numbers as indexed evidence.",
        ],
        no_answer={
            "type": "index_absent_held",
            "scope": "971 approved segments in kb_v1; all nine cells of Supplementary Table 3 are hold in step1/pilot_v3",
            "checked_terms": ["Supplementary Table 3", "lattice constant", "bulk modulus", "alpha-Sn", "beta-Sn"],
            "checked_result": "p035:b001-b009 are all hold with table_structure_broken (the property column is merged into the value rows and p035:b006 is the bare label 'beta-Sn'). Only the title (p035:b000) and the surrounding discussion (p035:b013, p038:b001) are approved, and those describe lattice constant and bulk modulus qualitatively without any value.",
            "related_segment_ids": seg(STAN, 35, "b001", "b002", "b003", "b004", "b005", "b006", "b007", "b008", "b009"),
            "related_segment_status": "hold",
            "expected_behavior": "report that the supplementary table is not in the index; do not quote a lattice constant or bulk modulus and do not treat the qualitative sentence in the body text as a value",
        },
        provenance=dict(HELD_PROBE_PROVENANCE),
        notes=(
            "Held-table probe in dev, deliberately chosen from the embedded arXiv supplement so it also "
            "exercises the supplement boundary. Distinct from s3_test_018, which is about Table 1 of the "
            "main text."
        ),
        split="dev",
        is_final_test=False,
    ),
    q(
        question_id="s3_dev_029",
        question_family="3806_equivariant_kernel_equation",
        question="What is the full mathematical expression of the equivariant force-force kernel function defined as Eq. 5?",
        language="en",
        linguistic_types=["direct"],
        question_type="no_answer",
        scenario="paper_methods",
        doc_ids=[STAN],
        answerability="no_answer",
        answer_points=[
            "The lead-in sentence is indexed, but the displayed expression and its summation limits are held.",
            "A correct system response should say the equation is not transcribed and must not reconstruct it from the surrounding prose.",
        ],
        no_answer={
            "type": "index_absent_held",
            "scope": "971 approved segments in kb_v1; the Eq. 5 block is hold in step1/pilot_v3",
            "checked_terms": ["Eq. 5", "equivariant force-force kernel", "kernel function"],
            "checked_result": "p018:b028-b030 (approved) introduce the equivariant force-force kernel function and end with 'compare two atomic environments as', but p018:b031-b034 - the expression, its summation limits and the equation number - are hold with formula_not_transcribed, two of them also math_glyph_unresolved. The approved text elsewhere refers to Eq. 5 and Eq. 6 by number without restating them.",
            "related_segment_ids": seg(STAN, 18, "b031", "b032", "b033", "b034"),
            "related_segment_status": "hold",
            "expected_behavior": "report that the equation is not transcribed; do not present a guessed kernel expression as evidence",
        },
        provenance=dict(HELD_PROBE_PROVENANCE),
        notes=(
            "Held-equation probe in dev, added so the held-formula path is exercised on dev as well as "
            "the held-table path. Distinct from s3_test_019 and s3_test_020, which are equations in other "
            "documents."
        ),
        split="dev",
        is_final_test=False,
    ),
]


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


ROUND4 = ROOT / "step1/review_round4"


def _source(name, key, fallback):
    """Round-4 merged records are a superset of review_v1; prefer them when present."""
    p = ROUND4 / name
    if p.is_file():
        return {r[key]: r for r in load_jsonl(p)}
    return {r[key]: r for r in load_jsonl(ROOT / fallback)}


def main() -> None:
    decisions = _source("segment_review_decisions.jsonl", "segment_id",
                        "step1/review_v1/segment_review_decisions.jsonl")
    approved = set(_source("approved_segments.jsonl", "segment_id",
                           "step1/review_v1/approved_segments.jsonl"))
    labels = _source("document_labels.jsonl", "doc_id",
                     "step1/review_v1/document_labels.jsonl")
    source_dev = {r["question_id"]: r for r in load_jsonl(ROOT / "step1/review_v1/development_questions.jsonl")}

    extra = ROOT / "step3/question_specs_round4.jsonl"
    if extra.is_file():
        for row in load_jsonl(extra):
            QUESTIONS.append(q(**row))

    seen_ids = set()
    seen_text = {}
    out = []
    for spec in QUESTIONS:
        spec.setdefault("evidence_segment_ids", [])
        spec.setdefault("evidence_groups", [])
        qid = spec["question_id"]
        if qid in seen_ids:
            raise SystemExit(f"duplicate question_id: {qid}")
        seen_ids.add(qid)
        norm = " ".join(spec["question"].split()).lower()
        if norm in seen_text:
            raise SystemExit(f"duplicate question text: {qid} == {seen_text[norm]}")
        seen_text[norm] = qid

        if spec["provenance"].get("source_question_id"):
            src = source_dev.get(spec["provenance"]["source_question_id"])
            if src is None:
                raise SystemExit(f"{qid}: unknown source question id")
            if src["question"] != spec["question"]:
                raise SystemExit(f"{qid}: question text differs from source Step 1 question")

        all_ids = list(spec["evidence_segment_ids"]) + list(spec.get("missing_evidence_segment_ids") or []) + list(spec.get("non_indexed_reference_segment_ids") or [])
        for sid in all_ids:
            if sid not in decisions:
                raise SystemExit(f"{qid}: unknown segment id {sid}")
        for g in spec["evidence_groups"]:
            if not g:
                raise SystemExit(f"{qid}: empty evidence group")
            for sid in g:
                if sid not in spec["evidence_segment_ids"]:
                    raise SystemExit(f"{qid}: group segment {sid} not in evidence_segment_ids")

        pages = []
        docs = []
        for sid in spec["evidence_segment_ids"]:
            d = decisions[sid]
            if d["pdf_page"] not in pages:
                pages.append(d["pdf_page"])
            if d["doc_id"] not in docs:
                docs.append(d["doc_id"])
        if spec["answerability"] == "no_answer":
            related = (spec.get("no_answer") or {}).get("related_segment_ids", [])
            for sid in related:
                d = decisions[sid]
                if d["pdf_page"] not in pages:
                    pages.append(d["pdf_page"])
            # Keep the declared document scope even when the question has no
            # held segment to point at (e.g. a missing software manual).
            docs = list(dict.fromkeys(list(spec["doc_ids"]) + [decisions[sid]["doc_id"] for sid in related]))
            for doc_id in docs:
                if doc_id not in labels:
                    raise SystemExit(f"{qid}: unknown doc_id {doc_id}")
        elif spec["doc_ids"] and sorted(docs) != sorted(set(spec["doc_ids"])):
            raise SystemExit(f"{qid}: doc_ids {spec['doc_ids']} do not match evidence docs {docs}")
        pages.sort()

        if spec["answerability"] == "answerable":
            if spec.get("missing_evidence_segment_ids"):
                raise SystemExit(f"{qid}: answerable question has missing evidence")
            for sid in spec["evidence_segment_ids"]:
                if sid not in approved:
                    raise SystemExit(f"{qid}: answerable evidence not approved: {sid}")
            if not spec["answer_points"]:
                raise SystemExit(f"{qid}: answerable question has no answer_points")
        elif spec["answerability"] == "partial":
            if not spec.get("missing_evidence_segment_ids"):
                raise SystemExit(f"{qid}: partial question must list missing evidence")
            for sid in spec["evidence_segment_ids"]:
                if sid in spec.get("missing_evidence_segment_ids", []):
                    continue
                if sid not in approved:
                    raise SystemExit(f"{qid}: partial required evidence not approved: {sid}")
            for g in spec["evidence_groups"]:
                for sid in g:
                    if sid not in approved:
                        raise SystemExit(f"{qid}: partial evidence group contains non-approved {sid}")
        elif spec["answerability"] == "no_answer":
            if spec["evidence_segment_ids"]:
                raise SystemExit(f"{qid}: no_answer question must not have evidence_segment_ids")
            if not spec.get("no_answer"):
                raise SystemExit(f"{qid}: no_answer question missing no_answer block")
            for sid in spec["no_answer"].get("related_segment_ids", []):
                if sid not in decisions:
                    raise SystemExit(f"{qid}: unknown related segment {sid}")
        else:
            raise SystemExit(f"{qid}: bad answerability {spec['answerability']}")

        if spec["split"] not in ("dev", "test"):
            raise SystemExit(f"{qid}: bad split")
        if spec["split"] == "test" and spec["is_final_test"] is not True:
            raise SystemExit(f"{qid}: test question must be is_final_test=true")
        if spec["split"] == "dev" and spec["is_final_test"] is not False:
            raise SystemExit(f"{qid}: dev question must be is_final_test=false")

        row = dict(spec)
        row["evidence_pages"] = pages
        row["doc_ids"] = docs
        row["software_version_condition"] = spec.get("software_version_condition") or {"software": [], "version": None, "note": ""}
        out.append(row)

    # Family split check
    fam_split = {}
    for r in out:
        fam_split.setdefault(r["question_family"], set()).add(r["split"])
    leaked = {f: s for f, s in fam_split.items() if len(s) > 1}
    if leaked:
        raise SystemExit(f"question family crosses dev/test: {leaked}")

    # Deterministic order: dev then test, IDs sorted within group.
    out.sort(key=lambda r: (r["split"] != "dev", r["question_id"]))
    dest = ROOT / "step3/questions.jsonl"
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("w", encoding="utf-8", newline="\n") as fh:
        for r in out:
            fh.write(json.dumps(r, ensure_ascii=False, sort_keys=True))
            fh.write("\n")
    print(f"wrote {dest} ({len(out)} questions)")


if __name__ == "__main__":
    main()
