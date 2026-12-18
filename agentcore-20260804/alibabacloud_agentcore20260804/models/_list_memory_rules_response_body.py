# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class ListMemoryRulesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        items: List[main_models.ListMemoryRulesResponseBodyItems] = None,
        max_results: int = None,
        message: str = None,
        next_token: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The result code of the request.
        self.code = code
        # The HTTP status code corresponding to the request processing result.
        self.http_status_code = http_status_code
        # The records on the current page.
        self.items = items
        # The maximum number of records to return per page. Default value: 100. Valid values: 1 to 100.
        self.max_results = max_results
        # The description of the request processing result.
        self.message = message
        # The token for the next page. If this parameter is not returned, no more results exist.
        self.next_token = next_token
        # The unique ID of the request. You can provide this value when troubleshooting call issues.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success
        # The total number of records that meet the filter conditions. This field may be empty if statistics are not provided.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.message is not None:
            result['message'] = self.message

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListMemoryRulesResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListMemoryRulesResponseBodyItems(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        description: str = None,
        enabled: bool = None,
        memory_store_id: str = None,
        name: str = None,
        rule_id: str = None,
        strategy: main_models.ListMemoryRulesResponseBodyItemsStrategy = None,
        trigger: main_models.ListMemoryRulesResponseBodyItemsTrigger = None,
        updated_at: str = None,
    ):
        # The time when the rule was created. The time is displayed in the RFC 3339 format with a time zone.
        # 
        # This parameter is required.
        self.created_at = created_at
        # The description of the memory rule. The description can be up to 1,024 characters in length.
        self.description = description
        # Specifies whether the rule is enabled.
        # 
        # This parameter is required.
        self.enabled = enabled
        # The unique ID of the memory store.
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
        # The custom conditions with default values filled in. Extraction is triggered when any condition is met. This field is not returned when the system default strategy is used.
        self.trigger = trigger
        # The time when the rule was last updated. The time is displayed in the RFC 3339 format with a time zone.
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
            temp_model = main_models.ListMemoryRulesResponseBodyItemsStrategy()
            self.strategy = temp_model.from_map(m.get('strategy'))

        if m.get('trigger') is not None:
            temp_model = main_models.ListMemoryRulesResponseBodyItemsTrigger()
            self.trigger = temp_model.from_map(m.get('trigger'))

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

class ListMemoryRulesResponseBodyItemsTrigger(DaraModel):
    def __init__(
        self,
        interval_seconds: int = None,
        message_count: int = None,
        token_count: int = None,
    ):
        # The time interval for triggering extraction. Timing starts when the server receives the earliest message to be extracted in the same session, and extraction is triggered when the specified interval is reached. Subsequent messages do not reset the timer. Extraction is not triggered when there are no messages to be extracted. Unit: seconds. Valid values: 10 to 3,000. Default value for custom settings: 20.
        self.interval_seconds = interval_seconds
        # The threshold for the number of messages to be extracted in the same session. Extraction is triggered when the cumulative number of messages reaches this value. Each message is counted once, regardless of the role and message type. Valid values: 1 to 50. Default value for custom settings: 6.
        self.message_count = message_count
        # The threshold for the number of tokens in the text of messages to be extracted in the same session. Extraction is triggered when the cumulative number of tokens reaches this value. Valid values: 100 to 500,000. Default value for custom settings: 5,000.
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

class ListMemoryRulesResponseBodyItemsStrategy(DaraModel):
    def __init__(
        self,
        instruction: str = None,
        type: str = None,
    ):
        # The custom extraction requirements used to restrict the content to be retained. If a conflict occurs with the memory store extraction instruction, the settings of this rule prevail. The auto type does not support non-empty instructions.
        self.instruction = instruction
        # The type of the memory extraction strategy. Valid values:
        # - auto: Automatic extraction, which currently generates semantic memories.
        # - semantic: Semantic memory.
        # - skill: Skill memory.
        # - user_profile: User preference.
        # - session_summary: Session summary.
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

