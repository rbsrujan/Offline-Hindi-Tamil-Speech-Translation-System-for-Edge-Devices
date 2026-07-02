from sacrebleu.metrics import CHRF

predictions = [
    "வணக்கம்.",
    "குட் மார்னிங்."
]

references = [[
    "வணக்கம்.",
    "காலை வணக்கம்."
]]

metric = CHRF(word_order=2)

score = metric.corpus_score(predictions, references)

print(score.score)
