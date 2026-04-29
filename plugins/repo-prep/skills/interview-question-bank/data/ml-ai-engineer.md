# Interview Question Bank: ML / AI Engineer

**Role slug:** `ml-ai-engineer`
**Level:** Mid-level (3–8 years WEx)
**Generated:** 2026-04-30
**Version:** 1

---

## Base Concepts

Questions probing depth and reasoning in the role's core technical domain.

1. You have a model that performs well in offline evaluation but consistently underperforms in A/B tests. Walk me through how you'd investigate the gap.
2. When would you choose a gradient boosting model over a neural network for a tabular prediction task? What signals push you toward one or the other?
3. Your training pipeline takes 8 hours. Product wants a re-train every 6 hours. What options do you evaluate, and what tradeoffs do you weigh before picking an approach?
4. Walk me through how training-serving skew happens in practice and the patterns you use to prevent it before it becomes a production incident.
5. You're building features for a real-time recommendation system. Which features belong in a feature store vs. computed on-the-fly vs. precomputed in batch? How do you decide?
6. Explain how you'd set up evaluation for a ranking model. What offline metrics do you track and why don't they fully substitute for an online test?
7. When your model's precision is high but recall is low in production, what are the first five things you check and why?
8. You need to reduce model serving latency from 200ms to 50ms. Walk me through the options you explore, from model-level changes to infrastructure-level changes.
9. How do you approach label generation when you don't have clean ground truth? Give a concrete example from a domain you've worked in.
10. Your cross-validation score is 0.91 but your holdout set score is 0.74. What are the most likely explanations, and how do you confirm which one is true?
11. What's your mental model for deciding when a feature is worth the engineering cost to maintain in production?
12. Explain how you'd architect a system where you need both low-latency online inference and bulk batch inference on the same model. What changes between the two paths?
13. Walk me through a time you chose to use a simpler model over a more complex one in production. What was the tradeoff and was it the right call in retrospect?
14. How do you handle class imbalance in a production classifier? What changes between training strategy, threshold selection, and reporting?

---

## New Developments

Questions about recent paradigm shifts, tooling changes, and evolving practices.

1. LLM-based feature extraction (e.g., using embeddings from a foundation model as features) has become practical. When does this make sense vs. handcrafted features, and what does it change about your pipeline architecture?
2. How has the emergence of vector databases changed how you think about feature retrieval and similarity search in ML systems?
3. Your team is evaluating whether to use a foundation model with fine-tuning vs. building a custom model from scratch. What framework do you use to make that call for a production use case?
4. What does a modern ML feature platform look like? How has the role of streaming features evolved and what problems does it introduce?
5. Explain how you'd use a model as part of a data labeling pipeline. What guardrails do you put in place to avoid poisoning your own training data?
6. How has the practice of model monitoring changed now that LLMs are part of the output chain? What breaks in your existing monitoring approach?
7. Walk me through how you'd approach hardware-aware model optimization — quantization, pruning, distillation — for a model that needs to hit a specific cost/latency budget in production.
8. How do you think about the tradeoffs between deploying a large generalist model vs. a smaller specialized model for a production ML task?
9. Your CI/CD pipeline passes but the model silently degrades after deployment. What does your model regression testing strategy look like to catch this?
10. What's changed in your thinking about data versioning and experiment reproducibility over the last few years, and what tooling choices reflect that?
11. How do synthetic data generation and augmentation fit into your training strategy? When are they genuinely useful vs. a shortcut that hurts you later?
12. Explain your approach to continual learning systems — where the model retrains on new data automatically. What are the failure modes you design around?
13. What's your opinion on AutoML for production systems? When is it genuinely useful and when is it a trap?

---

## Applied / Scenario

Situational and design questions requiring concrete reasoning through tradeoffs.

1. Design a fraud detection system for a fintech product that handles 10,000 transactions per second. Walk me through the ML architecture, the serving path, and how you'd handle the latency vs. accuracy tradeoff.
2. You inherit a model that's been in production for 18 months with no retraining. How do you assess its health and prioritize what to fix first?
3. A stakeholder wants the model to be "fair." Walk me through how you'd operationalize that, what metrics you'd use, and what tradeoffs you'd surface to the team.
4. You're onboarding a new data source that should significantly improve model quality. Walk me through your process from data exploration to production rollout.
5. Design an offline evaluation pipeline for a multi-label classification model in content moderation. What makes this harder than a binary classifier and how do you handle it?
6. You need to serve a model to 500K users in a region you haven't deployed to before. What changes in your deployment plan and what can you reuse?
7. Your team wants to move from a monolithic ML pipeline to modular, independently deployable components. Walk me through how you'd approach that migration without breaking production.
8. A model that was performing well starts degrading every weekend. Walk me through how you'd diagnose and fix this.
9. Product wants to launch an experiment that will change the distribution of data your model was trained on. How do you evaluate the risk and what do you recommend?
10. You're asked to cut ML infrastructure costs by 40% without meaningfully degrading model quality. What's your process for finding that headroom?
11. Design an A/B testing framework for a recommendation system where treatment and control users are likely to interact (e.g., shared inventory). What challenges does this create?
12. Walk me through how you'd build a shadow deployment to safely evaluate a new model before replacing the incumbent.
13. You have three candidate models with similar offline performance. How do you decide which one to deploy?

---

## Failure Modes

Questions about common mistakes, anti-patterns, and what separates solid from sloppy.

1. What's the most common way engineers introduce data leakage when building ML pipelines, and what would you look for in a code review to catch it?
2. Walk me through a production ML failure you've been close to. What broke, how did you find it, and what did you change afterwards?
3. What does a poorly designed model monitoring setup look like in practice? What are the signs you're flying blind?
4. Why do models that ace offline evaluation so frequently disappoint in production? What's the deepest root cause and what engineering practices address it?
5. Describe the anti-patterns you've seen in how teams manage model versioning and experiment tracking. What does good look like?
6. What goes wrong when you take a model from a research environment and hand it to an infrastructure team to productionize? How do you prevent those handoff failures?
7. What are the most common mistakes teams make when setting up automated retraining, and how do you avoid deploying a model that's worse than the one it replaces?
8. How do teams accidentally build models that are discriminatory, and what development practices reduce that risk before it hits production?
9. What's the failure mode when a team optimizes heavily for a single offline metric without building a broader evaluation suite?
10. What happens when a feature store is introduced too early in an organization's maturity, and what signals tell you the timing was wrong?
11. Describe a situation where model complexity caused more problems than it solved. What would you have done differently?
12. What are the signs that a team's ML codebase has become unmaintainable, and what's usually the root cause?
13. Walk me through how schema drift in upstream data can silently kill model performance and how you'd design against it.
14. What's the most dangerous assumption people make when they move a model from batch to real-time serving?
