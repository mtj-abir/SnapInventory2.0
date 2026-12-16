"""Student module (TODOs 3-5): filters detections by confidence, counts categories, and builds a CSV."""
import csv
import io


def filter_predictions(predictions, threshold):
    # TODO 3: Return a new list containing only predictions whose "confidence"
    # is at least threshold, in their original order, without modifying predictions.
    return [p for p in predictions if p["confidence"] >= threshold]


def count_labels(predictions):
    # TODO 4: Return a dictionary mapping each prediction's "label" to how many
    # times it appears, for example {"cup": 2, "bottle": 1}.
    counts = {}
    for p in predictions:
        counts[p["label"]] = counts.get(p["label"], 0) + 1
    return counts


def inventory_csv(counts):
    # TODO 5: Write one [category, count] row for each entry in counts.
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["category", "count"])
    for category, count in counts.items():
        writer.writerow([category, count])
    return output.getvalue()