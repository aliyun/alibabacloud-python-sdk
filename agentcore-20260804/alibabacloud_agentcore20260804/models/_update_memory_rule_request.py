# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateMemoryRuleRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateMemoryRuleRequestBody = None,
    ):
        # The request body for this operation.
        # 
        # This parameter is required.
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.UpdateMemoryRuleRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class UpdateMemoryRuleRequestBody(DaraModel):
    def __init__(
        self,
        description: str = None,
        enabled: bool = None,
        name: str = None,
        strategy: main_models.UpdateMemoryRuleRequestBodyStrategy = None,
        trigger: main_models.UpdateMemoryRuleRequestBodyTrigger = None,
    ):
        # The description of the memory rule. The description can be up to 1,024 characters in length.
        self.description = description
        # Specifies whether the rule is enabled.
        self.enabled = enabled
        # The name of the memory rule. The name must be 1 to 128 characters in length.
        self.name = name
        # The memory extraction strategy, including the strategy type and custom extraction requirements.
        self.strategy = strategy
        # The newly configured conditions replace the existing conditions. Extraction is triggered when any condition is met. If omitted, the original settings are retained. If {} is passed, the system default policy is restored.
        self.trigger = trigger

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
        if self.description is not None:
            result['description'] = self.description

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.name is not None:
            result['name'] = self.name

        if self.strategy is not None:
            result['strategy'] = self.strategy.to_map()

        if self.trigger is not None:
            result['trigger'] = self.trigger.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('strategy') is not None:
            temp_model = main_models.UpdateMemoryRuleRequestBodyStrategy()
            self.strategy = temp_model.from_map(m.get('strategy'))

        if m.get('trigger') is not None:
            temp_model = main_models.UpdateMemoryRuleRequestBodyTrigger()
            self.trigger = temp_model.from_map(m.get('trigger'))

        return self

class UpdateMemoryRuleRequestBodyTrigger(DaraModel):
    def __init__(
        self,
        interval_seconds: int = None,
        message_count: int = None,
        token_count: int = None,
    ):
        # Timing starts from the first new message in the same session. Extraction is triggered after the specified time elapses. Valid values: 10 to 3000.
        self.interval_seconds = interval_seconds
        # Extraction is triggered when the cumulative number of new messages in the same session reaches the specified threshold. Valid values: 1 to 50.
        self.message_count = message_count
        # Extraction is triggered when the cumulative number of tokens in the text of new messages within the same session reaches the specified threshold. Valid values: 100 to 500000. If the message count is not configured simultaneously, extraction is also triggered when the cumulative number of messages reaches 100.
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

class UpdateMemoryRuleRequestBodyStrategy(DaraModel):
    def __init__(
        self,
        instruction: str = None,
        type: str = None,
    ):
        # The extraction requirements to update. If omitted, the original value is retained. If an empty string is provided, the value is cleared. The auto type does not support non-empty instructions. When switching to auto, you must clear existing instructions.
        self.instruction = instruction
        # The type of the memory extraction strategy. Valid values: auto (automatic extraction, which currently generates semantic memories), semantic (semantic memory), skill (skill memory), user_profile (user preference), and session_summary (session summary).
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

