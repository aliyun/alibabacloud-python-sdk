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
        # The list of object types, which is fixed to CONTACT, CONTACT_GROUP, ALERT_ROBOT, and WEBHOOK, returned as a string array and excluding on-call schedules.
        self.object_types = object_types
        # The Boolean value that indicates whether a consistent snapshot is guaranteed during detection. For the current phase, an instantaneous snapshot for the entire account is not guaranteed, and the read start and end times are provided separately.
        self.snapshot_consistent_across_detection = snapshot_consistent_across_detection
        # The list of source systems, which is fixed to CMS and ARMS and returned as a string array.
        self.source_systems = source_systems
        # The target system, which is fixed to OBS and represents the reference object for CMS 2.0.
        self.target_system = target_system
        # The Boolean value that indicates whether to filter by workspace. For the current phase, this is fixed to the full account scope and is not filtered by workspace.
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

