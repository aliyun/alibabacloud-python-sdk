# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ReportGenerationTargetRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        event_id: str = None,
        generation_target: str = None,
        provider_app_id: str = None,
        provider_task_id: str = None,
    ):
        # The ID of the business instance to which the generation task belongs. Required. The value must be 1 to 96 characters in length and can contain letters, digits, periods, underscores, colons, and hyphens.
        # 
        # This parameter is required.
        self.biz_id = biz_id
        # The event ID. It is used only for event association and can vary across different retries of the same task. Required. The value must be 1 to 96 characters in length and can contain letters, digits, periods, underscores, colons, and hyphens.
        # 
        # This parameter is required.
        self.event_id = event_id
        # The target of the generation task. Required. Valid values: WXZ_1_0 and YUNQI_NATIVE.
        # 
        # This parameter is required.
        self.generation_target = generation_target
        # The ID of the partner application bound to the business instance in the current environment. Required. The value must be 1 to 96 characters in length and can contain letters, digits, periods, underscores, colons, and hyphens.
        # 
        # This parameter is required.
        self.provider_app_id = provider_app_id
        # The ID of the generation task in the partner application. Keep this value consistent during retries. Required. The value must be 1 to 96 characters in length and can contain letters, digits, periods, underscores, colons, and hyphens.
        # 
        # This parameter is required.
        self.provider_task_id = provider_task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.event_id is not None:
            result['EventId'] = self.event_id

        if self.generation_target is not None:
            result['GenerationTarget'] = self.generation_target

        if self.provider_app_id is not None:
            result['ProviderAppId'] = self.provider_app_id

        if self.provider_task_id is not None:
            result['ProviderTaskId'] = self.provider_task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('EventId') is not None:
            self.event_id = m.get('EventId')

        if m.get('GenerationTarget') is not None:
            self.generation_target = m.get('GenerationTarget')

        if m.get('ProviderAppId') is not None:
            self.provider_app_id = m.get('ProviderAppId')

        if m.get('ProviderTaskId') is not None:
            self.provider_task_id = m.get('ProviderTaskId')

        return self

