# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms20250414 import models as main_models
from darabonba.model import DaraModel

class DescribeCustomAgentResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.DescribeCustomAgentResponseBodyData = None,
        error_code: str = None,
        error_message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The response struct.
        self.data = data
        # The error code.
        self.error_code = error_code
        # The error message returned when the call fails.
        self.error_message = error_message
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request is successful. Valid values:
        # 
        # - **true**: The request is successful.                                 
        # - **false**: The request fails.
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
            temp_model = main_models.DescribeCustomAgentResponseBodyData()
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

class DescribeCustomAgentResponseBodyData(DaraModel):
    def __init__(
        self,
        agent_type: str = None,
        aliyun_parent_uid: str = None,
        aliyun_uid: str = None,
        callback_config: main_models.DescribeCustomAgentResponseBodyDataCallbackConfig = None,
        creator_user_name: str = None,
        custom_agent_id: str = None,
        dmsunit: str = None,
        data_json: str = None,
        default_agent: int = None,
        description: str = None,
        dms_unit: str = None,
        execution_config: main_models.DescribeCustomAgentResponseBodyDataExecutionConfig = None,
        gmt_created: str = None,
        gmt_modified: str = None,
        instruction: str = None,
        is_schedule_task: bool = None,
        knowledge: str = None,
        knowledge_config_list: List[main_models.DescribeCustomAgentResponseBodyDataKnowledgeConfigList] = None,
        knowledge_semantic_config_list: List[main_models.DescribeCustomAgentResponseBodyDataKnowledgeSemanticConfigList] = None,
        modifier: str = None,
        modifier_user_name: str = None,
        name: str = None,
        next_runtime: int = None,
        offline_time: str = None,
        ontology_config_list: List[main_models.DescribeCustomAgentResponseBodyDataOntologyConfigList] = None,
        recommend_question_list: List[str] = None,
        region: str = None,
        related_session_id: str = None,
        release_time: str = None,
        schedule_task_config: main_models.DescribeCustomAgentResponseBodyDataScheduleTaskConfig = None,
        status: str = None,
        text_report_config: str = None,
        user_specified_skill_list: List[str] = None,
        web_report_config: str = None,
        web_report_theme: str = None,
        workspace_id: str = None,
    ):
        # The type of the custom agent. Valid values:
        # - Default: system-built-in custom agent
        # - Common: regular custom agent
        self.agent_type = agent_type
        # The ID of the primary Alibaba Cloud account.
        self.aliyun_parent_uid = aliyun_parent_uid
        # The Alibaba Cloud account ID.
        self.aliyun_uid = aliyun_uid
        # The callback feature configuration item.
        self.callback_config = callback_config
        # The name of the creator.
        self.creator_user_name = creator_user_name
        # The ID of the custom agent.
        self.custom_agent_id = custom_agent_id
        # The current DMS unit.
        self.dmsunit = dmsunit
        # The specified data scope in JSON string format.
        self.data_json = data_json
        # Specifies whether the agent is displayed by default.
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
        # Specifies whether a scheduled task is configured.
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
        # The list of recommended questions. You can configure up to 10 recommended questions.
        self.recommend_question_list = recommend_question_list
        # The region.
        self.region = region
        # The ID of the referenced historical session.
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
        # The web report theme. Valid values:
        # - default: default
        # - journal: journal
        # - legacy: classic
        # - neobrutalism: stylized
        # - infographic: infographic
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

        if self.aliyun_parent_uid is not None:
            result['AliyunParentUid'] = self.aliyun_parent_uid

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

        if m.get('AliyunParentUid') is not None:
            self.aliyun_parent_uid = m.get('AliyunParentUid')

        if m.get('AliyunUid') is not None:
            self.aliyun_uid = m.get('AliyunUid')

        if m.get('CallbackConfig') is not None:
            temp_model = main_models.DescribeCustomAgentResponseBodyDataCallbackConfig()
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
            temp_model = main_models.DescribeCustomAgentResponseBodyDataExecutionConfig()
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
                temp_model = main_models.DescribeCustomAgentResponseBodyDataKnowledgeConfigList()
                self.knowledge_config_list.append(temp_model.from_map(k1))

        self.knowledge_semantic_config_list = []
        if m.get('KnowledgeSemanticConfigList') is not None:
            for k1 in m.get('KnowledgeSemanticConfigList'):
                temp_model = main_models.DescribeCustomAgentResponseBodyDataKnowledgeSemanticConfigList()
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
                temp_model = main_models.DescribeCustomAgentResponseBodyDataOntologyConfigList()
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
            temp_model = main_models.DescribeCustomAgentResponseBodyDataScheduleTaskConfig()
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

class DescribeCustomAgentResponseBodyDataScheduleTaskConfig(DaraModel):
    def __init__(
        self,
        cron_expression: str = None,
        query: str = None,
        related_session_id: str = None,
    ):
        # The cron expression for time-based scheduling.
        self.cron_expression = cron_expression
        # The query for the scheduled task.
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

class DescribeCustomAgentResponseBodyDataOntologyConfigList(DaraModel):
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

class DescribeCustomAgentResponseBodyDataKnowledgeSemanticConfigList(DaraModel):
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
        # - sql_template: SQL template
        # - ossie_model: Ossie semantic view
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

class DescribeCustomAgentResponseBodyDataKnowledgeConfigList(DaraModel):
    def __init__(
        self,
        access_type: str = None,
        kb_uuid: str = None,
        mcp_server_id: str = None,
    ):
        # The access type. Valid values:
        # - mcp: accessed through MCP
        # - dms_kb: accessed through DMS knowledge base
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

class DescribeCustomAgentResponseBodyDataExecutionConfig(DaraModel):
    def __init__(
        self,
        clarification_tendency: float = None,
        forbidden_append_data_source: bool = None,
        skip_ask_human: bool = None,
        skip_plan: bool = None,
        skip_sql_confirm: bool = None,
        skip_web_report_confirm: bool = None,
    ):
        # The tendency of the agent to ask follow-up questions to clarify requirements. **This parameter takes effect only when SkipAskHuman is set to false and SkipPlan is set to false**. Valid values: [0, 1].
        # 
        # The following are descriptions of some tendency values:
        # - 0.0: No questions asked. The agent does not ask the user any questions, skips confirmation after generating the plan, and executes it directly.
        # - 0.1: Plan confirmation only. The agent confirms the generated plan only once and does not ask additional questions about requirements or details.
        # - 0.4: Questions asked when the task is blocked. The agent handles the task autonomously by default and asks questions only when the task cannot proceed or be completed.
        # - 0.7: Questions asked when key criteria are uncertain. The agent proactively asks questions when there are critical ambiguities in the goals, scope, business criteria, or acceptance criteria.
        # - 1.0: Full alignment throughout the process. The agent proactively clarifies requirements during planning and execution, and continuously confirms when encountering important ambiguities, assumptions, or solution branches.
        self.clarification_tendency = clarification_tendency
        # Specifies whether to prohibit appending data sources during the session.
        self.forbidden_append_data_source = forbidden_append_data_source
        # Specifies whether to disable user inquiries during the process.
        self.skip_ask_human = skip_ask_human
        # Specifies whether to skip the plan confirmation step.
        self.skip_plan = skip_plan
        # Specifies whether to skip all SQL confirmations.
        self.skip_sql_confirm = skip_sql_confirm
        # Specifies whether to skip the web report generation confirmation.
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

class DescribeCustomAgentResponseBodyDataCallbackConfig(DaraModel):
    def __init__(
        self,
        callback_args: str = None,
        callback_prompt: str = None,
        callback_time: int = None,
        tool_id: str = None,
        type: str = None,
    ):
        # The parameters to invoke the callback tool.
        self.callback_args = callback_args
        # The prompt for generating parameters to invoke the callback tool.
        self.callback_prompt = callback_prompt
        # The timing for callback tool calling.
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

