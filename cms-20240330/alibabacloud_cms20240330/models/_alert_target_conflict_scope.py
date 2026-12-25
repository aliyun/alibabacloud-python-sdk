# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class AlertTargetConflictScope(DaraModel):
    def __init__(
        self,
        object_types: List[str] = None,
        snapshot_consistent_across_detection: bool = None,
        source_systems: List[str] = None,
        target_system: str = None,
        workspace_filtered: bool = None,
    ):
        # 固定为 CONTACT、CONTACT_GROUP、ALERT_ROBOT、WEBHOOK，字符串数组，不含排班。
        self.object_types = object_types
        # 布尔值，本期不承诺整户单瞬间快照，读取起止时间仍单独提供。
        self.snapshot_consistent_across_detection = snapshot_consistent_across_detection
        # 固定为 CMS、ARMS，类型为字符串数组。
        self.source_systems = source_systems
        # 固定为 OBS，表示 CMS 2.0 对照对象。
        self.target_system = target_system
        # 布尔值，本期固定账号完整范围，不按工作空间过滤。
        self.workspace_filtered = workspace_filtered

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.object_types is not None:
            result['objectTypes'] = self.object_types

        if self.snapshot_consistent_across_detection is not None:
            result['snapshotConsistentAcrossDetection'] = self.snapshot_consistent_across_detection

        if self.source_systems is not None:
            result['sourceSystems'] = self.source_systems

        if self.target_system is not None:
            result['targetSystem'] = self.target_system

        if self.workspace_filtered is not None:
            result['workspaceFiltered'] = self.workspace_filtered

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('objectTypes') is not None:
            self.object_types = m.get('objectTypes')

        if m.get('snapshotConsistentAcrossDetection') is not None:
            self.snapshot_consistent_across_detection = m.get('snapshotConsistentAcrossDetection')

        if m.get('sourceSystems') is not None:
            self.source_systems = m.get('sourceSystems')

        if m.get('targetSystem') is not None:
            self.target_system = m.get('targetSystem')

        if m.get('workspaceFiltered') is not None:
            self.workspace_filtered = m.get('workspaceFiltered')

        return self

