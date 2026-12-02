"""Metrics สำหรับงาน classification: confusion matrix, precision, recall, F1

เขียนด้วย Python ล้วน ไม่ใช้ numpy หรือ scikit-learn
"""

from __future__ import annotations

from typing import Hashable, Sequence


def _check_inputs(y_true: Sequence[Hashable], y_pred: Sequence[Hashable]) -> None:
    # TODO: ถ้าความยาวไม่เท่ากัน หรือเป็น list ว่าง ให้ raise ValueError
    pass


def confusion_matrix(
    y_true: Sequence[Hashable],
    y_pred: Sequence[Hashable],
    labels: Sequence[Hashable] | None = None,
) -> list[list[int]]:
    """คืน confusion matrix ขนาด n x n

    - แถว i คือ label จริง labels[i], คอลัมน์ j คือ label ที่ทำนาย labels[j]
    - ถ้าไม่ส่ง labels มา ให้ใช้ทุก label ที่ปรากฏใน y_true หรือ y_pred เรียงจากน้อยไปมาก
    """
    _check_inputs(y_true, y_pred)
    if labels is None:
        labels = sorted(set(y_true))
    index = {label: i for i, label in enumerate(labels)}
    matrix = [[0] * len(labels) for _ in labels]
    for t, p in zip(y_true, y_pred):
        matrix[index[t]][index[p]] += 1
    return matrix


def per_class_scores(
    y_true: Sequence[Hashable],
    y_pred: Sequence[Hashable],
) -> dict[Hashable, tuple[float, float, float]]:
    """คืน {label: (precision, recall, f1)} ของทุก label

    - precision = TP / (TP + FP), recall = TP / (TP + FN)
    - f1 = 2 * precision * recall / (precision + recall)
    - ถ้าตัวหารเป็น 0 ให้ค่านั้นเป็น 0.0
    """
    _check_inputs(y_true, y_pred)
    labels = sorted(set(y_true) | set(y_pred))
    scores: dict[Hashable, tuple[float, float, float]] = {}
    for label in labels:
        tp = sum(1 for t, p in zip(y_true, y_pred) if t == label and p == label)
        fp = sum(1 for t, p in zip(y_true, y_pred) if t != label and p == label)
        fn = sum(1 for t, p in zip(y_true, y_pred) if t == label and p != label)
        precision = tp / (tp + fn)
        recall = tp / (tp + fp)
        f1 = 2 * precision * recall / (precision + recall)
        scores[label] = (precision, recall, f1)
    return scores


def precision_recall_f1(
    y_true: Sequence[Hashable],
    y_pred: Sequence[Hashable],
    average: str = "macro",
) -> tuple[float, float, float]:
    """คืน (precision, recall, f1) แบบเฉลี่ย

    - "macro": เฉลี่ยค่าของแต่ละ label แบบให้น้ำหนักเท่ากัน
    - "micro": รวม TP, FP, FN ของทุก label ก่อน แล้วค่อยคำนวณ
    - ค่าอื่นให้ raise ValueError
    """
    scores = per_class_scores(y_true, y_pred)
    if average == "macro":
        n = len(scores)
        p = sum(s[0] for s in scores.values()) / n
        r = sum(s[1] for s in scores.values()) / n
        f = sum(s[2] for s in scores.values()) / n
        return (p, r, f)
    # TODO: รองรับ average="micro" และ raise ValueError เมื่อ average ไม่รู้จัก
    raise NotImplementedError
