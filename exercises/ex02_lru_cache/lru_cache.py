"""LRU (Least Recently Used) cache ที่ get และ put ทำงานใน O(1)

ใช้ dict คู่กับ doubly linked list:
- dict เก็บ key -> node เพื่อหา node ได้ใน O(1)
- linked list เรียงจากใช้ล่าสุด (ฝั่ง head) ไปใช้นานที่สุด (ฝั่ง tail)
"""

from __future__ import annotations

from typing import Any, Hashable, Iterator


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key: Hashable = None, value: Any = None) -> None:
        self.key = key
        self.value = value
        self.prev: _Node | None = None
        self.next: _Node | None = None


class LRUCache:
    """Cache ที่เก็บได้ไม่เกิน capacity รายการ เมื่อเต็มจะลบรายการที่ไม่ได้ใช้นานที่สุดออก

    "ใช้" หมายถึงการ get ที่เจอ key หรือการ put (ทั้ง key ใหม่และ key เดิม)
    """

    def __init__(self, capacity: int) -> None:
        # capacity ต้องเป็นจำนวนเต็มบวก (bool เป็น subclass ของ int จึงต้องกันไว้ด้วย)
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity <= 0:
            raise ValueError(f"capacity must be a positive integer, got {capacity!r}")
        self.capacity = capacity
        self._map: dict[Hashable, _Node] = {}
        # sentinel nodes: head.next คือรายการที่ใช้ล่าสุด, tail.prev คือรายการที่ใช้นานที่สุด
        self._head = _Node()
        self._tail = _Node()
        self._head.next = self._tail
        self._tail.prev = self._head

    # ---- linked list helpers ----

    def _remove(self, node: _Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = node.next = None

    def _add_to_front(self, node: _Node) -> None:
        node.prev = self._head
        node.next = self._head.next
        self._head.next.prev = node
        self._head.next = node

    # ---- public API ----

    def get(self, key: Hashable, default: Any = None) -> Any:
        """คืนค่าของ key และนับว่า key นี้ถูกใช้ล่าสุด ถ้าไม่มี key คืน default"""
        node = self._map.get(key)
        if node is None:
            return default
        self._remove(node)
        self._add_to_front(node)
        return node.value

    def put(self, key: Hashable, value: Any) -> None:
        """เพิ่มหรืออัปเดตค่า แล้วนับว่า key นี้ถูกใช้ล่าสุด"""
        node = self._map.get(key)
        if node is not None:
            # key เดิม: อัปเดตค่าและย้ายไปหน้าสุด ไม่สร้าง node ซ้ำ
            node.value = value
            self._remove(node)
            self._add_to_front(node)
            return
        node = _Node(key, value)
        self._map[key] = node
        self._add_to_front(node)
        if len(self._map) > self.capacity:
            lru = self._tail.prev
            self._remove(lru)
            del self._map[lru.key]

    def keys(self) -> list[Hashable]:
        """คืน key ทั้งหมด เรียงจากใช้ล่าสุดไปใช้นานที่สุด"""
        return list(self._iter_keys())

    def _iter_keys(self) -> Iterator[Hashable]:
        node = self._head.next
        while node is not self._tail:
            yield node.key
            node = node.next

    def __len__(self) -> int:
        return len(self._map)

    def __contains__(self, key: Hashable) -> bool:
        """ตรวจว่ามี key หรือไม่ โดยไม่นับเป็นการใช้"""
        return key in self._map
