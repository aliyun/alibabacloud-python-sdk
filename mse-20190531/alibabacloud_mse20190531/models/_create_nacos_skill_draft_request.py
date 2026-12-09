# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateNacosSkillDraftRequest(DaraModel):
    def __init__(
        self,
        based_on_version: str = None,
        commit_msg: str = None,
        instance_id: str = None,
        namespace_id: str = None,
        skill_card: str = None,
        skill_name: str = None,
        target_version: str = None,
    ):
        # The version based on which the skill is forked. If you do not specify this parameter, a new skill is created.
        self.based_on_version = based_on_version
        # The commit message.
        self.commit_msg = commit_msg
        # The ID of the Nacos instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The ID of the namespace in the specified Nacos instance. To use the default namespace, explicitly specify public.
        # 
        # This parameter is required.
        self.namespace_id = namespace_id
        # The JSON string of the skill card, which contains the complete skill information.
        self.skill_card = skill_card
        # The name of the skill.
        # 
        # This parameter is required.
        self.skill_name = skill_name
        # The specified draft version number. If you do not specify this parameter, the version number is automatically incremented.
        self.target_version = target_version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.based_on_version is not None:
            result['BasedOnVersion'] = self.based_on_version

        if self.commit_msg is not None:
            result['CommitMsg'] = self.commit_msg

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.namespace_id is not None:
            result['NamespaceId'] = self.namespace_id

        if self.skill_card is not None:
            result['SkillCard'] = self.skill_card

        if self.skill_name is not None:
            result['SkillName'] = self.skill_name

        if self.target_version is not None:
            result['TargetVersion'] = self.target_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BasedOnVersion') is not None:
            self.based_on_version = m.get('BasedOnVersion')

        if m.get('CommitMsg') is not None:
            self.commit_msg = m.get('CommitMsg')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('NamespaceId') is not None:
            self.namespace_id = m.get('NamespaceId')

        if m.get('SkillCard') is not None:
            self.skill_card = m.get('SkillCard')

        if m.get('SkillName') is not None:
            self.skill_name = m.get('SkillName')

        if m.get('TargetVersion') is not None:
            self.target_version = m.get('TargetVersion')

        return self

