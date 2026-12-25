# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_csas20230120 import models as main_models
from darabonba.model import DaraModel

class DownloadControlPolicy(DaraModel):
    def __init__(
        self,
        description: str = None,
        dev_tags: List[str] = None,
        device_group_ids: List[str] = None,
        download_action: str = None,
        match_expression: main_models.DownloadControlMatchExpression = None,
        match_mode: str = None,
        policy_id: str = None,
        policy_name: str = None,
        pop_hint_config: main_models.DownloadControlHintConfig = None,
        priority: int = None,
        status: str = None,
        target_ids: List[str] = None,
        target_type: str = None,
        user_group_ids: List[str] = None,
    ):
        self.description = description
        self.dev_tags = dev_tags
        self.device_group_ids = device_group_ids
        self.download_action = download_action
        self.match_expression = match_expression
        self.match_mode = match_mode
        self.policy_id = policy_id
        self.policy_name = policy_name
        self.pop_hint_config = pop_hint_config
        self.priority = priority
        self.status = status
        self.target_ids = target_ids
        self.target_type = target_type
        self.user_group_ids = user_group_ids

    def validate(self):
        if self.match_expression:
            self.match_expression.validate()
        if self.pop_hint_config:
            self.pop_hint_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.dev_tags is not None:
            result['DevTags'] = self.dev_tags

        if self.device_group_ids is not None:
            result['DeviceGroupIds'] = self.device_group_ids

        if self.download_action is not None:
            result['DownloadAction'] = self.download_action

        if self.match_expression is not None:
            result['MatchExpression'] = self.match_expression.to_map()

        if self.match_mode is not None:
            result['MatchMode'] = self.match_mode

        if self.policy_id is not None:
            result['PolicyId'] = self.policy_id

        if self.policy_name is not None:
            result['PolicyName'] = self.policy_name

        if self.pop_hint_config is not None:
            result['PopHintConfig'] = self.pop_hint_config.to_map()

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.status is not None:
            result['Status'] = self.status

        if self.target_ids is not None:
            result['TargetIds'] = self.target_ids

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        if self.user_group_ids is not None:
            result['UserGroupIds'] = self.user_group_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DevTags') is not None:
            self.dev_tags = m.get('DevTags')

        if m.get('DeviceGroupIds') is not None:
            self.device_group_ids = m.get('DeviceGroupIds')

        if m.get('DownloadAction') is not None:
            self.download_action = m.get('DownloadAction')

        if m.get('MatchExpression') is not None:
            temp_model = main_models.DownloadControlMatchExpression()
            self.match_expression = temp_model.from_map(m.get('MatchExpression'))

        if m.get('MatchMode') is not None:
            self.match_mode = m.get('MatchMode')

        if m.get('PolicyId') is not None:
            self.policy_id = m.get('PolicyId')

        if m.get('PolicyName') is not None:
            self.policy_name = m.get('PolicyName')

        if m.get('PopHintConfig') is not None:
            temp_model = main_models.DownloadControlHintConfig()
            self.pop_hint_config = temp_model.from_map(m.get('PopHintConfig'))

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TargetIds') is not None:
            self.target_ids = m.get('TargetIds')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        if m.get('UserGroupIds') is not None:
            self.user_group_ids = m.get('UserGroupIds')

        return self

