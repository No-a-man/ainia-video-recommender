
Ainia Video Recommender (Default Library)
========================================
- Uses a built-in 15-item video library (no upload).
- Paste or upload a child's interactions JSON (optional). If omitted, the app seeds sparks from interests.
- Ranks videos by Interests + Spark similarity + Modality + Age fit (+ Novelty).
- Outputs top-3 recs + Parent Report + full ranking.

Files:
  - ainia_video_recommender_defaultlib.py
  - sample_child_interactions.json
  - requirements.txt

Run:
  pip install -r requirements.txt
  streamlit run ainia_video_recommender_defaultlib.py
