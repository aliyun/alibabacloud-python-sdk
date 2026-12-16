# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aligenieoauth2_1_0 import models as main_models
from darabonba.model import DaraModel

class GetSceneListResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        scene_list: List[main_models.GetSceneListResponseBodySceneList] = None,
    ):
        # request ID
        self.request_id = request_id
        # scenario List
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
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['SceneList'] = []
        if self.scene_list is not None:
            for k1 in self.scene_list:
                result['SceneList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.scene_list = []
        if m.get('SceneList') is not None:
            for k1 in m.get('SceneList'):
                temp_model = main_models.GetSceneListResponseBodySceneList()
                self.scene_list.append(temp_model.from_map(k1))

        return self

class GetSceneListResponseBodySceneList(DaraModel):
    def __init__(
        self,
        scene_id: str = None,
        scene_name: str = None,
    ):
        # Scene ID
        self.scene_id = scene_id
        # Scene Name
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

