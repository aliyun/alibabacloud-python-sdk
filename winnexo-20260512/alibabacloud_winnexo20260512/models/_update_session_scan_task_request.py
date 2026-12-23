# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_winnexo20260512 import models as main_models
from darabonba.model import DaraModel

class UpdateSessionScanTaskRequest(DaraModel):
    def __init__(
        self,
        agents: List[str] = None,
        all_positions: bool = None,
        analysis: main_models.UpdateSessionScanTaskRequestAnalysis = None,
        analysis_type: str = None,
        app_token: str = None,
        confirm_scope_change: bool = None,
        definition_id: str = None,
        execution_mode: str = None,
        fixed_window: main_models.UpdateSessionScanTaskRequestFixedWindow = None,
        graph_name: str = None,
        include_collaboration: bool = None,
        max_retry_count: int = None,
        name: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        scope: main_models.UpdateSessionScanTaskRequestScope = None,
        tenant_id: str = None,
        version: int = None,
    ):
        # The technical names of the positions. If an empty array is passed, all positions are included by default.
        self.agents = agents
        # Specifies whether to select all positions. Default value: true when no positions are specified.
        self.all_positions = all_positions
        # The analysis configuration required for custom analysis. This parameter is disabled for semantic optimization.
        self.analysis = analysis
        # The analysis type. Valid values: SEMANTIC for semantic optimization and CUSTOM_ANALYSIS for custom analysis.
        # 
        # This parameter is required.
        self.analysis_type = analysis_type
        # The platform application token issued by the console. If specified, the task is executed as the user identified by opsUserId or opsUserCode.
        self.app_token = app_token
        # Specifies whether to confirm the upgrade of the data extraction criteria for historical scans. Default value: false. This feature is enabled only after confirmation.
        self.confirm_scope_change = confirm_scope_change
        # The ID of the task definition, which is returned by the create or list task operation. The value is a positive integer in text format.
        # 
        # This parameter is required.
        self.definition_id = definition_id
        # The execution mode. Only manual tasks can be updated. Set the value to MANUAL.
        # 
        # This parameter is required.
        self.execution_mode = execution_mode
        # The fixed time window required for manual tasks. The interval between the start time and end time must be greater than zero and no more than 30 days.
        # 
        # This parameter is required.
        self.fixed_window = fixed_window
        # The technical name of the graph associated with the analysis.
        self.graph_name = graph_name
        # Specifies whether to include collaboration groups. Default value: true when no positions are specified.
        self.include_collaboration = include_collaboration
        # The number of additional retries after an execution failure. Valid values: 1 to 5. Default value: 1.
        self.max_retry_count = max_retry_count
        # The name of the task. The name must be 1 to 30 characters in length after leading and trailing spaces are removed.
        # 
        # This parameter is required.
        self.name = name
        # The identifier value of the proxy user, which corresponds to the identifier configured in the application credentials, such as winnexo_uid, source_uid, or user attribute code. Specify either this parameter or opsUserId. If both are specified, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The identifier value of the proxy user, which corresponds to the identifier configured in the application credentials, such as winnexo_uid, source_uid, or user attribute code. Specify either this parameter or opsUserCode. If both are specified, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The session scope. The union of personal and workspace scopes. At least one scope must be enabled.
        # 
        # This parameter is required.
        self.scope = scope
        # The tenant ID. This is a common parameter. If not specified, the default tenant of the caller is used.
        self.tenant_id = tenant_id
        # The current version of the task. When updating, pass the version number returned by the most recent query.
        # 
        # This parameter is required.
        self.version = version

    def validate(self):
        if self.analysis:
            self.analysis.validate()
        if self.fixed_window:
            self.fixed_window.validate()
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

        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.confirm_scope_change is not None:
            result['confirmScopeChange'] = self.confirm_scope_change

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

        if self.name is not None:
            result['name'] = self.name

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.scope is not None:
            result['scope'] = self.scope.to_map()

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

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
            temp_model = main_models.UpdateSessionScanTaskRequestAnalysis()
            self.analysis = temp_model.from_map(m.get('analysis'))

        if m.get('analysisType') is not None:
            self.analysis_type = m.get('analysisType')

        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('confirmScopeChange') is not None:
            self.confirm_scope_change = m.get('confirmScopeChange')

        if m.get('definitionId') is not None:
            self.definition_id = m.get('definitionId')

        if m.get('executionMode') is not None:
            self.execution_mode = m.get('executionMode')

        if m.get('fixedWindow') is not None:
            temp_model = main_models.UpdateSessionScanTaskRequestFixedWindow()
            self.fixed_window = temp_model.from_map(m.get('fixedWindow'))

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        if m.get('includeCollaboration') is not None:
            self.include_collaboration = m.get('includeCollaboration')

        if m.get('maxRetryCount') is not None:
            self.max_retry_count = m.get('maxRetryCount')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('scope') is not None:
            temp_model = main_models.UpdateSessionScanTaskRequestScope()
            self.scope = temp_model.from_map(m.get('scope'))

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

class UpdateSessionScanTaskRequestScope(DaraModel):
    def __init__(
        self,
        group: main_models.UpdateSessionScanTaskRequestScopeGroup = None,
        personal: main_models.UpdateSessionScanTaskRequestScopePersonal = None,
    ):
        # The workspace session scope. If not specified, this scope is disabled.
        self.group = group
        # The personal session scope. If not specified, this scope is disabled.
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
            temp_model = main_models.UpdateSessionScanTaskRequestScopeGroup()
            self.group = temp_model.from_map(m.get('group'))

        if m.get('personal') is not None:
            temp_model = main_models.UpdateSessionScanTaskRequestScopePersonal()
            self.personal = temp_model.from_map(m.get('personal'))

        return self

class UpdateSessionScanTaskRequestScopePersonal(DaraModel):
    def __init__(
        self,
        conversation_types: List[str] = None,
        enabled: bool = None,
        feedback_users: List[main_models.UpdateSessionScanTaskRequestScopePersonalFeedbackUsers] = None,
        initiators: List[str] = None,
    ):
        # The conversation types. Valid values: CHAT for regular conversations, SKILL for skill conversations, and AUTOMATION for automation conversations. If left empty, all types are included.
        self.conversation_types = conversation_types
        # Specifies whether to enable this scope. Default value: false.
        self.enabled = enabled
        # The users who provide feedback for thumbs-up and thumbs-down analysis. A maximum of 200 users can be specified. If left empty, all users are included.
        self.feedback_users = feedback_users
        # The identifiers of the initiators. If left empty, all initiators are included. This parameter is disabled for thumbs-up and thumbs-down analysis.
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
                temp_model = main_models.UpdateSessionScanTaskRequestScopePersonalFeedbackUsers()
                self.feedback_users.append(temp_model.from_map(k1))

        if m.get('initiators') is not None:
            self.initiators = m.get('initiators')

        return self

class UpdateSessionScanTaskRequestScopePersonalFeedbackUsers(DaraModel):
    def __init__(
        self,
        channel: str = None,
        user_id: str = None,
    ):
        # The feedback channel. Valid values: PC for platform users and DINGTALK for DingTalk users.
        # 
        # This parameter is required.
        self.channel = channel
        # The identifier of the user who provides feedback within the channel.
        # 
        # This parameter is required.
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

class UpdateSessionScanTaskRequestScopeGroup(DaraModel):
    def __init__(
        self,
        conversation_types: List[str] = None,
        enabled: bool = None,
        feedback_users: List[main_models.UpdateSessionScanTaskRequestScopeGroupFeedbackUsers] = None,
        initiators: List[str] = None,
    ):
        # The conversation types. Valid values: CHAT for regular conversations, SKILL for skill conversations, and AUTOMATION for automation conversations. If left empty, all types are included.
        self.conversation_types = conversation_types
        # Specifies whether to enable this scope. Default value: false.
        self.enabled = enabled
        # The users who provide feedback for thumbs-up and thumbs-down analysis. A maximum of 200 users can be specified. If left empty, all users are included.
        self.feedback_users = feedback_users
        # The identifiers of the initiators. If left empty, all initiators are included. This parameter is disabled for thumbs-up and thumbs-down analysis.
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
                temp_model = main_models.UpdateSessionScanTaskRequestScopeGroupFeedbackUsers()
                self.feedback_users.append(temp_model.from_map(k1))

        if m.get('initiators') is not None:
            self.initiators = m.get('initiators')

        return self

class UpdateSessionScanTaskRequestScopeGroupFeedbackUsers(DaraModel):
    def __init__(
        self,
        channel: str = None,
        user_id: str = None,
    ):
        # The feedback channel. Valid values: PC for platform users and DINGTALK for DingTalk users.
        # 
        # This parameter is required.
        self.channel = channel
        # The identifier of the user who provides feedback within the channel.
        # 
        # This parameter is required.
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

class UpdateSessionScanTaskRequestFixedWindow(DaraModel):
    def __init__(
        self,
        end: str = None,
        start: str = None,
    ):
        # The exclusive end time in ISO 8601 format with time zone.
        # 
        # This parameter is required.
        self.end = end
        # The inclusive start time in ISO 8601 format with time zone.
        # 
        # This parameter is required.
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

class UpdateSessionScanTaskRequestAnalysis(DaraModel):
    def __init__(
        self,
        model_tier: str = None,
        prompt: str = None,
        reference_file_ids: List[str] = None,
        scenario: str = None,
        segments: List[main_models.UpdateSessionScanTaskRequestAnalysisSegments] = None,
        skill_codes: List[str] = None,
        target_skill_code: str = None,
    ):
        # The model tier. Valid values: LIGHT for lightweight, STANDARD for standard (default), and FLAGSHIP for flagship.
        self.model_tier = model_tier
        # The analysis prompt. This parameter cannot be empty and can contain up to 20,000 characters.
        # 
        # This parameter is required.
        self.prompt = prompt
        # The IDs of the accessible reference files. A maximum of 20 IDs can be specified.
        self.reference_file_ids = reference_file_ids
        # The analysis scenario. Valid values: GENERAL for general analysis (default), FEEDBACK for thumbs-up and thumbs-down analysis, and CREDIT for actual deduction analysis.
        self.scenario = scenario
        # The ordered text and skill reference segments. A maximum of 100 segments can be specified.
        self.segments = segments
        # The codes of the referenced skills. A maximum of 20 codes can be specified, which must be consistent with the ordered reference segments.
        self.skill_codes = skill_codes
        # The code of the skill to be analyzed. This parameter can be specified only for CREDIT analysis.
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
                temp_model = main_models.UpdateSessionScanTaskRequestAnalysisSegments()
                self.segments.append(temp_model.from_map(k1))

        if m.get('skillCodes') is not None:
            self.skill_codes = m.get('skillCodes')

        if m.get('targetSkillCode') is not None:
            self.target_skill_code = m.get('targetSkillCode')

        return self

class UpdateSessionScanTaskRequestAnalysisSegments(DaraModel):
    def __init__(
        self,
        content: str = None,
        name: str = None,
        skill_code: str = None,
        type: str = None,
    ):
        # The text content. This parameter cannot be empty and can contain up to 20,000 characters.
        self.content = content
        # The display name of the skill reference segment.
        self.name = name
        # The unique code of the skill.
        self.skill_code = skill_code
        # The type of the reference segment. Valid values: text for text and skill for skill.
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

