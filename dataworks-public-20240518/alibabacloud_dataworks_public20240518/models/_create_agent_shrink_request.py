# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAgentShrinkRequest(DaraModel):
    def __init__(
        self,
        callable_agents_shrink: str = None,
        description: str = None,
        display_name: str = None,
        env_vars_shrink: str = None,
        expert_suites_shrink: str = None,
        initial_config_options_shrink: str = None,
        metadata_shrink: str = None,
        model_shrink: str = None,
        name: str = None,
        publish_immediately: bool = None,
        skills_shrink: str = None,
        system_prompt: str = None,
        tools_shrink: str = None,
        visibility: str = None,
        visibility_scope_shrink: str = None,
    ):
        # The list of child agents that can be called by this agent.
        self.callable_agents_shrink = callable_agents_shrink
        # The description of the agent.
        self.description = description
        # The display name of the agent.
        self.display_name = display_name
        # The optional workspace environment variables. They take effect on newly created managed sessions after being published. Both keys and values are strings. Variables are stored in plaintext. Do not store secrets or other sensitive information.
        self.env_vars_shrink = env_vars_shrink
        # The list of expert suite references.
        self.expert_suites_shrink = expert_suites_shrink
        # Saves the default model, execution mode, and reasoning effort for the agent. Each field is independently optional. When passed together with the legacy Model, the fields filled in this object override the corresponding legacy values.
        self.initial_config_options_shrink = initial_config_options_shrink
        # The extended metadata in key-value pairs.
        self.metadata_shrink = metadata_shrink
        # The model configuration.
        self.model_shrink = model_shrink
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
        self.skills_shrink = skills_shrink
        # The system prompt.
        self.system_prompt = system_prompt
        # The list of tool references. Uses the same tool type configuration as UpdateAgent. Each item must specify Kind and the corresponding configuration, and cannot only specify Name. The MCP service and tool names in the examples should be replaced with real values available to the current identity.
        self.tools_shrink = tools_shrink
        # The visibility level.<br>
        # `TENANT`: Visible within the account.<br>
        # `PROJECT`: Visible to specified projects.<br>
        # `USER`: Visible to specified users.
        self.visibility = visibility
        # The visibility scope. The corresponding fields are used based on Visibility.
        self.visibility_scope_shrink = visibility_scope_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.callable_agents_shrink is not None:
            result['CallableAgents'] = self.callable_agents_shrink

        if self.description is not None:
            result['Description'] = self.description

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.env_vars_shrink is not None:
            result['EnvVars'] = self.env_vars_shrink

        if self.expert_suites_shrink is not None:
            result['ExpertSuites'] = self.expert_suites_shrink

        if self.initial_config_options_shrink is not None:
            result['InitialConfigOptions'] = self.initial_config_options_shrink

        if self.metadata_shrink is not None:
            result['Metadata'] = self.metadata_shrink

        if self.model_shrink is not None:
            result['Model'] = self.model_shrink

        if self.name is not None:
            result['Name'] = self.name

        if self.publish_immediately is not None:
            result['PublishImmediately'] = self.publish_immediately

        if self.skills_shrink is not None:
            result['Skills'] = self.skills_shrink

        if self.system_prompt is not None:
            result['SystemPrompt'] = self.system_prompt

        if self.tools_shrink is not None:
            result['Tools'] = self.tools_shrink

        if self.visibility is not None:
            result['Visibility'] = self.visibility

        if self.visibility_scope_shrink is not None:
            result['VisibilityScope'] = self.visibility_scope_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallableAgents') is not None:
            self.callable_agents_shrink = m.get('CallableAgents')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('EnvVars') is not None:
            self.env_vars_shrink = m.get('EnvVars')

        if m.get('ExpertSuites') is not None:
            self.expert_suites_shrink = m.get('ExpertSuites')

        if m.get('InitialConfigOptions') is not None:
            self.initial_config_options_shrink = m.get('InitialConfigOptions')

        if m.get('Metadata') is not None:
            self.metadata_shrink = m.get('Metadata')

        if m.get('Model') is not None:
            self.model_shrink = m.get('Model')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PublishImmediately') is not None:
            self.publish_immediately = m.get('PublishImmediately')

        if m.get('Skills') is not None:
            self.skills_shrink = m.get('Skills')

        if m.get('SystemPrompt') is not None:
            self.system_prompt = m.get('SystemPrompt')

        if m.get('Tools') is not None:
            self.tools_shrink = m.get('Tools')

        if m.get('Visibility') is not None:
            self.visibility = m.get('Visibility')

        if m.get('VisibilityScope') is not None:
            self.visibility_scope_shrink = m.get('VisibilityScope')

        return self

