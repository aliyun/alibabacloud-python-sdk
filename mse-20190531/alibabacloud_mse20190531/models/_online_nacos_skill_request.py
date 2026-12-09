# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OnlineNacosSkillRequest(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        namespace_id: str = None,
        scope: str = None,
        skill_name: str = None,
        skill_version: str = None,
    ):
        # The ID of the Nacos instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The ID of the namespace in the target Nacos instance. To use the default namespace, explicitly pass public.
        # 
        # This parameter is required.
        self.namespace_id = namespace_id
        # The scope of the operation. Valid values: skill (the entire skill) and version (a specified version).
        self.scope = scope
        # The name of the skill.
        # 
        # This parameter is required.
        self.skill_name = skill_name
        # The version number. This parameter is required when the scope is set to version.
        self.skill_version = skill_version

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

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.skill_name is not None:
            result['SkillName'] = self.skill_name

        if self.skill_version is not None:
            result['SkillVersion'] = self.skill_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('NamespaceId') is not None:
            self.namespace_id = m.get('NamespaceId')

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('SkillName') is not None:
            self.skill_name = m.get('SkillName')

        if m.get('SkillVersion') is not None:
            self.skill_version = m.get('SkillVersion')

        return self

