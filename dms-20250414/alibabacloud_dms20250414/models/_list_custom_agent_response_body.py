# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms20250414 import models as main_models
from darabonba.model import DaraModel

class ListCustomAgentResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListCustomAgentResponseBodyData = None,
        error_code: str = None,
        error_message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The returned data.
        self.data = data
        # The error code.
        self.error_code = error_code
        # The error message returned when the call fails.
        self.error_message = error_message
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request was successful. Valid values:
        # 
        # - **true**: The request was successful.
        # - **false**: The request failed.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.ListCustomAgentResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListCustomAgentResponseBodyData(DaraModel):
    def __init__(
        self,
        content: List[main_models.ListCustomAgentResponseBodyDataContent] = None,
        page_number: int = None,
        page_size: int = None,
        total_elements: int = None,
        total_pages: int = None,
    ):
        # The list of data content.
        self.content = content
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The total number of records.
        self.total_elements = total_elements
        # The total number of pages.
        self.total_pages = total_pages

    def validate(self):
        if self.content:
            for v1 in self.content:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Content'] = []
        if self.content is not None:
            for k1 in self.content:
                result['Content'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_elements is not None:
            result['TotalElements'] = self.total_elements

        if self.total_pages is not None:
            result['TotalPages'] = self.total_pages

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.content = []
        if m.get('Content') is not None:
            for k1 in m.get('Content'):
                temp_model = main_models.ListCustomAgentResponseBodyDataContent()
                self.content.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalElements') is not None:
            self.total_elements = m.get('TotalElements')

        if m.get('TotalPages') is not None:
            self.total_pages = m.get('TotalPages')

        return self

class ListCustomAgentResponseBodyDataContent(DaraModel):
    def __init__(
        self,
        agent_type: str = None,
        aliyun_parent_id: str = None,
        aliyun_uid: str = None,
        callback_config: main_models.ListCustomAgentResponseBodyDataContentCallbackConfig = None,
        creator_user_name: str = None,
        custom_agent_id: str = None,
        dmsunit: str = None,
        data_json: str = None,
        default_agent: int = None,
        description: str = None,
        dms_unit: str = None,
        execution_config: main_models.ListCustomAgentResponseBodyDataContentExecutionConfig = None,
        gmt_created: str = None,
        gmt_modified: str = None,
        instruction: str = None,
        is_schedule_task: bool = None,
        knowledge: str = None,
        knowledge_config_list: List[main_models.ListCustomAgentResponseBodyDataContentKnowledgeConfigList] = None,
        knowledge_semantic_config_list: List[main_models.ListCustomAgentResponseBodyDataContentKnowledgeSemanticConfigList] = None,
        modifier: str = None,
        modifier_user_name: str = None,
        name: str = None,
        next_runtime: int = None,
        offline_time: str = None,
        ontology_config_list: List[main_models.ListCustomAgentResponseBodyDataContentOntologyConfigList] = None,
        recommend_question_list: List[str] = None,
        region: str = None,
        related_session_id: str = None,
        release_time: str = None,
        schedule_task_config: main_models.ListCustomAgentResponseBodyDataContentScheduleTaskConfig = None,
        status: str = None,
        text_report_config: str = None,
        user_specified_skill_list: List[str] = None,
        web_report_config: str = None,
        web_report_theme: str = None,
        workspace_id: str = None,
    ):
        # The custom agent type.
        # - Default: System built-in custom agent.
        # - Common: Regular custom agent.
        self.agent_type = agent_type
        # The Alibaba Cloud primary account ID.
        self.aliyun_parent_id = aliyun_parent_id
        # The Alibaba Cloud account ID.
        self.aliyun_uid = aliyun_uid
        # The callback configuration.
        self.callback_config = callback_config
        # The name of the creator.
        self.creator_user_name = creator_user_name
        # The ID of the custom agent.
        self.custom_agent_id = custom_agent_id
        # The current DMS unit.
        self.dmsunit = dmsunit
        # The specified data scope in JSON string format.
        self.data_json = data_json
        # Indicates whether this is the default agent to display.
        self.default_agent = default_agent
        # The description of the custom agent.
        self.description = description
        # The current DMS unit.
        self.dms_unit = dms_unit
        # The execution configuration.
        self.execution_config = execution_config
        # The creation time.
        self.gmt_created = gmt_created
        # The modification time.
        self.gmt_modified = gmt_modified
        # The instruction.
        self.instruction = instruction
        # Indicates whether a scheduled task is configured.
        self.is_schedule_task = is_schedule_task
        # The knowledge.
        self.knowledge = knowledge
        # The external knowledge bases.
        self.knowledge_config_list = knowledge_config_list
        # The knowledge semantic configuration list.
        self.knowledge_semantic_config_list = knowledge_semantic_config_list
        # The modifier.
        self.modifier = modifier
        # The name of the modifier.
        self.modifier_user_name = modifier_user_name
        # The name of the custom agent.
        self.name = name
        # The next run time of the scheduled task.
        self.next_runtime = next_runtime
        # The offline time.
        self.offline_time = offline_time
        # The ontology configuration list.
        self.ontology_config_list = ontology_config_list
        # The list of recommended questions.
        # - Up to 10 recommended questions can be configured.
        self.recommend_question_list = recommend_question_list
        # The region.
        self.region = region
        # The referenced historical session ID.
        self.related_session_id = related_session_id
        # The release time.
        self.release_time = release_time
        # The scheduled task configuration.
        self.schedule_task_config = schedule_task_config
        # The status of the custom agent.
        self.status = status
        # The text report format.
        self.text_report_config = text_report_config
        # The list of user-specified skills.
        self.user_specified_skill_list = user_specified_skill_list
        # The web report format.
        self.web_report_config = web_report_config
        # The web report theme.
        # - default: Default.
        # - journal: Journal.
        # - legacy: Legacy.
        # - neobrutalism: Neobrutalism.
        # - infographic: Infographic.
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

        if self.aliyun_parent_id is not None:
            result['AliyunParentId'] = self.aliyun_parent_id

        if self.aliyun_uid is not None:
            result['AliyunUid'] = self.aliyun_uid

        if self.callback_config is not None:
            result['CallbackConfig'] = self.callback_config.to_map()

        if self.creator_user_name is not None:
            result['CreatorUserName'] = self.creator_user_name

        if self.custom_agent_id is not None:
            result['CustomAgentId'] = self.custom_agent_id

        if self.dmsunit is not None:
            result['DMSUnit'] = self.dmsunit

        if self.data_json is not None:
            result['DataJson'] = self.data_json

        if self.default_agent is not None:
            result['DefaultAgent'] = self.default_agent

        if self.description is not None:
            result['Description'] = self.description

        if self.dms_unit is not None:
            result['DmsUnit'] = self.dms_unit

        if self.execution_config is not None:
            result['ExecutionConfig'] = self.execution_config.to_map()

        if self.gmt_created is not None:
            result['GmtCreated'] = self.gmt_created

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.instruction is not None:
            result['Instruction'] = self.instruction

        if self.is_schedule_task is not None:
            result['IsScheduleTask'] = self.is_schedule_task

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

        if self.modifier is not None:
            result['Modifier'] = self.modifier

        if self.modifier_user_name is not None:
            result['ModifierUserName'] = self.modifier_user_name

        if self.name is not None:
            result['Name'] = self.name

        if self.next_runtime is not None:
            result['NextRuntime'] = self.next_runtime

        if self.offline_time is not None:
            result['OfflineTime'] = self.offline_time

        result['OntologyConfigList'] = []
        if self.ontology_config_list is not None:
            for k1 in self.ontology_config_list:
                result['OntologyConfigList'].append(k1.to_map() if k1 else None)

        if self.recommend_question_list is not None:
            result['RecommendQuestionList'] = self.recommend_question_list

        if self.region is not None:
            result['Region'] = self.region

        if self.related_session_id is not None:
            result['RelatedSessionId'] = self.related_session_id

        if self.release_time is not None:
            result['ReleaseTime'] = self.release_time

        if self.schedule_task_config is not None:
            result['ScheduleTaskConfig'] = self.schedule_task_config.to_map()

        if self.status is not None:
            result['Status'] = self.status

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

        if m.get('AliyunParentId') is not None:
            self.aliyun_parent_id = m.get('AliyunParentId')

        if m.get('AliyunUid') is not None:
            self.aliyun_uid = m.get('AliyunUid')

        if m.get('CallbackConfig') is not None:
            temp_model = main_models.ListCustomAgentResponseBodyDataContentCallbackConfig()
            self.callback_config = temp_model.from_map(m.get('CallbackConfig'))

        if m.get('CreatorUserName') is not None:
            self.creator_user_name = m.get('CreatorUserName')

        if m.get('CustomAgentId') is not None:
            self.custom_agent_id = m.get('CustomAgentId')

        if m.get('DMSUnit') is not None:
            self.dmsunit = m.get('DMSUnit')

        if m.get('DataJson') is not None:
            self.data_json = m.get('DataJson')

        if m.get('DefaultAgent') is not None:
            self.default_agent = m.get('DefaultAgent')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DmsUnit') is not None:
            self.dms_unit = m.get('DmsUnit')

        if m.get('ExecutionConfig') is not None:
            temp_model = main_models.ListCustomAgentResponseBodyDataContentExecutionConfig()
            self.execution_config = temp_model.from_map(m.get('ExecutionConfig'))

        if m.get('GmtCreated') is not None:
            self.gmt_created = m.get('GmtCreated')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('Instruction') is not None:
            self.instruction = m.get('Instruction')

        if m.get('IsScheduleTask') is not None:
            self.is_schedule_task = m.get('IsScheduleTask')

        if m.get('Knowledge') is not None:
            self.knowledge = m.get('Knowledge')

        self.knowledge_config_list = []
        if m.get('KnowledgeConfigList') is not None:
            for k1 in m.get('KnowledgeConfigList'):
                temp_model = main_models.ListCustomAgentResponseBodyDataContentKnowledgeConfigList()
                self.knowledge_config_list.append(temp_model.from_map(k1))

        self.knowledge_semantic_config_list = []
        if m.get('KnowledgeSemanticConfigList') is not None:
            for k1 in m.get('KnowledgeSemanticConfigList'):
                temp_model = main_models.ListCustomAgentResponseBodyDataContentKnowledgeSemanticConfigList()
                self.knowledge_semantic_config_list.append(temp_model.from_map(k1))

        if m.get('Modifier') is not None:
            self.modifier = m.get('Modifier')

        if m.get('ModifierUserName') is not None:
            self.modifier_user_name = m.get('ModifierUserName')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NextRuntime') is not None:
            self.next_runtime = m.get('NextRuntime')

        if m.get('OfflineTime') is not None:
            self.offline_time = m.get('OfflineTime')

        self.ontology_config_list = []
        if m.get('OntologyConfigList') is not None:
            for k1 in m.get('OntologyConfigList'):
                temp_model = main_models.ListCustomAgentResponseBodyDataContentOntologyConfigList()
                self.ontology_config_list.append(temp_model.from_map(k1))

        if m.get('RecommendQuestionList') is not None:
            self.recommend_question_list = m.get('RecommendQuestionList')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('RelatedSessionId') is not None:
            self.related_session_id = m.get('RelatedSessionId')

        if m.get('ReleaseTime') is not None:
            self.release_time = m.get('ReleaseTime')

        if m.get('ScheduleTaskConfig') is not None:
            temp_model = main_models.ListCustomAgentResponseBodyDataContentScheduleTaskConfig()
            self.schedule_task_config = temp_model.from_map(m.get('ScheduleTaskConfig'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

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

class ListCustomAgentResponseBodyDataContentScheduleTaskConfig(DaraModel):
    def __init__(
        self,
        cron_expression: str = None,
        query: str = None,
        related_session_id: str = None,
    ):
        # The cron expression for scheduled execution.
        self.cron_expression = cron_expression
        # The query for the scheduled task.
        self.query = query
        # The referenced historical session ID.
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

class ListCustomAgentResponseBodyDataContentOntologyConfigList(DaraModel):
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

class ListCustomAgentResponseBodyDataContentKnowledgeSemanticConfigList(DaraModel):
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
        # The knowledge semantic type.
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

class ListCustomAgentResponseBodyDataContentKnowledgeConfigList(DaraModel):
    def __init__(
        self,
        access_type: str = None,
        kb_uuid: str = None,
        mcp_server_id: str = None,
    ):
        # The access type.
        # - mcp: Access via MCP.
        # - dms_kb: Access via DMS knowledge base.
        self.access_type = access_type
        # The knowledge base ID.
        self.kb_uuid = kb_uuid
        # The MCP server ID.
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

class ListCustomAgentResponseBodyDataContentExecutionConfig(DaraModel):
    def __init__(
        self,
        clarification_tendency: float = None,
        forbidden_append_data_source: bool = None,
        skip_ask_human: bool = None,
        skip_plan: bool = None,
        skip_sql_confirm: bool = None,
        skip_web_report_confirm: bool = None,
    ):
        # The tendency of the agent to ask clarifying questions. This parameter takes effect only when **SkipAskHuman=false** and **SkipPlan=false**. Valid values: [0, 1].
        # The following are some typical values:
        # - 0.0: Do not ask questions at all. The agent does not ask the user any questions and executes directly after generating the plan without confirmation.
        # - 0.1: Confirm plan only. The agent only asks for confirmation of the generated plan without additional questions about requirements or details.
        # - 0.4: Ask questions when the task is blocked. The agent handles tasks autonomously by default and only asks questions when the task cannot proceed or be completed.
        # - 0.7: Ask questions when key definitions are ambiguous. The agent proactively asks questions when there is critical ambiguity in the goals, scope, business definitions, or acceptance criteria.
        # - 1.0: Full-process alignment. The agent proactively clarifies requirements during planning and execution, and continuously confirms when encountering important ambiguities, assumptions, or alternative approaches.
        self.clarification_tendency = clarification_tendency
        # Specifies whether to prohibit appending data sources during the session.
        self.forbidden_append_data_source = forbidden_append_data_source
        # Specifies whether to prohibit user inquiries during the process.
        self.skip_ask_human = skip_ask_human
        # Specifies whether to skip the plan confirmation step.
        self.skip_plan = skip_plan
        # Specifies whether to skip all SQL confirmations.
        self.skip_sql_confirm = skip_sql_confirm
        # Specifies whether to skip the web report confirmation.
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

class ListCustomAgentResponseBodyDataContentCallbackConfig(DaraModel):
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
        # The callback tool invocation timing.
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

