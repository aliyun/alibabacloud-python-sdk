# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetConversationMessagesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetConversationMessagesResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The conversation message history and pagination information.
        self.data = data
        # The error code. This field is not returned if the call is successful. If the call fails, a specific error code is returned to help identify the cause of the error.
        self.error_code = error_code
        # The error message. This field is not returned if the call is successful. If the call fails, a human-readable error description is returned.
        self.error_msg = error_msg
        # The business status code. This field is not returned if the call is successful. If the call fails, the corresponding HTTP error code is returned, such as 400, 403, 404, or 500.
        self.http_code = http_code
        # The request ID, which uniquely identifies the request and can be used for troubleshooting and log correlation.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetConversationMessagesResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetConversationMessagesResponseBodyData(DaraModel):
    def __init__(
        self,
        execution_error: main_models.GetConversationMessagesResponseBodyDataExecutionError = None,
        max_results: int = None,
        messages: List[main_models.GetConversationMessagesResponseBodyDataMessages] = None,
        next_token: str = None,
        run_refresh: main_models.GetConversationMessagesResponseBodyDataRunRefresh = None,
        status: str = None,
    ):
        # The public failure information of the execution when reading a shared system scheduled task conversation.
        self.execution_error = execution_error
        # The maximum number of entries to return for this request.
        self.max_results = max_results
        # The list of messages, sorted by creation time.
        self.messages = messages
        # The pagination token for the next page. An empty string indicates that no more data is available.
        self.next_token = next_token
        # The refresh results of the analysis runs for this read operation. This field is returned only when the refreshRuns request parameter is set to true. It indicates the freshness of the refresh for this read operation and does not represent the execution results of the analysis jobs themselves.
        self.run_refresh = run_refresh
        # The current status of the conversation. Valid values:
        # - idle: Idle.
        # - running: Running.
        # - waiting_approval: Waiting for confirmation.
        # - completed: Completed.
        # - failed: Failed.
        # - cancelled: Cancelled.
        self.status = status

    def validate(self):
        if self.execution_error:
            self.execution_error.validate()
        if self.messages:
            for v1 in self.messages:
                 if v1:
                    v1.validate()
        if self.run_refresh:
            self.run_refresh.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.execution_error is not None:
            result['executionError'] = self.execution_error.to_map()

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        result['messages'] = []
        if self.messages is not None:
            for k1 in self.messages:
                result['messages'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.run_refresh is not None:
            result['runRefresh'] = self.run_refresh.to_map()

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('executionError') is not None:
            temp_model = main_models.GetConversationMessagesResponseBodyDataExecutionError()
            self.execution_error = temp_model.from_map(m.get('executionError'))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        self.messages = []
        if m.get('messages') is not None:
            for k1 in m.get('messages'):
                temp_model = main_models.GetConversationMessagesResponseBodyDataMessages()
                self.messages.append(temp_model.from_map(k1))

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('runRefresh') is not None:
            temp_model = main_models.GetConversationMessagesResponseBodyDataRunRefresh()
            self.run_refresh = temp_model.from_map(m.get('runRefresh'))

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

class GetConversationMessagesResponseBodyDataRunRefresh(DaraModel):
    def __init__(
        self,
        refreshed_run_ids: List[str] = None,
        status: str = None,
        unconfirmed_run_ids: List[str] = None,
    ):
        # The list of IDs of the runs that were successfully refreshed. A maximum of five IDs are returned.
        self.refreshed_run_ids = refreshed_run_ids
        # The refresh status. Valid values:
        # - refreshed: Refreshed.
        # - partial: Partially refreshed.
        # - unconfirmed: Unconfirmed.
        # - not_needed: No refresh needed.
        self.status = status
        # The list of IDs of the runs whose latest status could not be confirmed. A maximum of five IDs are returned.
        self.unconfirmed_run_ids = unconfirmed_run_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.refreshed_run_ids is not None:
            result['refreshedRunIds'] = self.refreshed_run_ids

        if self.status is not None:
            result['status'] = self.status

        if self.unconfirmed_run_ids is not None:
            result['unconfirmedRunIds'] = self.unconfirmed_run_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('refreshedRunIds') is not None:
            self.refreshed_run_ids = m.get('refreshedRunIds')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('unconfirmedRunIds') is not None:
            self.unconfirmed_run_ids = m.get('unconfirmedRunIds')

        return self

class GetConversationMessagesResponseBodyDataMessages(DaraModel):
    def __init__(
        self,
        answer_presentation: Dict[str, Any] = None,
        blocks: List[main_models.GetConversationMessagesResponseBodyDataMessagesBlocks] = None,
        command_selection: main_models.GetConversationMessagesResponseBodyDataMessagesCommandSelection = None,
        content: str = None,
        created_at: str = None,
        id: str = None,
        project_name: str = None,
        role: str = None,
        status: str = None,
        timeline: List[Dict[str, Any]] = None,
        turn_id: str = None,
        workflow_result: Dict[str, Any] = None,
        workflow_result_version: int = None,
    ):
        # The presentation snapshot of the final reply, which includes segmented content and reference information used to render the final answer.
        self.answer_presentation = answer_presentation
        # The list of structured content blocks of the message, which carry the reasoning process, execution progress, pending confirmation operations, and analysis artifacts.
        self.blocks = blocks
        # The task command and display status selected by the server for this turn, which is used to restore the task entry point during history playback.
        self.command_selection = command_selection
        # The text content of the message.
        self.content = content
        # The time when the message was created. The time is displayed in UTC and follows the RFC 3339 format, such as 2026-08-27T08:53:38.000Z.
        self.created_at = created_at
        # The message ID.
        self.id = id
        # The name of the MaxCompute project associated with the message. This field is an empty string if no project is associated.
        self.project_name = project_name
        # The role of the message. Valid values:
        # - user: User message.
        # - assistant: Agent reply.
        self.role = role
        # The status of the message. Valid values:
        # - running: Generating.
        # - completed: Completed.
        # - failed: Failed.
        # - cancelled: Cancelled.
        # - partial: Partially completed.
        self.status = status
        # The list of message timeline entries, which record text snippets and content block references in chronological order to restore the complete display of the message.
        self.timeline = timeline
        # The ID of the turn to which the message belongs. Messages generated by the same request share the same turn.
        self.turn_id = turn_id
        # The workflow stage results associated with the current message. The workflowId field identifies the workflow, and the stage field identifies the stage. The remaining fields are determined by the workflow and stage. For example, text deduplication returns the collected configurations and the parameters that still need to be supplemented during the planning stage.
        self.workflow_result = workflow_result
        # The data format version of the workflow results, which is used to parse workflowResult. The current version is 1.
        self.workflow_result_version = workflow_result_version

    def validate(self):
        if self.blocks:
            for v1 in self.blocks:
                 if v1:
                    v1.validate()
        if self.command_selection:
            self.command_selection.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.answer_presentation is not None:
            result['answerPresentation'] = self.answer_presentation

        result['blocks'] = []
        if self.blocks is not None:
            for k1 in self.blocks:
                result['blocks'].append(k1.to_map() if k1 else None)

        if self.command_selection is not None:
            result['commandSelection'] = self.command_selection.to_map()

        if self.content is not None:
            result['content'] = self.content

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.id is not None:
            result['id'] = self.id

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.role is not None:
            result['role'] = self.role

        if self.status is not None:
            result['status'] = self.status

        if self.timeline is not None:
            result['timeline'] = self.timeline

        if self.turn_id is not None:
            result['turnId'] = self.turn_id

        if self.workflow_result is not None:
            result['workflowResult'] = self.workflow_result

        if self.workflow_result_version is not None:
            result['workflowResultVersion'] = self.workflow_result_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('answerPresentation') is not None:
            self.answer_presentation = m.get('answerPresentation')

        self.blocks = []
        if m.get('blocks') is not None:
            for k1 in m.get('blocks'):
                temp_model = main_models.GetConversationMessagesResponseBodyDataMessagesBlocks()
                self.blocks.append(temp_model.from_map(k1))

        if m.get('commandSelection') is not None:
            temp_model = main_models.GetConversationMessagesResponseBodyDataMessagesCommandSelection()
            self.command_selection = temp_model.from_map(m.get('commandSelection'))

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('role') is not None:
            self.role = m.get('role')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('timeline') is not None:
            self.timeline = m.get('timeline')

        if m.get('turnId') is not None:
            self.turn_id = m.get('turnId')

        if m.get('workflowResult') is not None:
            self.workflow_result = m.get('workflowResult')

        if m.get('workflowResultVersion') is not None:
            self.workflow_result_version = m.get('workflowResultVersion')

        return self

class GetConversationMessagesResponseBodyDataMessagesCommandSelection(DaraModel):
    def __init__(
        self,
        analysis_mode: str = None,
        command_id: str = None,
        domain_id: str = None,
        skill_name: str = None,
        status: str = None,
        turn_id: str = None,
        workflow_draft: Dict[str, Any] = None,
        workflow_execution: Dict[str, Any] = None,
        workflow_id: str = None,
    ):
        # The analysis mode for this turn. Valid values:
        # - standard: Standard mode.
        # - deep: Deep analysis mode.
        self.analysis_mode = analysis_mode
        # The ID of the selected preset command. This field is not returned if no command is selected.
        self.command_id = command_id
        # The ID of the business domain associated with the command.
        self.domain_id = domain_id
        # The name of the skill associated with the command.
        self.skill_name = skill_name
        # The command selection status. Valid values:
        # - accepted: Accepted.
        # - activated: Activated.
        # - rejected: Rejected.
        self.status = status
        # The ID of the turn to which the command selection belongs.
        self.turn_id = turn_id
        # The workflow plan draft saved for the current conversation turn. The plan field contains the collected configurations, the missing field lists the parameters that still need to be supplemented, and the planVersion field identifies the saved plan version.
        self.workflow_draft = workflow_draft
        # The workflow execution information for the current conversation turn. The executionId field identifies this execution, the planVersion field associates the plan used, the action field indicates the executed operation, and the status field indicates whether the execution is accepted, started, or succeeded.
        self.workflow_execution = workflow_execution
        # The ID of the Solutions workflow associated with the command.
        self.workflow_id = workflow_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analysis_mode is not None:
            result['analysisMode'] = self.analysis_mode

        if self.command_id is not None:
            result['commandId'] = self.command_id

        if self.domain_id is not None:
            result['domainId'] = self.domain_id

        if self.skill_name is not None:
            result['skillName'] = self.skill_name

        if self.status is not None:
            result['status'] = self.status

        if self.turn_id is not None:
            result['turnId'] = self.turn_id

        if self.workflow_draft is not None:
            result['workflowDraft'] = self.workflow_draft

        if self.workflow_execution is not None:
            result['workflowExecution'] = self.workflow_execution

        if self.workflow_id is not None:
            result['workflowId'] = self.workflow_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('analysisMode') is not None:
            self.analysis_mode = m.get('analysisMode')

        if m.get('commandId') is not None:
            self.command_id = m.get('commandId')

        if m.get('domainId') is not None:
            self.domain_id = m.get('domainId')

        if m.get('skillName') is not None:
            self.skill_name = m.get('skillName')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('turnId') is not None:
            self.turn_id = m.get('turnId')

        if m.get('workflowDraft') is not None:
            self.workflow_draft = m.get('workflowDraft')

        if m.get('workflowExecution') is not None:
            self.workflow_execution = m.get('workflowExecution')

        if m.get('workflowId') is not None:
            self.workflow_id = m.get('workflowId')

        return self

class GetConversationMessagesResponseBodyDataMessagesBlocks(DaraModel):
    def __init__(
        self,
        content: str = None,
        data: Dict[str, Any] = None,
        id: str = None,
        role: str = None,
        source: Dict[str, Any] = None,
        status: str = None,
        title: str = None,
        type: str = None,
    ):
        # The text content of the content block.
        self.content = content
        # The structured data of the content block, which varies depending on the type. For example, a progress block contains tool references, inputs and outputs, and execution duration, while an action block contains the details of the pending confirmation operation.
        self.data = data
        # The content block ID.
        self.id = id
        # The role of the message to which the content block belongs, such as assistant.
        self.role = role
        # The source information of the content block, which may include the SQL statement used to generate the block, associated tables, and project name.
        self.source = source
        # The status of the content block. Valid values:
        # - ready: Ready.
        # - running: Running.
        # - completed: Completed.
        # - error: Error.
        # - cancelled: Cancelled.
        # - required: Pending confirmation.
        # - resolved: Resolved.
        # - rejected: Rejected.
        # - expired: Expired.
        # - partial: Partially completed.
        self.status = status
        # The title of the content block.
        self.title = title
        # The type of the content block. Valid values:
        # - table: Table.
        # - progress: Execution progress.
        # - reasoning: Reasoning process.
        # - action: Pending confirmation operation.
        # - agent_handoff: Agent handoff.
        # - chart: Chart.
        # - dashboard: Dashboard.
        # - report: Report.
        # - dataset: Dataset.
        # - sql: SQL.
        # - python: Python.
        # - maxframe: MaxFrame.
        # - udf: UDF.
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

        if self.data is not None:
            result['data'] = self.data

        if self.id is not None:
            result['id'] = self.id

        if self.role is not None:
            result['role'] = self.role

        if self.source is not None:
            result['source'] = self.source

        if self.status is not None:
            result['status'] = self.status

        if self.title is not None:
            result['title'] = self.title

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('data') is not None:
            self.data = m.get('data')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('role') is not None:
            self.role = m.get('role')

        if m.get('source') is not None:
            self.source = m.get('source')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('title') is not None:
            self.title = m.get('title')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

class GetConversationMessagesResponseBodyDataExecutionError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        retryable: bool = None,
    ):
        # The public error code of the system task execution, which can be used to distinguish timeouts from other execution failures.
        self.code = code
        # The cause of the failure that can be displayed to the user.
        self.message = message
        # The original request ID of the system task execution, which can be used to locate the failure.
        self.request_id = request_id
        # Specifies whether the failed system task can be retried.
        self.retryable = retryable

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.retryable is not None:
            result['retryable'] = self.retryable

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('retryable') is not None:
            self.retryable = m.get('retryable')

        return self

