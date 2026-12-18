# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateMemoryRuleResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.UpdateMemoryRuleResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The code returned for the request.
        self.code = code
        # The processing result of the request.
        self.data = data
        # The HTTP status code returned for the request.
        self.http_status_code = http_status_code
        # The description of the request processing result.
        self.message = message
        # The unique identifier of the request. Provide this value when troubleshooting API call issues.
        self.request_id = request_id
        # Indicates whether the request was successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.UpdateMemoryRuleResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class UpdateMemoryRuleResponseBodyData(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        description: str = None,
        enabled: bool = None,
        memory_store_id: str = None,
        name: str = None,
        rule_id: str = None,
        strategy: main_models.UpdateMemoryRuleResponseBodyDataStrategy = None,
        trigger: main_models.UpdateMemoryRuleResponseBodyDataTrigger = None,
        updated_at: str = None,
    ):
        # The creation time in RFC 3339 format with a time zone.
        # 
        # This parameter is required.
        self.created_at = created_at
        # The description of the memory rule. The description can be up to 1,024 characters in length.
        self.description = description
        # Specifies whether the rule is enabled.
        # 
        # This parameter is required.
        self.enabled = enabled
        # The unique identifier of the memory store.
        # 
        # This parameter is required.
        self.memory_store_id = memory_store_id
        # The name of the memory rule. The name must be 1 to 128 characters in length.
        # 
        # This parameter is required.
        self.name = name
        # The unique ID of the memory rule.
        # 
        # This parameter is required.
        self.rule_id = rule_id
        # The memory extraction strategy, including the strategy type and custom extraction requirements.
        # 
        # This parameter is required.
        self.strategy = strategy
        # The custom conditions returned after default values are populated. Extraction is triggered when any condition is met. This field is not returned when the system default policy is used.
        self.trigger = trigger
        # The last update time in RFC 3339 format with a time zone.
        # 
        # This parameter is required.
        self.updated_at = updated_at

    def validate(self):
        if self.strategy:
            self.strategy.validate()
        if self.trigger:
            self.trigger.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.description is not None:
            result['description'] = self.description

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.memory_store_id is not None:
            result['memoryStoreId'] = self.memory_store_id

        if self.name is not None:
            result['name'] = self.name

        if self.rule_id is not None:
            result['ruleId'] = self.rule_id

        if self.strategy is not None:
            result['strategy'] = self.strategy.to_map()

        if self.trigger is not None:
            result['trigger'] = self.trigger.to_map()

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('memoryStoreId') is not None:
            self.memory_store_id = m.get('memoryStoreId')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('ruleId') is not None:
            self.rule_id = m.get('ruleId')

        if m.get('strategy') is not None:
            temp_model = main_models.UpdateMemoryRuleResponseBodyDataStrategy()
            self.strategy = temp_model.from_map(m.get('strategy'))

        if m.get('trigger') is not None:
            temp_model = main_models.UpdateMemoryRuleResponseBodyDataTrigger()
            self.trigger = temp_model.from_map(m.get('trigger'))

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

class UpdateMemoryRuleResponseBodyDataTrigger(DaraModel):
    def __init__(
        self,
        interval_seconds: int = None,
        message_count: int = None,
        token_count: int = None,
    ):
        # The time interval after which extraction is triggered. Timing starts when the server receives the earliest message to be extracted in the same session. Subsequent messages do not reset the timer. Extraction is not triggered if there are no messages to be extracted. Unit: seconds. Valid values: 10 to 3,000. Default value: 20.
        self.interval_seconds = interval_seconds
        # The threshold for the cumulative number of messages to be extracted in the same session. Each message is counted once, regardless of the role and message type. Valid values: 1 to 50. Default value: 6.
        self.message_count = message_count
        # The threshold for the cumulative number of tokens in the text of messages to be extracted in the same session. Valid values: 100 to 500,000. Default value: 5,000.
        self.token_count = token_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.interval_seconds is not None:
            result['intervalSeconds'] = self.interval_seconds

        if self.message_count is not None:
            result['messageCount'] = self.message_count

        if self.token_count is not None:
            result['tokenCount'] = self.token_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('intervalSeconds') is not None:
            self.interval_seconds = m.get('intervalSeconds')

        if m.get('messageCount') is not None:
            self.message_count = m.get('messageCount')

        if m.get('tokenCount') is not None:
            self.token_count = m.get('tokenCount')

        return self

class UpdateMemoryRuleResponseBodyDataStrategy(DaraModel):
    def __init__(
        self,
        instruction: str = None,
        type: str = None,
    ):
        # The custom extraction requirements used to limit the content to be retained. If a conflict occurs with the memory store extraction instruction, this rule takes precedence. Non-empty instructions are not supported for the auto type.
        self.instruction = instruction
        # The type of the memory extraction strategy. Valid values: auto (automatic extraction, which currently generates semantic memories), semantic (semantic memory), skill (skill memory), user_profile (user preference), and session_summary (session summary).
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instruction is not None:
            result['instruction'] = self.instruction

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instruction') is not None:
            self.instruction = m.get('instruction')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

