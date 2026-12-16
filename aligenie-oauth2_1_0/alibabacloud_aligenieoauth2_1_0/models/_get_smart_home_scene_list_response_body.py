# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aligenieoauth2_1_0 import models as main_models
from darabonba.model import DaraModel

class GetSmartHomeSceneListResponseBody(DaraModel):
    def __init__(
        self,
        family_scene_list: List[main_models.GetSmartHomeSceneListResponseBodyFamilySceneList] = None,
        request_id: str = None,
    ):
        # Family-dimension scenario List
        self.family_scene_list = family_scene_list
        # Request ID
        self.request_id = request_id

    def validate(self):
        if self.family_scene_list:
            for v1 in self.family_scene_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['FamilySceneList'] = []
        if self.family_scene_list is not None:
            for k1 in self.family_scene_list:
                result['FamilySceneList'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.family_scene_list = []
        if m.get('FamilySceneList') is not None:
            for k1 in m.get('FamilySceneList'):
                temp_model = main_models.GetSmartHomeSceneListResponseBodyFamilySceneList()
                self.family_scene_list.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetSmartHomeSceneListResponseBodyFamilySceneList(DaraModel):
    def __init__(
        self,
        family_id: str = None,
        family_name: str = None,
        scene_list: List[main_models.GetSmartHomeSceneListResponseBodyFamilySceneListSceneList] = None,
    ):
        # Family ID
        self.family_id = family_id
        # Family Name
        self.family_name = family_name
        # Scenario List
        self.scene_list = scene_list

    def validate(self):
        if self.scene_list:
            for v1 in self.scene_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.family_id is not None:
            result['familyId'] = self.family_id

        if self.family_name is not None:
            result['familyName'] = self.family_name

        result['sceneList'] = []
        if self.scene_list is not None:
            for k1 in self.scene_list:
                result['sceneList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('familyId') is not None:
            self.family_id = m.get('familyId')

        if m.get('familyName') is not None:
            self.family_name = m.get('familyName')

        self.scene_list = []
        if m.get('sceneList') is not None:
            for k1 in m.get('sceneList'):
                temp_model = main_models.GetSmartHomeSceneListResponseBodyFamilySceneListSceneList()
                self.scene_list.append(temp_model.from_map(k1))

        return self

class GetSmartHomeSceneListResponseBodyFamilySceneListSceneList(DaraModel):
    def __init__(
        self,
        scene_id: str = None,
        scene_name: str = None,
    ):
        # Scenario ID
        self.scene_id = scene_id
        # Scenario Name
        self.scene_name = scene_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.scene_id is not None:
            result['SceneId'] = self.scene_id

        if self.scene_name is not None:
            result['SceneName'] = self.scene_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SceneId') is not None:
            self.scene_id = m.get('SceneId')

        if m.get('SceneName') is not None:
            self.scene_name = m.get('SceneName')

        return self

