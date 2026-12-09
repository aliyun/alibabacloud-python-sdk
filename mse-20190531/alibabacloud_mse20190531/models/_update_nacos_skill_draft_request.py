# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateNacosSkillDraftRequest(DaraModel):
    def __init__(
        self,
        commit_msg: str = None,
        instance_id: str = None,
        namespace_id: str = None,
        skill_card: str = None,
        skill_name: str = None,
    ):
        # The commit message.
        self.commit_msg = commit_msg
        # The Nacos instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The namespace ID of the target Nacos instance. Explicitly pass public for the default namespace.
        # 
        # This parameter is required.
        self.namespace_id = namespace_id
        # The JSON string of the skill card, which contains the complete skill information.
        # 
        # This parameter is required.
        self.skill_card = skill_card
        # The skill name.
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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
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

        return self

