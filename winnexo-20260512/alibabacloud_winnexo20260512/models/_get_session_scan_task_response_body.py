# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class GetSessionScanTaskResponseBody(DaraModel):
    def __init__(
        self,
        agents: List[str] = None,
        all_positions: bool = None,
        analysis: main_models.GetSessionScanTaskResponseBodyAnalysis = None,
        analysis_type: str = None,
        blocked_reason: str = None,
        can_edit: bool = None,
        can_run: bool = None,
        code: str = None,
        definition_id: str = None,
        execution_mode: str = None,
        fixed_window: main_models.GetSessionScanTaskResponseBodyFixedWindow = None,
        graph_name: str = None,
        include_collaboration: bool = None,
        max_retry_count: int = None,
        message: str = None,
        name: str = None,
        next_run_at: str = None,
        request_id: str = None,
        requires_scope_confirmation: bool = None,
        scenario: str = None,
        schedule: main_models.GetSessionScanTaskResponseBodySchedule = None,
        schedule_enabled: bool = None,
        scope: main_models.GetSessionScanTaskResponseBodyScope = None,
        scope_semantics: str = None,
        updated_at: str = None,
        version: int = None,
    ):
        # The technical names of the positions. If you pass an empty array, all positions are included by default.
        self.agents = agents
        # Specifies whether to select all positions. If no position is specified, this feature is enabled by default.
        self.all_positions = all_positions
        # The analysis configuration required for custom analysis. This field is disabled for semantic optimization.
        self.analysis = analysis
        # The analysis type. Valid values:
        # - SEMANTIC: semantic optimization
        # - CUSTOM_ANALYSIS: custom analysis
        self.analysis_type = analysis_type
        # The identifier of the reason why the operation cannot be performed. This field is empty when the operation can be performed.
        self.blocked_reason = blocked_reason
        # Specifies whether you are allowed to edit the current manual task.
        self.can_edit = can_edit
        # Specifies whether you are allowed to manually run the current manual task.
        self.can_run = can_run
        # The business status code. A value of 200 indicates success. A failure returns a backend error code, such as ERR.* or InvalidParameter.*.
        self.code = code
        # The task definition ID returned by the create operation or the task list. The value must be a positive integer in string format.
        self.definition_id = definition_id
        # The execution mode. Valid values:
        # - MANUAL: manual execution
        # - SCHEDULED: scheduled execution
        self.execution_mode = execution_mode
        # The fixed time window required for manual tasks. The interval between the start time and the end time must be greater than zero and cannot exceed 30 days.
        self.fixed_window = fixed_window
        # The technical name of the graph associated with the analysis.
        self.graph_name = graph_name
        # Specifies whether to include collaboration groups. If no position is specified, this feature is enabled by default.
        self.include_collaboration = include_collaboration
        # The number of additional retries after an execution failure. Valid values: 1 to 5. Default value: 1.
        self.max_retry_count = max_retry_count
        # The error description. This field is empty when the request is successful.
        self.message = message
        # The task name. The name must be 1 to 30 characters in length after leading and trailing spaces are removed.
        self.name = name
        # The next scheduled execution time in UTC. This field is empty when the scheduled plan is disabled.
        self.next_run_at = next_run_at
        # The request tracking ID.
        self.request_id = request_id
        # Specifies whether you need to confirm the change in the data extraction criteria for historical tasks.
        self.requires_scope_confirmation = requires_scope_confirmation
        # The analysis scenario. Valid values:
        # - GENERAL: general analysis. This is the default value.
        # - FEEDBACK: thumbs-up and thumbs-down analysis
        # - CREDIT: actual deduction analysis
        self.scenario = scenario
        # The execution plan required for scheduled nodes. Scheduling is based on UTC+8.
        self.schedule = schedule
        # Specifies whether the scheduled plan is enabled. If this feature is disabled, scheduled execution is not triggered.
        self.schedule_enabled = schedule_enabled
        # The session scope. The union of personal and workspace scopes is used. At least one scope must be enabled.
        self.scope = scope
        # The time criteria for data extraction. The time is calculated based on the conversation creation time, response time, or feedback time.
        self.scope_semantics = scope_semantics
        # The most recent update time of the configuration. The time is displayed in UTC.
        self.updated_at = updated_at
        # The current task version. When you update the task, pass the version number returned by the most recent query.
        self.version = version

    def validate(self):
        if self.analysis:
            self.analysis.validate()
        if self.fixed_window:
            self.fixed_window.validate()
        if self.schedule:
            self.schedule.validate()
        if self.scope:
            self.scope.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agents is not None:
            result['agents'] = self.agents

        if self.all_positions is not None:
            result['allPositions'] = self.all_positions

        if self.analysis is not None:
            result['analysis'] = self.analysis.to_map()

        if self.analysis_type is not None:
            result['analysisType'] = self.analysis_type

        if self.blocked_reason is not None:
            result['blockedReason'] = self.blocked_reason

        if self.can_edit is not None:
            result['canEdit'] = self.can_edit

        if self.can_run is not None:
            result['canRun'] = self.can_run

        if self.code is not None:
            result['code'] = self.code

        if self.definition_id is not None:
            result['definitionId'] = self.definition_id

        if self.execution_mode is not None:
            result['executionMode'] = self.execution_mode

        if self.fixed_window is not None:
            result['fixedWindow'] = self.fixed_window.to_map()

        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        if self.include_collaboration is not None:
            result['includeCollaboration'] = self.include_collaboration

        if self.max_retry_count is not None:
            result['maxRetryCount'] = self.max_retry_count

        if self.message is not None:
            result['message'] = self.message

        if self.name is not None:
            result['name'] = self.name

        if self.next_run_at is not None:
            result['nextRunAt'] = self.next_run_at

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.requires_scope_confirmation is not None:
            result['requiresScopeConfirmation'] = self.requires_scope_confirmation

        if self.scenario is not None:
            result['scenario'] = self.scenario

        if self.schedule is not None:
            result['schedule'] = self.schedule.to_map()

        if self.schedule_enabled is not None:
            result['scheduleEnabled'] = self.schedule_enabled

        if self.scope is not None:
            result['scope'] = self.scope.to_map()

        if self.scope_semantics is not None:
            result['scopeSemantics'] = self.scope_semantics

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agents') is not None:
            self.agents = m.get('agents')

        if m.get('allPositions') is not None:
            self.all_positions = m.get('allPositions')

        if m.get('analysis') is not None:
            temp_model = main_models.GetSessionScanTaskResponseBodyAnalysis()
            self.analysis = temp_model.from_map(m.get('analysis'))

        if m.get('analysisType') is not None:
            self.analysis_type = m.get('analysisType')

        if m.get('blockedReason') is not None:
            self.blocked_reason = m.get('blockedReason')

        if m.get('canEdit') is not None:
            self.can_edit = m.get('canEdit')

        if m.get('canRun') is not None:
            self.can_run = m.get('canRun')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('definitionId') is not None:
            self.definition_id = m.get('definitionId')

        if m.get('executionMode') is not None:
            self.execution_mode = m.get('executionMode')

        if m.get('fixedWindow') is not None:
            temp_model = main_models.GetSessionScanTaskResponseBodyFixedWindow()
            self.fixed_window = temp_model.from_map(m.get('fixedWindow'))

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        if m.get('includeCollaboration') is not None:
            self.include_collaboration = m.get('includeCollaboration')

        if m.get('maxRetryCount') is not None:
            self.max_retry_count = m.get('maxRetryCount')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('nextRunAt') is not None:
            self.next_run_at = m.get('nextRunAt')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('requiresScopeConfirmation') is not None:
            self.requires_scope_confirmation = m.get('requiresScopeConfirmation')

        if m.get('scenario') is not None:
            self.scenario = m.get('scenario')

        if m.get('schedule') is not None:
            temp_model = main_models.GetSessionScanTaskResponseBodySchedule()
            self.schedule = temp_model.from_map(m.get('schedule'))

        if m.get('scheduleEnabled') is not None:
            self.schedule_enabled = m.get('scheduleEnabled')

        if m.get('scope') is not None:
            temp_model = main_models.GetSessionScanTaskResponseBodyScope()
            self.scope = temp_model.from_map(m.get('scope'))

        if m.get('scopeSemantics') is not None:
            self.scope_semantics = m.get('scopeSemantics')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class GetSessionScanTaskResponseBodyScope(DaraModel):
    def __init__(
        self,
        group: main_models.GetSessionScanTaskResponseBodyScopeGroup = None,
        personal: main_models.GetSessionScanTaskResponseBodyScopePersonal = None,
    ):
        # The workspace session scope. If this parameter is not specified, the workspace scope is disabled.
        self.group = group
        # The personal session scope. If this parameter is not specified, the personal scope is disabled.
        self.personal = personal

    def validate(self):
        if self.group:
            self.group.validate()
        if self.personal:
            self.personal.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group is not None:
            result['group'] = self.group.to_map()

        if self.personal is not None:
            result['personal'] = self.personal.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('group') is not None:
            temp_model = main_models.GetSessionScanTaskResponseBodyScopeGroup()
            self.group = temp_model.from_map(m.get('group'))

        if m.get('personal') is not None:
            temp_model = main_models.GetSessionScanTaskResponseBodyScopePersonal()
            self.personal = temp_model.from_map(m.get('personal'))

        return self

class GetSessionScanTaskResponseBodyScopePersonal(DaraModel):
    def __init__(
        self,
        conversation_types: List[str] = None,
        enabled: bool = None,
        feedback_users: List[main_models.GetSessionScanTaskResponseBodyScopePersonalFeedbackUsers] = None,
        initiators: List[str] = None,
    ):
        # The conversation types. Valid values:
        # - CHAT: regular conversation
        # - SKILL: skill conversation
        # - AUTOMATION: automation conversation
        # If you leave this field empty, all conversation types are included.
        self.conversation_types = conversation_types
        # Specifies whether to enable the personal scope. Default value: false.
        self.enabled = enabled
        # The users who provide feedback for thumbs-up and thumbs-down analysis. You can specify up to 200 users. If you leave this field empty, all feedback users are included.
        self.feedback_users = feedback_users
        # The initiator identifiers. If you leave this field empty, all initiators are included. This field is disabled for thumbs-up and thumbs-down analysis.
        self.initiators = initiators

    def validate(self):
        if self.feedback_users:
            for v1 in self.feedback_users:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conversation_types is not None:
            result['conversationTypes'] = self.conversation_types

        if self.enabled is not None:
            result['enabled'] = self.enabled

        result['feedbackUsers'] = []
        if self.feedback_users is not None:
            for k1 in self.feedback_users:
                result['feedbackUsers'].append(k1.to_map() if k1 else None)

        if self.initiators is not None:
            result['initiators'] = self.initiators

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('conversationTypes') is not None:
            self.conversation_types = m.get('conversationTypes')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        self.feedback_users = []
        if m.get('feedbackUsers') is not None:
            for k1 in m.get('feedbackUsers'):
                temp_model = main_models.GetSessionScanTaskResponseBodyScopePersonalFeedbackUsers()
                self.feedback_users.append(temp_model.from_map(k1))

        if m.get('initiators') is not None:
            self.initiators = m.get('initiators')

        return self

class GetSessionScanTaskResponseBodyScopePersonalFeedbackUsers(DaraModel):
    def __init__(
        self,
        channel: str = None,
        user_id: str = None,
    ):
        # The feedback channel. Valid values:
        # - PC: platform user
        # - DINGTALK: DingTalk user
        self.channel = channel
        # The identifier of the feedback user within the channel.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel is not None:
            result['channel'] = self.channel

        if self.user_id is not None:
            result['userId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('channel') is not None:
            self.channel = m.get('channel')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

class GetSessionScanTaskResponseBodyScopeGroup(DaraModel):
    def __init__(
        self,
        conversation_types: List[str] = None,
        enabled: bool = None,
        feedback_users: List[main_models.GetSessionScanTaskResponseBodyScopeGroupFeedbackUsers] = None,
        initiators: List[str] = None,
    ):
        # The conversation types. Valid values:
        # - CHAT: regular conversation
        # - SKILL: skill conversation
        # - AUTOMATION: automation conversation
        # If you leave this field empty, all conversation types are included.
        self.conversation_types = conversation_types
        # Specifies whether to enable the personal scope. Default value: false.
        self.enabled = enabled
        # The users who provide feedback for thumbs-up and thumbs-down analysis. You can specify up to 200 users. If you leave this field empty, all feedback users are included.
        self.feedback_users = feedback_users
        # The initiator identifiers. If you leave this field empty, all initiators are included. This field is disabled for thumbs-up and thumbs-down analysis.
        self.initiators = initiators

    def validate(self):
        if self.feedback_users:
            for v1 in self.feedback_users:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conversation_types is not None:
            result['conversationTypes'] = self.conversation_types

        if self.enabled is not None:
            result['enabled'] = self.enabled

        result['feedbackUsers'] = []
        if self.feedback_users is not None:
            for k1 in self.feedback_users:
                result['feedbackUsers'].append(k1.to_map() if k1 else None)

        if self.initiators is not None:
            result['initiators'] = self.initiators

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('conversationTypes') is not None:
            self.conversation_types = m.get('conversationTypes')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        self.feedback_users = []
        if m.get('feedbackUsers') is not None:
            for k1 in m.get('feedbackUsers'):
                temp_model = main_models.GetSessionScanTaskResponseBodyScopeGroupFeedbackUsers()
                self.feedback_users.append(temp_model.from_map(k1))

        if m.get('initiators') is not None:
            self.initiators = m.get('initiators')

        return self

class GetSessionScanTaskResponseBodyScopeGroupFeedbackUsers(DaraModel):
    def __init__(
        self,
        channel: str = None,
        user_id: str = None,
    ):
        # The feedback channel. Valid values:
        # - PC: platform user
        # - DINGTALK: DingTalk user
        self.channel = channel
        # The identifier of the feedback user within the channel.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel is not None:
            result['channel'] = self.channel

        if self.user_id is not None:
            result['userId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('channel') is not None:
            self.channel = m.get('channel')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

class GetSessionScanTaskResponseBodySchedule(DaraModel):
    def __init__(
        self,
        frequency: str = None,
        lookback_days: int = None,
        run_time: str = None,
        timezone: str = None,
        weekday: int = None,
    ):
        # The scheduling frequency. Valid values:
        # - DAILY: every day
        # - WEEKLY: every week
        self.frequency = frequency
        # The number of days to look back. Valid values: 1 to 30. The default value is 1 for daily plans and 7 for weekly plans.
        self.lookback_days = lookback_days
        # The runtime in UTC+8. The format is HH:mm.
        self.run_time = run_time
        # The scheduling time zone. The value is fixed to Asia/Shanghai.
        self.timezone = timezone
        # The day of the week. Valid values: 1 to 7, which represent Monday to Sunday. This field is required only for weekly plans.
        self.weekday = weekday

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.frequency is not None:
            result['frequency'] = self.frequency

        if self.lookback_days is not None:
            result['lookbackDays'] = self.lookback_days

        if self.run_time is not None:
            result['runTime'] = self.run_time

        if self.timezone is not None:
            result['timezone'] = self.timezone

        if self.weekday is not None:
            result['weekday'] = self.weekday

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('frequency') is not None:
            self.frequency = m.get('frequency')

        if m.get('lookbackDays') is not None:
            self.lookback_days = m.get('lookbackDays')

        if m.get('runTime') is not None:
            self.run_time = m.get('runTime')

        if m.get('timezone') is not None:
            self.timezone = m.get('timezone')

        if m.get('weekday') is not None:
            self.weekday = m.get('weekday')

        return self

class GetSessionScanTaskResponseBodyFixedWindow(DaraModel):
    def __init__(
        self,
        end: str = None,
        start: str = None,
    ):
        # The exclusive end time in ISO 8601 format with time zone.
        self.end = end
        # The inclusive start time in ISO 8601 format with time zone.
        self.start = start

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end is not None:
            result['end'] = self.end

        if self.start is not None:
            result['start'] = self.start

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('end') is not None:
            self.end = m.get('end')

        if m.get('start') is not None:
            self.start = m.get('start')

        return self

class GetSessionScanTaskResponseBodyAnalysis(DaraModel):
    def __init__(
        self,
        model_tier: str = None,
        prompt: str = None,
        reference_file_ids: List[str] = None,
        scenario: str = None,
        segments: List[main_models.GetSessionScanTaskResponseBodyAnalysisSegments] = None,
        skill_codes: List[str] = None,
        target_skill_code: str = None,
    ):
        # The model tier. Valid values:
        # - LIGHT: lightweight
        # - STANDARD: standard. This is the default value.
        # - FLAGSHIP: flagship
        self.model_tier = model_tier
        # The analysis prompt. This field cannot be empty and can contain up to 20,000 characters.
        self.prompt = prompt
        # The IDs of the accessible reference files. You can specify up to 20 IDs.
        self.reference_file_ids = reference_file_ids
        # The analysis scenario. Valid values:
        # - GENERAL: general analysis. This is the default value.
        # - FEEDBACK: thumbs-up and thumbs-down analysis
        # - CREDIT: actual deduction analysis
        self.scenario = scenario
        # The ordered text and skill reference segments. You can specify up to 100 segments.
        self.segments = segments
        # The codes of the referenced skills. You can specify up to 20 codes, which must be consistent with the ordered reference segments.
        self.skill_codes = skill_codes
        # The code of the skill to be analyzed. This field can be specified only for CREDIT analysis.
        self.target_skill_code = target_skill_code

    def validate(self):
        if self.segments:
            for v1 in self.segments:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.model_tier is not None:
            result['modelTier'] = self.model_tier

        if self.prompt is not None:
            result['prompt'] = self.prompt

        if self.reference_file_ids is not None:
            result['referenceFileIds'] = self.reference_file_ids

        if self.scenario is not None:
            result['scenario'] = self.scenario

        result['segments'] = []
        if self.segments is not None:
            for k1 in self.segments:
                result['segments'].append(k1.to_map() if k1 else None)

        if self.skill_codes is not None:
            result['skillCodes'] = self.skill_codes

        if self.target_skill_code is not None:
            result['targetSkillCode'] = self.target_skill_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('modelTier') is not None:
            self.model_tier = m.get('modelTier')

        if m.get('prompt') is not None:
            self.prompt = m.get('prompt')

        if m.get('referenceFileIds') is not None:
            self.reference_file_ids = m.get('referenceFileIds')

        if m.get('scenario') is not None:
            self.scenario = m.get('scenario')

        self.segments = []
        if m.get('segments') is not None:
            for k1 in m.get('segments'):
                temp_model = main_models.GetSessionScanTaskResponseBodyAnalysisSegments()
                self.segments.append(temp_model.from_map(k1))

        if m.get('skillCodes') is not None:
            self.skill_codes = m.get('skillCodes')

        if m.get('targetSkillCode') is not None:
            self.target_skill_code = m.get('targetSkillCode')

        return self

class GetSessionScanTaskResponseBodyAnalysisSegments(DaraModel):
    def __init__(
        self,
        content: str = None,
        name: str = None,
        skill_code: str = None,
        type: str = None,
    ):
        # The text content. This field cannot be empty and can contain up to 20,000 characters.
        self.content = content
        # The display name of the skill reference segment.
        self.name = name
        # The unique code of the skill.
        self.skill_code = skill_code
        # The type of the reference segment. Valid values:
        # - text: text
        # - skill: skill
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.name is not None:
            result['name'] = self.name

        if self.skill_code is not None:
            result['skillCode'] = self.skill_code

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('skillCode') is not None:
            self.skill_code = m.get('skillCode')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

