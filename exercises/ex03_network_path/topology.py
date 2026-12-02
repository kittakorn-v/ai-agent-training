"""Topology ตัวอย่างของเครือข่ายแล็ป (ข้อมูลสมมติ ไม่ใช่เครือข่ายจริง)

latency หน่วยเป็นมิลลิวินาที
"""

LAB_LINKS: list[tuple[str, str, float]] = [
    ("edge-fw", "vpn-gw", 1.0),
    ("edge-fw", "core-sw", 0.5),
    ("vpn-gw", "core-sw", 0.8),
    ("core-sw", "gpu-sw", 0.3),
    ("core-sw", "storage-sw", 0.4),
    ("core-sw", "office-sw", 0.6),
    ("gpu-sw", "gpu-node-1", 0.1),
    ("gpu-sw", "gpu-node-2", 0.1),
    ("gpu-sw", "storage-sw", 2.0),
    ("storage-sw", "nas", 0.2),
    ("office-sw", "dev-ws-1", 0.3),
    ("office-sw", "dev-ws-2", 0.3),
    ("dev-ws-1", "gpu-node-1", 5.0),  # สายตรงสำรอง ช้า
]
