# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExecuteSmartHomeSceneRequest(DaraModel):
    def __init__(
        self,
        family_id: str = None,
        scene_id: str = None,
    ):
        # Family ID
        # 
        # This parameter is required.
        self.family_id = family_id
        # Scenario ID
        # 
        # This parameter is required.
        self.scene_id = scene_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.family_id is not None:
            result['FamilyId'] = self.family_id

        if self.scene_id is not None:
            result['SceneId'] = self.scene_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FamilyId') is not None:
            self.family_id = m.get('FamilyId')

        if m.get('SceneId') is not None:
            self.scene_id = m.get('SceneId')

        return self

