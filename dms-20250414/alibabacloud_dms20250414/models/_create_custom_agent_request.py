# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms20250414 import models as main_models
from darabonba.model import DaraModel

class CreateCustomAgentRequest(DaraModel):
    def __init__(
        self,
        agent_type: str = None,
        callback_config: main_models.CreateCustomAgentRequestCallbackConfig = None,
        create_from: str = None,
        dmsunit: str = None,
        data_json: str = None,
        description: str = None,
        execution_config: main_models.CreateCustomAgentRequestExecutionConfig = None,
        instruction: str = None,
        knowledge: str = None,
        knowledge_config_list: List[main_models.CreateCustomAgentRequestKnowledgeConfigList] = None,
        knowledge_semantic_config_list: List[main_models.CreateCustomAgentRequestKnowledgeSemanticConfigList] = None,
        name: str = None,
        ontology_config_list: List[main_models.CreateCustomAgentRequestOntologyConfigList] = None,
        recommend_question_list: List[str] = None,
        related_session_id: str = None,
        schedule_task_config: main_models.CreateCustomAgentRequestScheduleTaskConfig = None,
        text_report_config: str = None,
        user_specified_skill_list: List[str] = None,
        web_report_config: str = None,
        web_report_theme: str = None,
        workspace_id: str = None,
    ):
        # The type of the custom agent. Valid values:
        # - Default: The system-built-in custom agent. Each space can have at most one Default agent, which cannot be deleted.
        # - Common: A regular custom agent.
        self.agent_type = agent_type
        # The callback feature configuration items.
        self.callback_config = callback_config
        # The creation source. Valid values:
        # - Default: Created by using a form. This is the default value if the parameter is left empty.
        # - SmartNew: Created by using intelligent development.
        self.create_from = create_from
        # The current DMS unit.
        self.dmsunit = dmsunit
        # The specified data scope in **JSON character string format**.
        # - Common parameter descriptions:
        #   - tableFlag: true indicates that the data scope is specified.
        #   - scope: personal, which is a fixed value.
        #   - personal: The parameters passed for file and database types.
        # 
        # **File type**. Pass parameters in the following format:
        # - DataSourceType: remote_data_center, which is a fixed value.
        # - FileId: The file ID.
        # - Database: The database name returned by the ListDataCenterTable operation, which is usually the file name.
        # - Tables: The table names returned by the ListDataCenterTable operation.
        # - TableIds: The table IDs returned by the ListDataCenterTable operation.
        # - RegionId: The current region.
        # ```
        # {
        #   "tableFlag": true,
        #   "scope": "personal",
        #   "personal": {
        #     "DataSourceType": "remote_data_center",
        #     "FileId": "f-f0jksn001ibmkoo********6v2zn6",
        #     "Database": "diamonds.csv",
        #     "Tables": [
        #       "diamonds"
        #     ],
        #     "TableIds": [
        #       "35hfn94pxl********50pi"
        #     ],
        #     "RegionId": "cn-hangzhou"
        #   }
        # }
        # ```
        # 
        # **Database type**. Pass parameters in the following format:
        # - DataSourceType: database, which is a fixed value.
        # - DmsInstanceId: The DMS instance ID returned by the data center operation.
        # - DmsDatabaseId: The DMS database ID returned by the data center operation.
        # - FileId: The instance name. **[Deprecated]**
        # - DbName: The database name returned by the data center operation.
        # - Database: The database name returned by the data center operation.
        # - Tables: The table names returned by the data center operation.
        # - TableIds: The table IDs returned by the data center operation.
        # - Engine: The engine type, such as mysql or postgresql.
        # - RegionId: The current region.
        # ```
        # {
        #   "tableFlag": true,
        #   "scope": "personal",
        #   "personal": {
        #     "DataSourceType": "database",
        #     "DmsInstanceId": "284***8",
        #     "DmsDatabaseId": "769***45",
        #     "FileId": "pgm-bp15095e*******6t",
        #     "DbName": "pg_catalog",
        #     "Database": "pg_catalog",
        #     "Tables": [
        #       "pg_aggregate"
        #     ],
        #     "TableIds": [
        #       "5263****31"
        #     ],
        #     "Engine": "postgresql",
        #     "RegionId": "cn-hangzhou"
        #   }
        # }
        # ```
        self.data_json = data_json
        # The description of the custom agent.
        self.description = description
        # The execution configuration.
        self.execution_config = execution_config
        # The instructions.
        # - Input limit: A maximum of 10,000 characters.
        self.instruction = instruction
        # The knowledge.
        # - Input limit: A maximum of 10,000 characters.
        self.knowledge = knowledge
        # The external knowledge bases.
        self.knowledge_config_list = knowledge_config_list
        # The knowledge semantic configuration list.
        self.knowledge_semantic_config_list = knowledge_semantic_config_list
        # The name of the custom agent.
        self.name = name
        # The ontology configuration list.
        self.ontology_config_list = ontology_config_list
        # The list of recommended questions.
        # - You can configure a maximum of 10 recommended questions.
        self.recommend_question_list = recommend_question_list
        # The ID of the referenced historical session.
        self.related_session_id = related_session_id
        # The scheduled task configuration.
        self.schedule_task_config = schedule_task_config
        # The text report format.
        self.text_report_config = text_report_config
        # The list of user-specified skills.
        self.user_specified_skill_list = user_specified_skill_list
        # The web report format.
        self.web_report_config = web_report_config
        # The web report theme.
        self.web_report_theme = web_report_theme
        # The workspace ID.
        self.workspace_id = workspace_id

    def validate(self):
        if self.callback_config:
            self.callback_config.validate()
        if self.execution_config:
            self.execution_config.validate()
        if self.knowledge_config_list:
            for v1 in self.knowledge_config_list:
                 if v1:
                    v1.validate()
        if self.knowledge_semantic_config_list:
            for v1 in self.knowledge_semantic_config_list:
                 if v1:
                    v1.validate()
        if self.ontology_config_list:
            for v1 in self.ontology_config_list:
                 if v1:
                    v1.validate()
        if self.schedule_task_config:
            self.schedule_task_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_type is not None:
            result['AgentType'] = self.agent_type

        if self.callback_config is not None:
            result['CallbackConfig'] = self.callback_config.to_map()

        if self.create_from is not None:
            result['CreateFrom'] = self.create_from

        if self.dmsunit is not None:
            result['DMSUnit'] = self.dmsunit

        if self.data_json is not None:
            result['DataJson'] = self.data_json

        if self.description is not None:
            result['Description'] = self.description

        if self.execution_config is not None:
            result['ExecutionConfig'] = self.execution_config.to_map()

        if self.instruction is not None:
            result['Instruction'] = self.instruction

        if self.knowledge is not None:
            result['Knowledge'] = self.knowledge

        result['KnowledgeConfigList'] = []
        if self.knowledge_config_list is not None:
            for k1 in self.knowledge_config_list:
                result['KnowledgeConfigList'].append(k1.to_map() if k1 else None)

        result['KnowledgeSemanticConfigList'] = []
        if self.knowledge_semantic_config_list is not None:
            for k1 in self.knowledge_semantic_config_list:
                result['KnowledgeSemanticConfigList'].append(k1.to_map() if k1 else None)

        if self.name is not None:
            result['Name'] = self.name

        result['OntologyConfigList'] = []
        if self.ontology_config_list is not None:
            for k1 in self.ontology_config_list:
                result['OntologyConfigList'].append(k1.to_map() if k1 else None)

        if self.recommend_question_list is not None:
            result['RecommendQuestionList'] = self.recommend_question_list

        if self.related_session_id is not None:
            result['RelatedSessionId'] = self.related_session_id

        if self.schedule_task_config is not None:
            result['ScheduleTaskConfig'] = self.schedule_task_config.to_map()

        if self.text_report_config is not None:
            result['TextReportConfig'] = self.text_report_config

        if self.user_specified_skill_list is not None:
            result['UserSpecifiedSkillList'] = self.user_specified_skill_list

        if self.web_report_config is not None:
            result['WebReportConfig'] = self.web_report_config

        if self.web_report_theme is not None:
            result['WebReportTheme'] = self.web_report_theme

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentType') is not None:
            self.agent_type = m.get('AgentType')

        if m.get('CallbackConfig') is not None:
            temp_model = main_models.CreateCustomAgentRequestCallbackConfig()
            self.callback_config = temp_model.from_map(m.get('CallbackConfig'))

        if m.get('CreateFrom') is not None:
            self.create_from = m.get('CreateFrom')

        if m.get('DMSUnit') is not None:
            self.dmsunit = m.get('DMSUnit')

        if m.get('DataJson') is not None:
            self.data_json = m.get('DataJson')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ExecutionConfig') is not None:
            temp_model = main_models.CreateCustomAgentRequestExecutionConfig()
            self.execution_config = temp_model.from_map(m.get('ExecutionConfig'))

        if m.get('Instruction') is not None:
            self.instruction = m.get('Instruction')

        if m.get('Knowledge') is not None:
            self.knowledge = m.get('Knowledge')

        self.knowledge_config_list = []
        if m.get('KnowledgeConfigList') is not None:
            for k1 in m.get('KnowledgeConfigList'):
                temp_model = main_models.CreateCustomAgentRequestKnowledgeConfigList()
                self.knowledge_config_list.append(temp_model.from_map(k1))

        self.knowledge_semantic_config_list = []
        if m.get('KnowledgeSemanticConfigList') is not None:
            for k1 in m.get('KnowledgeSemanticConfigList'):
                temp_model = main_models.CreateCustomAgentRequestKnowledgeSemanticConfigList()
                self.knowledge_semantic_config_list.append(temp_model.from_map(k1))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        self.ontology_config_list = []
        if m.get('OntologyConfigList') is not None:
            for k1 in m.get('OntologyConfigList'):
                temp_model = main_models.CreateCustomAgentRequestOntologyConfigList()
                self.ontology_config_list.append(temp_model.from_map(k1))

        if m.get('RecommendQuestionList') is not None:
            self.recommend_question_list = m.get('RecommendQuestionList')

        if m.get('RelatedSessionId') is not None:
            self.related_session_id = m.get('RelatedSessionId')

        if m.get('ScheduleTaskConfig') is not None:
            temp_model = main_models.CreateCustomAgentRequestScheduleTaskConfig()
            self.schedule_task_config = temp_model.from_map(m.get('ScheduleTaskConfig'))

        if m.get('TextReportConfig') is not None:
            self.text_report_config = m.get('TextReportConfig')

        if m.get('UserSpecifiedSkillList') is not None:
            self.user_specified_skill_list = m.get('UserSpecifiedSkillList')

        if m.get('WebReportConfig') is not None:
            self.web_report_config = m.get('WebReportConfig')

        if m.get('WebReportTheme') is not None:
            self.web_report_theme = m.get('WebReportTheme')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class CreateCustomAgentRequestScheduleTaskConfig(DaraModel):
    def __init__(
        self,
        cron_expression: str = None,
        query: str = None,
        related_session_id: str = None,
    ):
        # The cron expression for time-based scheduling.
        self.cron_expression = cron_expression
        # The question for the scheduled task.
        self.query = query
        # The ID of the referenced historical session.
        self.related_session_id = related_session_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cron_expression is not None:
            result['CronExpression'] = self.cron_expression

        if self.query is not None:
            result['Query'] = self.query

        if self.related_session_id is not None:
            result['RelatedSessionId'] = self.related_session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CronExpression') is not None:
            self.cron_expression = m.get('CronExpression')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        if m.get('RelatedSessionId') is not None:
            self.related_session_id = m.get('RelatedSessionId')

        return self

class CreateCustomAgentRequestOntologyConfigList(DaraModel):
    def __init__(
        self,
        business_space_id: str = None,
        instance_uuid: str = None,
        knowledge_space_id: str = None,
    ):
        # The ontology business space ID.
        self.business_space_id = business_space_id
        # The ontology instance ID.
        self.instance_uuid = instance_uuid
        # The ontology knowledge space ID.
        self.knowledge_space_id = knowledge_space_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_space_id is not None:
            result['BusinessSpaceId'] = self.business_space_id

        if self.instance_uuid is not None:
            result['InstanceUuid'] = self.instance_uuid

        if self.knowledge_space_id is not None:
            result['KnowledgeSpaceId'] = self.knowledge_space_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessSpaceId') is not None:
            self.business_space_id = m.get('BusinessSpaceId')

        if m.get('InstanceUuid') is not None:
            self.instance_uuid = m.get('InstanceUuid')

        if m.get('KnowledgeSpaceId') is not None:
            self.knowledge_space_id = m.get('KnowledgeSpaceId')

        return self

class CreateCustomAgentRequestKnowledgeSemanticConfigList(DaraModel):
    def __init__(
        self,
        db_id: str = None,
        instance_id: str = None,
        knowledge_uuid: str = None,
        type: str = None,
    ):
        # The DMS database ID.
        self.db_id = db_id
        # The DMS instance ID.
        self.instance_id = instance_id
        # The knowledge UUID.
        self.knowledge_uuid = knowledge_uuid
        # The knowledge semantic type. Valid values:
        # - sql_template: SQL template.
        # - ossie_model: Ossie semantic view.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.db_id is not None:
            result['DbId'] = self.db_id

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.knowledge_uuid is not None:
            result['KnowledgeUuid'] = self.knowledge_uuid

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DbId') is not None:
            self.db_id = m.get('DbId')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('KnowledgeUuid') is not None:
            self.knowledge_uuid = m.get('KnowledgeUuid')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class CreateCustomAgentRequestKnowledgeConfigList(DaraModel):
    def __init__(
        self,
        access_type: str = None,
        kb_uuid: str = None,
        mcp_server_id: str = None,
    ):
        # The access type. If this parameter is not specified, the default value is mcp. Valid values:
        # - mcp: Access by using MCP. The McpServerId parameter must be passed.
        # - dms_kb: Access by using a DMS knowledge base. The KbUuid parameter must be passed.
        self.access_type = access_type
        # The knowledge base ID.
        self.kb_uuid = kb_uuid
        # The ID of the MCP server.
        self.mcp_server_id = mcp_server_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_type is not None:
            result['AccessType'] = self.access_type

        if self.kb_uuid is not None:
            result['KbUuid'] = self.kb_uuid

        if self.mcp_server_id is not None:
            result['McpServerId'] = self.mcp_server_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessType') is not None:
            self.access_type = m.get('AccessType')

        if m.get('KbUuid') is not None:
            self.kb_uuid = m.get('KbUuid')

        if m.get('McpServerId') is not None:
            self.mcp_server_id = m.get('McpServerId')

        return self

class CreateCustomAgentRequestExecutionConfig(DaraModel):
    def __init__(
        self,
        clarification_tendency: float = None,
        forbidden_append_data_source: bool = None,
        skip_ask_human: bool = None,
        skip_plan: bool = None,
        skip_sql_confirm: bool = None,
        skip_web_report_confirm: bool = None,
    ):
        # The tendency of the agent to ask follow-up questions to clarify requirements. **This parameter takes effect only when SkipAskHuman is set to false and SkipPlan is set to false.** Valid values: [0, 1].
        # 
        # The following are descriptions of some tendency values:
        # - 0.0: Do not ask questions at all. The agent does not ask the user any questions, skips confirmation after generating the plan, and executes it directly.
        # - 0.1: Confirm the plan only. The agent confirms the generated plan only once and does not ask additional questions about requirements or details.
        # - 0.4: Ask questions when the task is blocked. The agent handles the task autonomously by default and asks questions only when the task cannot proceed or be completed.
        # - 0.7: Ask questions when key criteria are uncertain. The agent proactively asks questions when there are critical ambiguities in the objectives, scope, business criteria, or acceptance criteria.
        # - 1.0: Fully align throughout the process. The agent proactively clarifies requirements during planning and execution, and continuously confirms when encountering important ambiguities, assumptions, or solution branches.
        self.clarification_tendency = clarification_tendency
        # Specifies whether to prohibit appending data sources in the session.
        self.forbidden_append_data_source = forbidden_append_data_source
        # Specifies whether to prohibit user inquiries during the process.
        self.skip_ask_human = skip_ask_human
        # Specifies whether to skip the plan confirmation step.
        self.skip_plan = skip_plan
        # Specifies whether to skip all SQL confirmations.
        self.skip_sql_confirm = skip_sql_confirm
        # Specifies whether to skip the web report drawing confirmation.
        self.skip_web_report_confirm = skip_web_report_confirm

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.clarification_tendency is not None:
            result['ClarificationTendency'] = self.clarification_tendency

        if self.forbidden_append_data_source is not None:
            result['ForbiddenAppendDataSource'] = self.forbidden_append_data_source

        if self.skip_ask_human is not None:
            result['SkipAskHuman'] = self.skip_ask_human

        if self.skip_plan is not None:
            result['SkipPlan'] = self.skip_plan

        if self.skip_sql_confirm is not None:
            result['SkipSqlConfirm'] = self.skip_sql_confirm

        if self.skip_web_report_confirm is not None:
            result['SkipWebReportConfirm'] = self.skip_web_report_confirm

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClarificationTendency') is not None:
            self.clarification_tendency = m.get('ClarificationTendency')

        if m.get('ForbiddenAppendDataSource') is not None:
            self.forbidden_append_data_source = m.get('ForbiddenAppendDataSource')

        if m.get('SkipAskHuman') is not None:
            self.skip_ask_human = m.get('SkipAskHuman')

        if m.get('SkipPlan') is not None:
            self.skip_plan = m.get('SkipPlan')

        if m.get('SkipSqlConfirm') is not None:
            self.skip_sql_confirm = m.get('SkipSqlConfirm')

        if m.get('SkipWebReportConfirm') is not None:
            self.skip_web_report_confirm = m.get('SkipWebReportConfirm')

        return self

class CreateCustomAgentRequestCallbackConfig(DaraModel):
    def __init__(
        self,
        callback_args: str = None,
        callback_prompt: str = None,
        callback_time: int = None,
        tool_id: str = None,
        type: str = None,
    ):
        # The callback tool invocation parameters.
        self.callback_args = callback_args
        # The prompt for generating callback tool invocation parameters.
        self.callback_prompt = callback_prompt
        # The invocation timing for the callback tool.
        self.callback_time = callback_time
        # The callback tool identifier.
        self.tool_id = tool_id
        # The callback tool type.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.callback_args is not None:
            result['CallbackArgs'] = self.callback_args

        if self.callback_prompt is not None:
            result['CallbackPrompt'] = self.callback_prompt

        if self.callback_time is not None:
            result['CallbackTime'] = self.callback_time

        if self.tool_id is not None:
            result['ToolId'] = self.tool_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallbackArgs') is not None:
            self.callback_args = m.get('CallbackArgs')

        if m.get('CallbackPrompt') is not None:
            self.callback_prompt = m.get('CallbackPrompt')

        if m.get('CallbackTime') is not None:
            self.callback_time = m.get('CallbackTime')

        if m.get('ToolId') is not None:
            self.tool_id = m.get('ToolId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

