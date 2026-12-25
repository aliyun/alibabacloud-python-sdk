# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ValidateResponseRuleRequest(DaraModel):
    def __init__(
        self,
        input_mode: str = None,
        lang: str = None,
        region_id: str = None,
        response_action_config: str = None,
        response_action_type: str = None,
        response_execution_condition: str = None,
        response_execution_mode: str = None,
        response_rule_id: int = None,
        response_trigger_type: str = None,
        return_samples: bool = None,
        role_for: int = None,
        role_type: int = None,
        samples_json: str = None,
        source_ids_json: str = None,
        source_type: str = None,
    ):
        # The sample input mode. You cannot use both modes at the same time.
        # 
        # - **NORMALIZED**: Use the normalized samples in SamplesJson (default).
        # - **SOURCE_IDS**: Read the current snapshot based on SourceType and SourceIdsJson to retrieve up to 100 samples.
        self.input_mode = input_mode
        # The language of the response message.
        # 
        # - **zh**: Chinese (default).
        # - **en**: English.
        self.lang = lang
        # The region where the data management center is located.
        # 
        # - **cn-hangzhou**: Assets in the Chinese mainland and Hong Kong (China).
        # - **ap-southeast-1**: Assets outside the Chinese mainland.
        self.region_id = region_id
        # The JSON array string of the action configuration. When you add an alert tag, the value of eventTag is a JSON string of the tag array.
        self.response_action_config = response_action_config
        # The action type. Separate multiple values with commas. If no action type is specified, the simulation result is UNKNOWN.
        # 
        # - **doPlaybook**: Run a playbook.
        # - **changeEventStatus**: Change the event status.
        # - **changeThreatLevel**: Change the event threat level.
        # - **addEventTag**: Add an event tag.
        # - **deleteEventTag**: Delete an event tag.
        # - **alertWhitelist**: Add an alert to the whitelist.
        # - **changeAlertStatus**: Change the alert status.
        # - **addAlertTag**: Add an alert tag.
        # - **deleteAlertTag**: Delete an alert tag.
        self.response_action_type = response_action_type
        # The JSON string of the matching condition. This parameter is required when you simulate a new rule. The maximum size is 64 KiB. The expression can contain up to 100 nodes. The depth of the root node is 0, and the maximum depth is 12.
        # 
        # The logic parameter specifies how subconditions are combined.
        # 
        # - **&**: All conditions are met.
        # - **|**: At least one condition is met.
        self.response_execution_condition = response_execution_condition
        # The rule execution mode. In simulation, neither mode executes actions.
        # 
        # - **EXECUTE**: Formal execution.
        # - **WATCH**: Records only the evaluation results and does not execute actions.
        self.response_execution_mode = response_execution_mode
        # The ID of the saved rule. This parameter is not required when you simulate a new rule.
        self.response_rule_id = response_rule_id
        # The trigger type. This parameter is required when you simulate a new rule.
        # 
        # - **alert**: Alert generated.
        # - **event**: Event generated.
        # - **event_update**: Event updated.
        # - **event_modify**: Compatible value for event update.
        self.response_trigger_type = response_trigger_type
        # Specifies whether to return the simulated samples.
        # 
        # - **true**: Returns the samples. The total size of the samples and source information does not exceed 50 KiB.
        # - **false**: Does not return the samples (default).
        self.return_samples = return_samples
        # The ID of the member accounts specified when an administrator views member data.
        self.role_for = role_for
        # The view type.
        # 
        # - **0**: Current Alibaba Cloud account.
        # - **1**: All accounts in the enterprise.
        self.role_type = role_type
        # The JSON array string of normalized samples. This parameter is required in NORMALIZED mode. The array must contain 1 to 100 objects, and the maximum size is 256 KiB. Samples must contain the fields referenced in the condition. For the event type, the data_type field must also be provided.
        self.samples_json = samples_json
        # The JSON array string of source IDs. This parameter is required in SOURCE_IDS mode. The array must contain 1 to 20 IDs, and the maximum size is 4,096 bytes. Each ID must be 1 to 128 characters in length, start with a letter or a digit, and can contain letters, digits, underscores (_), periods (.), colons (:), and hyphens (-). If duplicate IDs exist, only the first occurrence is retained.
        self.source_ids_json = source_ids_json
        # The source type. This parameter is required in SOURCE_IDS mode.
        # 
        # - **alert**: Alert.
        # - **incident**: Event.
        self.source_type = source_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input_mode is not None:
            result['InputMode'] = self.input_mode

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.response_action_config is not None:
            result['ResponseActionConfig'] = self.response_action_config

        if self.response_action_type is not None:
            result['ResponseActionType'] = self.response_action_type

        if self.response_execution_condition is not None:
            result['ResponseExecutionCondition'] = self.response_execution_condition

        if self.response_execution_mode is not None:
            result['ResponseExecutionMode'] = self.response_execution_mode

        if self.response_rule_id is not None:
            result['ResponseRuleId'] = self.response_rule_id

        if self.response_trigger_type is not None:
            result['ResponseTriggerType'] = self.response_trigger_type

        if self.return_samples is not None:
            result['ReturnSamples'] = self.return_samples

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        if self.role_type is not None:
            result['RoleType'] = self.role_type

        if self.samples_json is not None:
            result['SamplesJson'] = self.samples_json

        if self.source_ids_json is not None:
            result['SourceIdsJson'] = self.source_ids_json

        if self.source_type is not None:
            result['SourceType'] = self.source_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InputMode') is not None:
            self.input_mode = m.get('InputMode')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResponseActionConfig') is not None:
            self.response_action_config = m.get('ResponseActionConfig')

        if m.get('ResponseActionType') is not None:
            self.response_action_type = m.get('ResponseActionType')

        if m.get('ResponseExecutionCondition') is not None:
            self.response_execution_condition = m.get('ResponseExecutionCondition')

        if m.get('ResponseExecutionMode') is not None:
            self.response_execution_mode = m.get('ResponseExecutionMode')

        if m.get('ResponseRuleId') is not None:
            self.response_rule_id = m.get('ResponseRuleId')

        if m.get('ResponseTriggerType') is not None:
            self.response_trigger_type = m.get('ResponseTriggerType')

        if m.get('ReturnSamples') is not None:
            self.return_samples = m.get('ReturnSamples')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        if m.get('RoleType') is not None:
            self.role_type = m.get('RoleType')

        if m.get('SamplesJson') is not None:
            self.samples_json = m.get('SamplesJson')

        if m.get('SourceIdsJson') is not None:
            self.source_ids_json = m.get('SourceIdsJson')

        if m.get('SourceType') is not None:
            self.source_type = m.get('SourceType')

        return self

