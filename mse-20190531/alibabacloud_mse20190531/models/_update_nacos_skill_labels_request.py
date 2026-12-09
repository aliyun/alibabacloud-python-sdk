# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateNacosSkillLabelsRequest(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        labels: str = None,
        namespace_id: str = None,
        skill_name: str = None,
    ):
        # The ID of the Nacos instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The JSON string for the version label mapping.
        # 
        # This parameter is required.
        self.labels = labels
        # The namespace ID of the destination Nacos instance. To use the default namespace, explicitly pass public.
        # 
        # This parameter is required.
        self.namespace_id = namespace_id
        # The name of the Skill.
        # 
        # This parameter is required.
        self.skill_name = skill_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.labels is not None:
            result['Labels'] = self.labels

        if self.namespace_id is not None:
            result['NamespaceId'] = self.namespace_id

        if self.skill_name is not None:
            result['SkillName'] = self.skill_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Labels') is not None:
            self.labels = m.get('Labels')

        if m.get('NamespaceId') is not None:
            self.namespace_id = m.get('NamespaceId')

        if m.get('SkillName') is not None:
            self.skill_name = m.get('SkillName')

        return self

