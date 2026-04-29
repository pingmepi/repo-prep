# Interview Question Bank: LLM Researcher (Applied)

**Role slug:** `llm-researcher`
**Level:** Mid-level (3–8 years WEx)
**Generated:** 2026-04-30
**Version:** 1

---

## Base Concepts

Questions probing depth and reasoning in the role's core technical domain.

1. You're fine-tuning a 7B model on a narrow domain corpus. Walk through the tradeoffs you'd consider when choosing between full fine-tuning, LoRA, and QLoRA — and which factors in your data or compute budget would tip you toward each.
2. Explain the mechanics of RLHF: SFT → reward model → PPO. Where does variance come from in the reward signal, and how does that variance propagate into the policy update?
3. DPO eliminates the explicit reward model. What does it optimize instead, and in what situations would you still prefer PPO-based RLHF over DPO?
4. You have a pre-trained base model and a set of instruction-following preference pairs. Walk through what happens at the weight level during SFT versus during DPO fine-tuning.
5. Describe the role of KL divergence in PPO-based alignment. Why is the reference policy kept frozen, and what failure mode occurs if the KL coefficient is too low versus too high?
6. Your model starts generating confident hallucinations on factual recall tasks after fine-tuning. List three distinct hypotheses for why this happens and what diagnostic you'd run for each.
7. Explain the difference between calibration and accuracy in the context of LLM outputs. Why is a well-calibrated model not necessarily a safe model?
8. Walk through how attention head pruning works and what signals you'd look for to decide which heads are safe to prune without degrading task performance.
9. You're evaluating a new PEFT method. What properties would you measure beyond held-out task performance to claim it's truly parameter-efficient?
10. What is catastrophic forgetting in the context of continued pre-training, and what concrete techniques — beyond naive replay — do you use to mitigate it?
11. Describe how scaling laws apply to fine-tuning datasets. If you double your domain-specific SFT data, how would you estimate the expected improvement in task performance?
12. Explain chain-of-thought prompting from a mechanistic perspective. What does the model appear to be doing differently when it reasons step-by-step versus answering directly?
13. What is the difference between instruction tuning and preference tuning? When would you apply one, the other, or both in sequence?
14. You have access to a compute cluster with 8 × A100s. Walk through how you'd set up distributed training (data parallelism vs. tensor parallelism vs. pipeline parallelism) for a 13B model fine-tuning run.
15. Describe the token-level vs. sequence-level reward tradeoff in RLHF. What artifacts arise when reward is applied only at the end-of-sequence token?

---

## New Developments

Questions about recent paradigm shifts, tooling changes, and evolving practices.

1. Constitutional AI introduced self-critique and revision as an alignment mechanism. What are its practical limitations compared to RLHF with human feedback, and where does it break down?
2. DPO and its variants (IPO, KTO, ORPO) have proliferated. What's the core intuition behind why KTO can work without paired preferences, and when would you prefer it?
3. LLM-as-Judge has become a standard evaluation tool. Walk through the failure modes — systematic biases, verbosity preference, position bias — and how you'd design an eval harness that accounts for them.
4. Mechanistic interpretability (circuits, superposition, sparse autoencoders) has gained traction. What can these methods concretely tell you about a model's behavior that behavioral evals cannot?
5. Synthetic data generation for fine-tuning has exploded. What are the risks of training on model-generated data iteratively, and what properties must the generator have for this to be reliable?
6. "Alignment tax" is debated in the research community. Describe a concrete example where safety alignment degraded a capability, and how you'd measure and bound that tradeoff.
7. Reasoning models (o1, DeepSeek-R1 style) use extended chain-of-thought with RL. How does this training paradigm differ from standard RLHF, and what new failure modes does it introduce?
8. Process reward models (PRMs) versus outcome reward models (ORMs): explain the tradeoff when training a model to do multi-step reasoning.
9. "Specification gaming" and reward hacking are longstanding problems. Describe a reward hacking failure you've seen or studied, and what changes to the reward design would have caught it earlier.
10. How does the shift from benchmark-centric evaluation to arena-style human preference evaluation (e.g., Chatbot Arena) change what research teams optimize for — and what blind spots does arena-style eval introduce?
11. Constitutional approaches and RLAIF rely on models judging themselves. What are the limits of this self-consistency, and what research work is trying to move beyond them?
12. What is "model collapse" in the context of iterative training on synthetic data, and what evidence from recent papers suggests how to avoid or detect it early?
13. Describe how test-time compute scaling (inference-time search, best-of-N, MCTS) compares to training-time scaling as a strategy for improving reasoning. What are the practical tradeoffs?

---

## Applied / Scenario

Situational and design questions requiring concrete reasoning through tradeoffs.

1. A team asks you to fine-tune a model to classify customer support tickets. The label distribution is 90/10 imbalanced. What does your training setup look like, and how do you evaluate success beyond accuracy?
2. You are running an RLHF loop. After 500 RL steps, the policy starts producing high-reward but low-quality outputs — the reward model is being hacked. Walk through the specific steps you'd take to diagnose and correct this in the next iteration.
3. You need to evaluate whether a fine-tuned model is "safe" for production deployment. Design an evaluation suite: what categories of evals, what data sources, and how do you decide on pass/fail thresholds?
4. A researcher proposes replacing your human preference labeling with GPT-4 annotation. What validity checks would you run before accepting that substitution, and what tasks would you never substitute?
5. You have a 70B base model and limited GPU budget. Walk through your decision process for choosing the right adapter rank in LoRA, and how you'd know post-training if you under-ranked it.
6. Your eval shows strong benchmark performance but users report the model is unhelpful. What's the most likely gap between your evals and real-world utility, and how would you redesign the evaluation framework?
7. You're asked to red-team a newly fine-tuned model before launch. Describe your methodology: what attack categories you'd cover, how you'd prioritize, and what your go/no-go criteria would be.
8. Two models show equivalent MMLU performance but differ significantly on truthfulQA. What does this gap tell you about the fine-tuning process, and which model would you deploy — under what conditions?
9. You're designing a preference data collection process with human raters for a coding assistant. Describe the labeling guidelines, quality controls, and inter-annotator agreement thresholds you'd set.
10. A new model release from a competitor outperforms yours on public benchmarks but your model performs better in internal user studies. How do you communicate this discrepancy and what does it imply about benchmark construction?
11. You notice a fine-tuned model refuses benign requests at a higher rate than the base model. Walk through your investigation process and how you'd surgically fix over-refusal without increasing harmful outputs.
12. Design an ablation study to determine whether a performance improvement comes from your new SFT data, a change in your reward model, or a change in RL hyperparameters.

---

## Failure Modes

Questions about common mistakes, anti-patterns, and what separates solid from sloppy.

1. What's the most common mistake teams make when constructing SFT datasets, and what symptoms appear in the trained model?
2. Describe a failure mode specific to low-rank adapter training (LoRA) that wouldn't occur in full fine-tuning, and how you'd detect it in training curves.
3. A team claims their new alignment technique is "safe" because it passes their red-team eval. What are three reasons this claim might be overconfident?
4. What goes wrong when you use the same model both as the policy and as the reward model in an RLHF setup, and why is this a fundamental problem?
5. Describe the "length bias" failure mode in preference learning. Why does it happen, and what does a preference dataset that avoids it look like?
6. Your training loss looks healthy but validation loss diverges after epoch 3. In the fine-tuning context, what are the top three causes, and how do you distinguish them?
7. A researcher evaluates a new model by adding their new benchmark to the training data. What's the precise problem here, and what safeguards prevent this in well-run research orgs?
8. What anti-patterns do you see in how teams select base models for fine-tuning, and what consequences do poor base model choices have downstream?
9. Describe a scenario where a model performs well on automated evals but would fail badly in a real deployment — what structural gap in the eval design caused this?
10. What is "reward overoptimization" and why does it get worse as RL training continues? What early indicators in your training metrics would signal you're approaching the cliff?
11. What's the difference between a model that is aligned and a model that is merely compliant? Why does this distinction matter for deployment safety?
12. A team adds more diverse training data to fix a demographic bias and the bias gets worse. Walk through three mechanisms by which this counterintuitive outcome can happen.
