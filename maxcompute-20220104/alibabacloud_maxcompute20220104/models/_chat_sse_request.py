# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ChatSseRequest(DaraModel):
    def __init__(
        self,
        agent_type: str = None,
        analysis_mode: str = None,
        analysis_run_id: str = None,
        chat_id: str = None,
        command_id: str = None,
        dashboard_context: str = None,
        project_name: str = None,
        project_schema_model: str = None,
        prompt: str = None,
        report_on_completion: bool = None,
        schema_name: str = None,
        semantic_pack_id: str = None,
        source: str = None,
        workflow_request: str = None,
    ):
        # The type of the agent. Valid values: MaxAgent (default, MaxCompute intelligent assistant) and DataAgent (data analytics agent).
        self.agent_type = agent_type
        # The analysis mode of DataAgent. Valid values: standard (standard mode, where the agent directly reasons and calls tools to complete the analysis) and deep (deep analysis mode, which delegates execution to the deep analysis engine). If you leave this parameter empty, the default mode is used.
        self.analysis_mode = analysis_mode
        # The ID of an existing analysis run. The value is a 32-character lowercase hexadecimal string. This parameter is used only to re-initiate an interpretation for a completed analysis run. This parameter cannot be used together with prompt, commandId, reportOnCompletion, or the deep mode. Otherwise, a 400 error is returned.
        self.analysis_run_id = analysis_run_id
        # The unique identifier for a multi-turn conversation. Conversations with the same chatId share the same context. The value must start with a lowercase letter or a digit, and can contain lowercase letters, digits, underscores (_), and hyphens (-). The length is 1 to 64 characters.
        # 
        # This parameter is required.
        self.chat_id = chat_id
        # The ID of the preset command. This parameter is used to directly trigger a published command or Solutions workflow. You can call the GetAgentCommands operation to query active commands. When commandId is specified, the analysis pattern and node input are determined by the command definition.
        self.command_id = command_id
        # The JSON string passed when starting a new standard DataAgent conversation in a dashboard. The value can be up to 32,768 characters in length. It includes the dashboard ID `dashboardId`, current version `version`, operation intent `intent` (`read` for interpretation, `modify` for modification), and optional `clientFilters` (up to 40 items). You must also provide `prompt`, set `agentType` to `DataAgent`, and omit the command, run ID, and automatic report options.
        self.dashboard_context = dashboard_context
        # The name of the MaxCompute project. This parameter is used to specify the project context for the current conversation.
        self.project_name = project_name
        # The identifier of the project schema model. The server does not use this parameter in the current version. Specifying this parameter does not affect the call result.
        self.project_schema_model = project_schema_model
        # The user\"s question. This parameter can be left empty when used with commandId, as the task input is provided by the preset command.
        self.prompt = prompt
        # Specifies whether to automatically generate an interpretation report after the command execute is completed. If you set this parameter to true, commandId must point to a Solutions workflow. Otherwise, a 400 error is returned. Default value: false.
        self.report_on_completion = report_on_completion
        # The name of the MaxCompute schema. This parameter is used to specify the schema context for the current conversation in the three-level model (project.schema.table).
        self.schema_name = schema_name
        # The ID of the semantic pack. This parameter is used to specify the semantic pack context for DataAgent analysis. This parameter is optional. If you leave this parameter empty, no semantic pack is specified.
        self.semantic_pack_id = semantic_pack_id
        # The identifier of the call source. This parameter is passed to the agent context along with the request to mark the channel from which the current conversation is initiated.
        self.source = source
        # The workflow operation request. The value is a JSON string. This parameter is used to submit structured confirmation information for trial runs or full executions. The gateway verifies the confirmation ID, plan version, and source run record. This parameter is not required for regular conversations.
        self.workflow_request = workflow_request

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_type is not None:
            result['agentType'] = self.agent_type

        if self.analysis_mode is not None:
            result['analysisMode'] = self.analysis_mode

        if self.analysis_run_id is not None:
            result['analysisRunId'] = self.analysis_run_id

        if self.chat_id is not None:
            result['chatId'] = self.chat_id

        if self.command_id is not None:
            result['commandId'] = self.command_id

        if self.dashboard_context is not None:
            result['dashboardContext'] = self.dashboard_context

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.project_schema_model is not None:
            result['projectSchemaModel'] = self.project_schema_model

        if self.prompt is not None:
            result['prompt'] = self.prompt

        if self.report_on_completion is not None:
            result['reportOnCompletion'] = self.report_on_completion

        if self.schema_name is not None:
            result['schemaName'] = self.schema_name

        if self.semantic_pack_id is not None:
            result['semanticPackId'] = self.semantic_pack_id

        if self.source is not None:
            result['source'] = self.source

        if self.workflow_request is not None:
            result['workflowRequest'] = self.workflow_request

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentType') is not None:
            self.agent_type = m.get('agentType')

        if m.get('analysisMode') is not None:
            self.analysis_mode = m.get('analysisMode')

        if m.get('analysisRunId') is not None:
            self.analysis_run_id = m.get('analysisRunId')

        if m.get('chatId') is not None:
            self.chat_id = m.get('chatId')

        if m.get('commandId') is not None:
            self.command_id = m.get('commandId')

        if m.get('dashboardContext') is not None:
            self.dashboard_context = m.get('dashboardContext')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('projectSchemaModel') is not None:
            self.project_schema_model = m.get('projectSchemaModel')

        if m.get('prompt') is not None:
            self.prompt = m.get('prompt')

        if m.get('reportOnCompletion') is not None:
            self.report_on_completion = m.get('reportOnCompletion')

        if m.get('schemaName') is not None:
            self.schema_name = m.get('schemaName')

        if m.get('semanticPackId') is not None:
            self.semantic_pack_id = m.get('semanticPackId')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('workflowRequest') is not None:
            self.workflow_request = m.get('workflowRequest')

        return self

