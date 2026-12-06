# UDL × SDT × Neurocognitive (EF / WCC / ToM) Technical & Theoretical Harness Reference

This reference defines the theoretical mappings, CSS/DOM architecture, relational database schema, and cross-skill chaining protocol required by `neurodiverse-ui-generator`.

---

## 1. Neurocognitive Theoretical Mapping to UI Mechanisms

| Neurocognitive Construct | Learner Challenge | UI / UX Harness Mechanism |
| :--- | :--- | :--- |
| **Cognitive Load Theory (CLT)** — Transcription & Extraneous Load | High working memory consumption on handwriting, character radicals/homophones, and cluttered multi-column layouts | • Voice Think-Aloud (STT) pre-writing activation<br>• Homophone/radical-only typo scaffold (100% preserving learner native voice)<br>• Tier 2 single-column de-cluttering |
| **Piagetian Cognitive Conflict & Psychological Distancing** | Direct confrontation of impulsive mistakes triggers emotional defensiveness (amygdala hijack) in LD/ADHD/EBD youth | • Third-person virtual senior/NPC dilemma contrast (`❌直覺爽快路線 vs. ✅策略覺察路線`) in Sorting Hat & Simulators<br>• 2-Step Retrieval Bridge (diagnose NPC first ➔ reflect on self) |
| **Executive Function (EF)** — Organization & Regulation | Difficulty initiating tasks, planning multi-step sequences, monitoring progress, and inhibiting impulsive clicks | • 4-Step Visual Progress Bar with Single-Step Progressive Disclosure<br>• Mouse-tracking Reading Ruler (`#readingRuler`)<br>• "Pause & Verify" AI Life-Choice Clarifier |
| **Weak Central Coherence (WCC) & Systemizing** | Strong focus on local details/fragments but difficulty integrating sentences into coherent global paragraphs | • `.mild-highlight` semantic yellow highlights connecting key phrases to the main thesis<br>• 3-Part Mind-Map Transition Scaffold<br>• Predictable `<aside>` Left Sidebar Navigation & `#modeVisualDiffBanner` |
| **Theory of Mind (ToM)** | Challenges in inferring others' unstated intentions, social boundaries, or interview expectations | • Multi-Agent Social & Career Simulators (`job_agent`, `emotion_agent`) with explicit perspective-taking prompts and safe trial-and-error feedback |
| **Self-Determination Theory (SDT) & Verification-First (VF-AI)** | Risk of "Brain Outsourcing" (大腦外包), "Cognitive Debt" (認知債務), and "Epistemic Injustice" (主體性消音) | • **ABA Sandwich Model**: Pre-writing activation (A1) → Reviewer/Head-Coach verification of tiered AI suggestions (B) → Mirror of the Mind ownership check & live AI adoption rate (A2)<br>• Embedded **SDT 17 Support Strategies Checklist** (`OC-C` vs. `OC-A` disambiguated) & **3-Tier Metacognitive Revision Coding (`MR-L/M/H`)** in Admin Console |

---

## 2. Standard 6-Table Relational Database Schema (`schema.sql`)

1. `users`: `user_id` (PK), `username`, `display_name`, `role` (`'student'` | `'admin'` | `'teacher'`), `disability_profile`, `default_ui_tier` (`'general'` | `'mild'` | `'severe'`), `sensory_theme` (`'warm_glow'` | `'symbiotic_sprout'` | `'guiding_star'`), `font_scale`, `tts_enabled`, `reading_ruler_enabled`, `avatar_stage`, `current_title`, `bond_points`, `resilience_score`, `career_goal`.
2. `sorting_hat_assessments`: `assessment_id` (PK), `user_id` (FK), `theoretical_basis`, `dilemma_title`, `student_choice`, `metacognitive_reflection`, `initial_gses_score`, `sdt_autonomy_score`, `sdt_competence_score`, `sdt_relatedness_score`, `assigned_oracle_persona`.
3. `weekly_journals`: `journal_id` (PK), `user_id` (FK), `entry_code`, `study_phase`, `semester`, `special_needs_domain`, `ui_tier_used`, `input_modality`, `topic_title`, `pre_writing_prompt`, `pre_writing_response`, `student_draft_p1`, `student_draft_p2`, `ai_scaffold_suggestion`, `metacognitive_check`, `word_count`, `accuracy_rate`, `ai_adoption_rate`, `mood_tag`, `created_at`.
4. `journal_coding_analyses`: `analysis_id` (PK), `journal_id` (FK), `teacher_id` (FK to `u-admin-root`), `teacher_comment`, `sr_plan`, `sr_mon`, `sr_eval`, `sd_aut`, `sd_se`, `sd_goal`, `cl_transcription`, `cl_extraneous`, `cl_germane`, `mr_tier` (`'MR-L'` | `'MR-M'` | `'MR-H'`), `sdt_strategies_json`, `narrative_analysis`.
5. `skill_simulator_sessions`: `session_id` (PK), `user_id` (FK), `agent_type` (`'job_agent'` | `'finance_agent'` | `'housing_agent'` | `'emotion_agent'`), `game_mechanic`, `quest_title`, `user_action_log`, `oracle_feedback`, `earned_badge`.
6. `echo_links`: `echo_id` (PK), `sender_user_id` (FK), `target_journal_id`, `echo_type` (`'strategy_share'` | `'cheer_broadcast'`), `anonymous_alias`, `echo_message`, `resonance_lights`.

---

## 3. Multi-Skill Ecosystem & In-App 6-Agent State-Machine Map

### A. Macro Skill Ecosystem Chaining Protocol
1. **`taiwan-audio-transcriber`**: Verbatim timeline (`[HH:MM:SS] Speaker`) + SDT-17 (`OC-C` / `OC-A`) + CLT/EF/WCC/ToM + 3-Tier Metacognitive Revision Coding (`MR-L/M/H`).
2. **`qualitative-data-analysis-tw`**: CAQDAS 4-Module Codebook + 張芬芬抽象五階梯 × Gioia Data Structure + 潘淑滿社會空間飽和檢驗.
3. **`close-reading-edu-tw`**: Paradigm shift matrix + NAER conceptual genealogy + Dual-tier predictive reading + Assistant Professor Inverted Pyramid slides + PDF 4-color highlight & quote verification.
4. **`udl-visual-learning-support` & `neurodiverse-ui-generator`**: 108 Curriculum Special Needs + Psychological-Distancing Cognitive Conflict + Interactive Choose-Your-Own-Path & 3-Tier Adaptive Web App.
5. **`taiwan-edu-journal-reviewer`**: SSCI Q1–Q2 & TSSCI Editor-in-Chief red-text revision + 4-Color AI trace repair chain.

### B. Micro In-App 6-Agent State-Machine Map
- **Node 1 (`Sorting Hat Agent`)** ➔ Binds `#activeOraclePersonaBadge`.
- **Node 2 (`Multi-Agent Skill Simulators`)** ➔ Writes `skill_simulator_sessions`.
- **Node 3 (`Simulator-to-Journal Bridge`: `#btnBridgeSimToJournal`)** ➔ Transfers simulator action log & feedback into journal draft.
- **Node 4 (`UDL Journal Oracle Agent`)** ➔ Tiered ABA Verification-First scaffolding + Mirror of the Mind ownership check.
- **Node 5 (`Kojima-Touch Echo Agent`)** ➔ Binds `target_journal_id` to latest `journal_id`.
- **Node 6 (`Admin SDT-17 & MR-L/M/H Coding Agent`: `u-admin-root` + `#btnRunLiveAgentMapTest`)** ➔ Cross-student coding & automated end-to-end verification.
