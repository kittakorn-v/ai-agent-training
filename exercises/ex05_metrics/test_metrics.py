import pytest

from exercises.ex05_metrics.metrics import confusion_matrix, per_class_scores, precision_recall_f1

Y_TRUE = ["cat", "cat", "dog", "dog", "dog", "bird"]
Y_PRED = ["cat", "dog", "dog", "dog", "cat", "bird"]


# ---- confusion_matrix ----

def test_confusion_matrix_multiclass():
    # labels เรียงเป็น bird, cat, dog
    assert confusion_matrix(Y_TRUE, Y_PRED) == [
        [1, 0, 0],
        [0, 1, 1],
        [0, 1, 2],
    ]


def test_confusion_matrix_label_only_in_predictions():
    assert confusion_matrix(["a", "a"], ["a", "b"]) == [
        [1, 1],
        [0, 0],
    ]


def test_confusion_matrix_explicit_labels_order():
    assert confusion_matrix([1, 0, 1], [1, 1, 0], labels=[1, 0]) == [
        [1, 1],
        [1, 0],
    ]


def test_length_mismatch_raises():
    with pytest.raises(ValueError):
        confusion_matrix([1, 0], [1])


def test_empty_input_raises():
    with pytest.raises(ValueError):
        precision_recall_f1([], [])


# ---- per_class_scores ----

def test_per_class_scores_binary():
    y_true = [1, 1, 1, 0, 0]
    y_pred = [1, 0, 0, 1, 0]
    scores = per_class_scores(y_true, y_pred)
    p1, r1, f1 = scores[1]
    assert p1 == pytest.approx(1 / 2)
    assert r1 == pytest.approx(1 / 3)
    assert f1 == pytest.approx(0.4)
    p0, r0, f0 = scores[0]
    assert p0 == pytest.approx(1 / 3)
    assert r0 == pytest.approx(1 / 2)
    assert f0 == pytest.approx(0.4)


def test_per_class_scores_zero_division_is_zero():
    # ไม่มีการทำนายเป็น 1 เลย
    scores = per_class_scores([0, 0, 1], [0, 0, 0])
    assert scores[1] == (0.0, 0.0, 0.0)
    p0, r0, f0 = scores[0]
    assert p0 == pytest.approx(2 / 3)
    assert r0 == pytest.approx(1.0)
    assert f0 == pytest.approx(0.8)


# ---- precision_recall_f1 ----

def test_macro_average():
    p, r, f = precision_recall_f1(Y_TRUE, Y_PRED, average="macro")
    expected = (1.0 + 0.5 + 2 / 3) / 3
    assert p == pytest.approx(expected)
    assert r == pytest.approx(expected)
    assert f == pytest.approx(expected)


def test_micro_average():
    p, r, f = precision_recall_f1(Y_TRUE, Y_PRED, average="micro")
    assert p == pytest.approx(4 / 6)
    assert r == pytest.approx(4 / 6)
    assert f == pytest.approx(4 / 6)


def test_macro_and_micro_differ_on_imbalanced_data():
    y_true = [0] * 8 + [1] * 2
    y_pred = [0] * 10
    macro = precision_recall_f1(y_true, y_pred, average="macro")
    micro = precision_recall_f1(y_true, y_pred, average="micro")
    # label 0: P 0.8, R 1.0, F1 8/9; label 1: ทุกค่าเป็น 0
    assert macro == pytest.approx((0.4, 0.5, 4 / 9))
    assert micro == pytest.approx((0.8, 0.8, 0.8))


def test_unknown_average_raises():
    with pytest.raises(ValueError):
        precision_recall_f1(Y_TRUE, Y_PRED, average="weighted")
