# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class CreateAgentRequest(DaraModel):
    def __init__(
        self,
        callable_agents: List[main_models.CreateAgentRequestCallableAgents] = None,
        description: str = None,
        display_name: str = None,
        env_vars: Dict[str, str] = None,
        expert_suites: List[main_models.CreateAgentRequestExpertSuites] = None,
        initial_config_options: main_models.CreateAgentRequestInitialConfigOptions = None,
        metadata: Dict[str, Any] = None,
        model: Dict[str, Any] = None,
        name: str = None,
        publish_immediately: bool = None,
        skills: List[main_models.CreateAgentRequestSkills] = None,
        system_prompt: str = None,
        tools: List[main_models.CreateAgentRequestTools] = None,
        visibility: str = None,
        visibility_scope: main_models.CreateAgentRequestVisibilityScope = None,
    ):
        # The list of child agents that can be called by this agent.
        self.callable_agents = callable_agents
        # The description of the agent.
        self.description = description
        # The display name of the agent.
        self.display_name = display_name
        # The optional workspace environment variables. They take effect for new managed sessions after the agent is published. Both keys and values are strings. Variables are stored in plaintext. Do not store secrets or other sensitive information.
        self.env_vars = env_vars
        # The list of expert suite references.
        self.expert_suites = expert_suites
        # Saves the default model, execution mode, and reasoning effort for the agent. Each field is independently optional. When passed together with the legacy Model, the fields filled in this object override the corresponding legacy values.
        self.initial_config_options = initial_config_options
        # The extended metadata in key-value pairs.
        self.metadata = metadata
        # The model configuration.
        self.model = model
        # The name of the agent. The name must be unique within the current account.
        # 
        # This parameter is required.
        self.name = name
        # Specifies whether to publish immediately after creation. Valid values:
        # - true: Saves the draft and then requests publication.
        # - false or omitted: Only saves the draft.
        # Saving and publishing are not atomic operations. If publishing fails, the draft may already exist. Call GetAgent to read it back before retrying.
        self.publish_immediately = publish_immediately
        # The list of skill references. Official references only include Source=OFFICIAL and SkillId. Custom references use Name, and can explicitly specify an existing integer Version. Official references do not carry version selection fields.
        self.skills = skills
        # The system prompt.
        self.system_prompt = system_prompt
        # The list of tool references. Uses the same tool type configuration as UpdateAgent. Each item must specify Kind and the corresponding configuration, and cannot only specify Name. The MCP service and tool names in the examples should be replaced with real values available to the current identity.
        self.tools = tools
        # The visibility level.<br>
        # `TENANT`: Visible within the account.<br>
        # `PROJECT`: Visible to specified projects.<br>
        # `USER`: Visible to specified users.
        self.visibility = visibility
        # The visibility scope. The corresponding fields are used based on Visibility.
        self.visibility_scope = visibility_scope

    def validate(self):
        if self.callable_agents:
            for v1 in self.callable_agents:
                 if v1:
                    v1.validate()
        if self.expert_suites:
            for v1 in self.expert_suites:
                 if v1:
                    v1.validate()
        if self.initial_config_options:
            self.initial_config_options.validate()
        if self.skills:
            for v1 in self.skills:
                 if v1:
                    v1.validate()
        if self.tools:
            for v1 in self.tools:
                 if v1:
                    v1.validate()
        if self.visibility_scope:
            self.visibility_scope.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CallableAgents'] = []
        if self.callable_agents is not None:
            for k1 in self.callable_agents:
                result['CallableAgents'].append(k1.to_map() if k1 else None)

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.env_vars is not None:
            result['EnvVars'] = self.env_vars

        result['ExpertSuites'] = []
        if self.expert_suites is not None:
            for k1 in self.expert_suites:
                result['ExpertSuites'].append(k1.to_map() if k1 else None)

        if self.initial_config_options is not None:
            result['InitialConfigOptions'] = self.initial_config_options.to_map()

        if self.metadata is not None:
            result['Metadata'] = self.metadata

        if self.model is not None:
            result['Model'] = self.model

        if self.name is not None:
            result['Name'] = self.name

        if self.publish_immediately is not None:
            result['PublishImmediately'] = self.publish_immediately

        result['Skills'] = []
        if self.skills is not None:
            for k1 in self.skills:
                result['Skills'].append(k1.to_map() if k1 else None)

        if self.system_prompt is not None:
            result['SystemPrompt'] = self.system_prompt

        result['Tools'] = []
        if self.tools is not None:
            for k1 in self.tools:
                result['Tools'].append(k1.to_map() if k1 else None)

        if self.visibility is not None:
            result['Visibility'] = self.visibility

        if self.visibility_scope is not None:
            result['VisibilityScope'] = self.visibility_scope.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.callable_agents = []
        if m.get('CallableAgents') is not None:
            for k1 in m.get('CallableAgents'):
                temp_model = main_models.CreateAgentRequestCallableAgents()
                self.callable_agents.append(temp_model.from_map(k1))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('EnvVars') is not None:
            self.env_vars = m.get('EnvVars')

        self.expert_suites = []
        if m.get('ExpertSuites') is not None:
            for k1 in m.get('ExpertSuites'):
                temp_model = main_models.CreateAgentRequestExpertSuites()
                self.expert_suites.append(temp_model.from_map(k1))

        if m.get('InitialConfigOptions') is not None:
            temp_model = main_models.CreateAgentRequestInitialConfigOptions()
            self.initial_config_options = temp_model.from_map(m.get('InitialConfigOptions'))

        if m.get('Metadata') is not None:
            self.metadata = m.get('Metadata')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PublishImmediately') is not None:
            self.publish_immediately = m.get('PublishImmediately')

        self.skills = []
        if m.get('Skills') is not None:
            for k1 in m.get('Skills'):
                temp_model = main_models.CreateAgentRequestSkills()
                self.skills.append(temp_model.from_map(k1))

        if m.get('SystemPrompt') is not None:
            self.system_prompt = m.get('SystemPrompt')

        self.tools = []
        if m.get('Tools') is not None:
            for k1 in m.get('Tools'):
                temp_model = main_models.CreateAgentRequestTools()
                self.tools.append(temp_model.from_map(k1))

        if m.get('Visibility') is not None:
            self.visibility = m.get('Visibility')

        if m.get('VisibilityScope') is not None:
            temp_model = main_models.CreateAgentRequestVisibilityScope()
            self.visibility_scope = temp_model.from_map(m.get('VisibilityScope'))

        return self

class CreateAgentRequestVisibilityScope(DaraModel):
    def __init__(
        self,
        project_ids: List[str] = None,
        user_ids: List[str] = None,
    ):
        # The list of IDs of projects to which the agent is visible. This parameter takes effect when Visibility is `PROJECT`.
        self.project_ids = project_ids
        # The list of IDs of users to whom the agent is visible. This parameter takes effect when Visibility is `USER`.
        self.user_ids = user_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.project_ids is not None:
            result['ProjectIds'] = self.project_ids

        if self.user_ids is not None:
            result['UserIds'] = self.user_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ProjectIds') is not None:
            self.project_ids = m.get('ProjectIds')

        if m.get('UserIds') is not None:
            self.user_ids = m.get('UserIds')

        return self

class CreateAgentRequestTools(DaraModel):
    def __init__(
        self,
        builtin_name: str = None,
        kind: str = None,
        mcp_items: List[str] = None,
        mcp_server_name: str = None,
        name: str = None,
    ):
        # The name of the built-in toolset. Required when Kind is BUILTIN_TOOLSET. Use a name supported by the target server. Omit when Kind is MCP_TOOLSET.
        self.builtin_name = builtin_name
        # The tool type. A valid tool reference must specify BUILTIN_TOOLSET or MCP_TOOLSET. For the former, BuiltinName must also be specified. For the latter, McpServerName must also be specified. The target server validates the reference based on the tool type.
        self.kind = kind
        # The list of selected MCP tool names. If this parameter is omitted or an empty array is passed, no filtering by tool name is performed. Each item must be the name of a tool that actually exists in the target service.
        self.mcp_items = mcp_items
        # The MCP service name. This parameter is required when Kind is MCP_TOOLSET. The service must be one that the current caller has permission to reference and that has an available published version.
        self.mcp_server_name = mcp_server_name
        # A reserved field for the legacy model. Specifying Name alone does not constitute a valid tool configuration and cannot replace Kind, BuiltinName, or McpServerName.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.builtin_name is not None:
            result['BuiltinName'] = self.builtin_name

        if self.kind is not None:
            result['Kind'] = self.kind

        if self.mcp_items is not None:
            result['McpItems'] = self.mcp_items

        if self.mcp_server_name is not None:
            result['McpServerName'] = self.mcp_server_name

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BuiltinName') is not None:
            self.builtin_name = m.get('BuiltinName')

        if m.get('Kind') is not None:
            self.kind = m.get('Kind')

        if m.get('McpItems') is not None:
            self.mcp_items = m.get('McpItems')

        if m.get('McpServerName') is not None:
            self.mcp_server_name = m.get('McpServerName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class CreateAgentRequestSkills(DaraModel):
    def __init__(
        self,
        name: str = None,
        skill_id: str = None,
        source: str = None,
        version: int = None,
        version_selector: str = None,
    ):
        # The name of the skill.
        self.name = name
        # The ID of the official skill.
        self.skill_id = skill_id
        # The source of the skill.
        self.source = source
        # The published version number of the custom skill.
        self.version = version
        # The version selection expression.
        self.version_selector = version_selector

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.skill_id is not None:
            result['SkillId'] = self.skill_id

        if self.source is not None:
            result['Source'] = self.source

        if self.version is not None:
            result['Version'] = self.version

        if self.version_selector is not None:
            result['VersionSelector'] = self.version_selector

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SkillId') is not None:
            self.skill_id = m.get('SkillId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        if m.get('VersionSelector') is not None:
            self.version_selector = m.get('VersionSelector')

        return self

class CreateAgentRequestInitialConfigOptions(DaraModel):
    def __init__(
        self,
        mode: str = None,
        model: str = None,
        reasoning_effort: str = None,
    ):
        # The default execution mode. Valid values: plan, default, auto-edit, auto, and yolo.
        self.mode = mode
        # The identifier of the model used by default by the agent. The actual model selection is based on the available models in the catalog at execution time.
        self.model = model
        # The default reasoning effort. Valid values: none, default, low, medium, high, xhigh, and max.
        self.reasoning_effort = reasoning_effort

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode is not None:
            result['Mode'] = self.mode

        if self.model is not None:
            result['Model'] = self.model

        if self.reasoning_effort is not None:
            result['ReasoningEffort'] = self.reasoning_effort

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('ReasoningEffort') is not None:
            self.reasoning_effort = m.get('ReasoningEffort')

        return self

class CreateAgentRequestExpertSuites(DaraModel):
    def __init__(
        self,
        source: str = None,
        suite_id: str = None,
        version: int = None,
        version_selector: str = None,
    ):
        # The source of the expert suite.
        self.source = source
        # The ID of the expert suite.
        self.suite_id = suite_id
        # The published version number of the custom expert suite.
        self.version = version
        # The version selection expression.
        self.version_selector = version_selector

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.source is not None:
            result['Source'] = self.source

        if self.suite_id is not None:
            result['SuiteId'] = self.suite_id

        if self.version is not None:
            result['Version'] = self.version

        if self.version_selector is not None:
            result['VersionSelector'] = self.version_selector

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('SuiteId') is not None:
            self.suite_id = m.get('SuiteId')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        if m.get('VersionSelector') is not None:
            self.version_selector = m.get('VersionSelector')

        return self

class CreateAgentRequestCallableAgents(DaraModel):
    def __init__(
        self,
        name: str = None,
    ):
        # The name of the agent.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

