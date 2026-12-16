"""Student module (TODOs 3-5): filters detections by confidence, counts categories, and builds a CSV."""
import csv
import io


def filter_predictions(predictions, threshold):
    filtered = []

    for item in predictions:
        if item["confidence"] >= threshold:
            filtered.append(item)

    return filtered

def count_labels(predictions):
    counts = {}

    for item in predictions:
        label = item["label"]

        if label in counts:
            counts[label] += 1
        else:
            counts[label] = 1

    return counts


def inventory_csv(counts):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["category", "count"])

    # TODO 5: Write one [category, count] row for each entry in counts using
    # writer.writerow. Keep the supplied header above and return statement below.
    raise NotImplementedError("TODO 5 · Export the inventory in inventory.py")

    return output.getvalue()
