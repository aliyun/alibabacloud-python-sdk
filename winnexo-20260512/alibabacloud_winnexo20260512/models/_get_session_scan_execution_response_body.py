# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSessionScanExecutionResponseBody(DaraModel):
    def __init__(
        self,
        analysis_type: str = None,
        blocked_reason: str = None,
        can_continue: bool = None,
        code: str = None,
        count_unit: str = None,
        created_at: str = None,
        definition_id: str = None,
        definition_version: int = None,
        dispatch_status: str = None,
        ended_at: str = None,
        execution_mode: str = None,
        failure_reason: str = None,
        message: str = None,
        name: str = None,
        progress_phase: str = None,
        request_id: str = None,
        result_type: str = None,
        scan_notice: str = None,
        scanned_count: int = None,
        scenario: str = None,
        started_at: str = None,
        status: str = None,
        task_key: str = None,
        total_count: int = None,
        trigger_type: str = None,
        window_end: str = None,
        window_start: str = None,
    ):
        # The analysis type. Valid values: SEMANTIC (semantic optimization) and CUSTOM_ANALYSIS (custom analysis).
        self.analysis_type = analysis_type
        # The identifier of the reason why the operation cannot be executed. This parameter is empty if the operation can be executed.
        self.blocked_reason = blocked_reason
        # Specifies whether the current execution allows a new round of follow-up questions. This value is always false for semantic optimization.
        self.can_continue = can_continue
        # The business status code. A value of 200 indicates success. A backend error code such as ERR.* or InvalidParameter.* indicates failure.
        self.code = code
        # The count unit. Valid values: TURN (Q&A turn) and CONVERSATION (conversation).
        self.count_unit = count_unit
        # The time when the record was created. The time is displayed in UTC.
        self.created_at = created_at
        # The task definition ID, which is returned by the create operation or the task list. The value is a positive integer in text format.
        self.definition_id = definition_id
        # The task definition version used for the current execution.
        self.definition_version = definition_version
        # The scheduling and delivery status. The status changes asynchronously after the request is accepted.
        self.dispatch_status = dispatch_status
        # The execution end time. The time is displayed in UTC. This parameter is empty if the execution has not ended.
        self.ended_at = ended_at
        # The execution mode. Valid values: MANUAL (manual) and SCHEDULED (scheduled).
        self.execution_mode = execution_mode
        # The public failure reason. This parameter is empty if the execution is successful.
        self.failure_reason = failure_reason
        # The error description. This parameter is empty if the request is successful.
        self.message = message
        # The task name. The name must be 1 to 30 characters in length after leading and trailing spaces are removed.
        self.name = name
        # The current processing phase of the scan.
        self.progress_phase = progress_phase
        # The request tracking ID.
        self.request_id = request_id
        # The artifact type. Valid values: NONE (no artifact), SEMANTIC_SUGGESTIONS (suggestions), and ANALYSIS_CONVERSATION (analysis conversation).
        self.result_type = result_type
        # The description of the scan coverage and skipped records.
        self.scan_notice = scan_notice
        # The number of scanned records. For the unit, see countUnit.
        self.scanned_count = scanned_count
        # The analysis scenario. Valid values: GENERAL (general analysis, default), FEEDBACK (upvote and downvote analysis), and CREDIT (actual deduction analysis).
        self.scenario = scenario
        # The actual start time. The time is displayed in UTC. This parameter is empty if the execution has not started.
        self.started_at = started_at
        # The scan status. Valid values: QUEUED (queued), RUNNING (running), SUCCESS (successful), FAILED (failed), and CANCELLED (canceled).
        self.status = status
        # The execution ID of a scan, which is returned by the run operation or the execution record list.
        self.task_key = task_key
        # The target number of records for the current scan. This parameter is empty if the number is unknown.
        self.total_count = total_count
        # The trigger source of the current execution.
        self.trigger_type = trigger_type
        # The end time of the current scan window, exclusive. The time is displayed in UTC.
        self.window_end = window_end
        # The start time of the current scan window, inclusive. The time is displayed in UTC.
        self.window_start = window_start

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analysis_type is not None:
            result['analysisType'] = self.analysis_type

        if self.blocked_reason is not None:
            result['blockedReason'] = self.blocked_reason

        if self.can_continue is not None:
            result['canContinue'] = self.can_continue

        if self.code is not None:
            result['code'] = self.code

        if self.count_unit is not None:
            result['countUnit'] = self.count_unit

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.definition_id is not None:
            result['definitionId'] = self.definition_id

        if self.definition_version is not None:
            result['definitionVersion'] = self.definition_version

        if self.dispatch_status is not None:
            result['dispatchStatus'] = self.dispatch_status

        if self.ended_at is not None:
            result['endedAt'] = self.ended_at

        if self.execution_mode is not None:
            result['executionMode'] = self.execution_mode

        if self.failure_reason is not None:
            result['failureReason'] = self.failure_reason

        if self.message is not None:
            result['message'] = self.message

        if self.name is not None:
            result['name'] = self.name

        if self.progress_phase is not None:
            result['progressPhase'] = self.progress_phase

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.result_type is not None:
            result['resultType'] = self.result_type

        if self.scan_notice is not None:
            result['scanNotice'] = self.scan_notice

        if self.scanned_count is not None:
            result['scannedCount'] = self.scanned_count

        if self.scenario is not None:
            result['scenario'] = self.scenario

        if self.started_at is not None:
            result['startedAt'] = self.started_at

        if self.status is not None:
            result['status'] = self.status

        if self.task_key is not None:
            result['taskKey'] = self.task_key

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        if self.trigger_type is not None:
            result['triggerType'] = self.trigger_type

        if self.window_end is not None:
            result['windowEnd'] = self.window_end

        if self.window_start is not None:
            result['windowStart'] = self.window_start

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('analysisType') is not None:
            self.analysis_type = m.get('analysisType')

        if m.get('blockedReason') is not None:
            self.blocked_reason = m.get('blockedReason')

        if m.get('canContinue') is not None:
            self.can_continue = m.get('canContinue')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('countUnit') is not None:
            self.count_unit = m.get('countUnit')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('definitionId') is not None:
            self.definition_id = m.get('definitionId')

        if m.get('definitionVersion') is not None:
            self.definition_version = m.get('definitionVersion')

        if m.get('dispatchStatus') is not None:
            self.dispatch_status = m.get('dispatchStatus')

        if m.get('endedAt') is not None:
            self.ended_at = m.get('endedAt')

        if m.get('executionMode') is not None:
            self.execution_mode = m.get('executionMode')

        if m.get('failureReason') is not None:
            self.failure_reason = m.get('failureReason')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('progressPhase') is not None:
            self.progress_phase = m.get('progressPhase')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('resultType') is not None:
            self.result_type = m.get('resultType')

        if m.get('scanNotice') is not None:
            self.scan_notice = m.get('scanNotice')

        if m.get('scannedCount') is not None:
            self.scanned_count = m.get('scannedCount')

        if m.get('scenario') is not None:
            self.scenario = m.get('scenario')

        if m.get('startedAt') is not None:
            self.started_at = m.get('startedAt')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskKey') is not None:
            self.task_key = m.get('taskKey')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        if m.get('triggerType') is not None:
            self.trigger_type = m.get('triggerType')

        if m.get('windowEnd') is not None:
            self.window_end = m.get('windowEnd')

        if m.get('windowStart') is not None:
            self.window_start = m.get('windowStart')

        return self

