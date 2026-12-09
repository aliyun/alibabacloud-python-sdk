# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ForcePublishNacosSkillVersionRequest(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        namespace_id: str = None,
        skill_name: str = None,
        skill_version: str = None,
        update_latest_label: bool = None,
    ):
        # The ID of the Nacos instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The ID of the namespace in the target Nacos instance. To use the default namespace, explicitly set this parameter to public.
        # 
        # This parameter is required.
        self.namespace_id = namespace_id
        # The name of the skill.
        # 
        # This parameter is required.
        self.skill_name = skill_name
        # The version number.
        # 
        # This parameter is required.
        self.skill_version = skill_version
        # Specifies whether to update the latest label.
        self.update_latest_label = update_latest_label

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.namespace_id is not None:
            result['NamespaceId'] = self.namespace_id

        if self.skill_name is not None:
            result['SkillName'] = self.skill_name

        if self.skill_version is not None:
            result['SkillVersion'] = self.skill_version

        if self.update_latest_label is not None:
            result['UpdateLatestLabel'] = self.update_latest_label

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('NamespaceId') is not None:
            self.namespace_id = m.get('NamespaceId')

        if m.get('SkillName') is not None:
            self.skill_name = m.get('SkillName')

        if m.get('SkillVersion') is not None:
            self.skill_version = m.get('SkillVersion')

        if m.get('UpdateLatestLabel') is not None:
            self.update_latest_label = m.get('UpdateLatestLabel')

        return self

