# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_agentloop20260520 import models as main_models
from darabonba.model import DaraModel

class ListPipelineRunsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        runs: List[main_models.ListPipelineRunsResponseBodyRuns] = None,
        total_count: int = None,
    ):
        # The maximum number of entries per page specified in the request. This is an echoed value.
        self.max_results = max_results
        # The token for the next page. An empty string indicates that the current page is the last page.
        self.next_token = next_token
        # The request ID, which is used to locate the request during troubleshooting.
        self.request_id = request_id
        # The list of runs.
        self.runs = runs
        # The total number of pipeline runs that meet the filter conditions.
        self.total_count = total_count

    def validate(self):
        if self.runs:
            for v1 in self.runs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['runs'] = []
        if self.runs is not None:
            for k1 in self.runs:
                result['runs'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.runs = []
        if m.get('runs') is not None:
            for k1 in m.get('runs'):
                temp_model = main_models.ListPipelineRunsResponseBodyRuns()
                self.runs.append(temp_model.from_map(k1))

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListPipelineRunsResponseBodyRuns(DaraModel):
    def __init__(
        self,
        agent_space_name: str = None,
        attempt: int = None,
        error_code: str = None,
        error_message: str = None,
        finish_time: str = None,
        from_time: int = None,
        max_attempts: int = None,
        next_retry_time: str = None,
        pipeline_name: str = None,
        run_id: str = None,
        start_time: str = None,
        stats: Dict[str, Any] = None,
        status: str = None,
        task_version: int = None,
        to_time: int = None,
        total_count: int = None,
        trigger_time: str = None,
        trigger_type: str = None,
    ):
        # The name of the AgentSpace where the run is located.
        self.agent_space_name = agent_space_name
        # The current number of retries.
        self.attempt = attempt
        # The semantic error code.
        self.error_code = error_code
        # The error message. When an OSS import fails or partially succeeds, this field may contain a failure summary and up to three examples, including the package root or object path and the cause.
        self.error_message = error_message
        # The finish time in ISO 8601 UTC format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ss.SSSZ
        self.finish_time = finish_time
        # The start time of the data window in UNIX seconds.
        self.from_time = from_time
        # The maximum number of retries.
        self.max_attempts = max_attempts
        # The next retry time in ISO 8601 UTC format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ss.SSSZ
        self.next_retry_time = next_retry_time
        # The name of the pipeline.
        self.pipeline_name = pipeline_name
        # Run Id
        self.run_id = run_id
        # The execution start time in ISO 8601 UTC format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ss.SSSZ
        self.start_time = start_time
        # The run statistics, including processedRows (processed rows), processedBytes (processed bytes), outputRows (output rows), outputBytes (output bytes), elapsedMs (elapsed milliseconds), cpuSec (CPU seconds), cpuCores (CPU cores), and tokenCount (consumed tokens).
        # 
        # For OSS import row-level billing, `work_total` (billed), `work_success` (successful), `work_failed` (failed), and `work_skipped` (skipped) are used. Package-level failures are billed separately. `work_failed` can be `0` only when there are package-level failures.
        self.stats = stats
        # The run status. Valid values: Pending, Running, Succeeded, Failed, and Cancelled.
        self.status = status
        # The frozen task version number.
        self.task_version = task_version
        # The end time of the data window in UNIX seconds.
        self.to_time = to_time
        # The total number of input records.
        self.total_count = total_count
        # The trigger time in ISO 8601 UTC format.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mm:ss.SSSZ
        self.trigger_time = trigger_time
        # The trigger type. Valid values: Scheduled, Manual, and RunOnce.
        self.trigger_type = trigger_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_space_name is not None:
            result['agentSpaceName'] = self.agent_space_name

        if self.attempt is not None:
            result['attempt'] = self.attempt

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.finish_time is not None:
            result['finishTime'] = self.finish_time

        if self.from_time is not None:
            result['fromTime'] = self.from_time

        if self.max_attempts is not None:
            result['maxAttempts'] = self.max_attempts

        if self.next_retry_time is not None:
            result['nextRetryTime'] = self.next_retry_time

        if self.pipeline_name is not None:
            result['pipelineName'] = self.pipeline_name

        if self.run_id is not None:
            result['runId'] = self.run_id

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.stats is not None:
            result['stats'] = self.stats

        if self.status is not None:
            result['status'] = self.status

        if self.task_version is not None:
            result['taskVersion'] = self.task_version

        if self.to_time is not None:
            result['toTime'] = self.to_time

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        if self.trigger_time is not None:
            result['triggerTime'] = self.trigger_time

        if self.trigger_type is not None:
            result['triggerType'] = self.trigger_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentSpaceName') is not None:
            self.agent_space_name = m.get('agentSpaceName')

        if m.get('attempt') is not None:
            self.attempt = m.get('attempt')

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('finishTime') is not None:
            self.finish_time = m.get('finishTime')

        if m.get('fromTime') is not None:
            self.from_time = m.get('fromTime')

        if m.get('maxAttempts') is not None:
            self.max_attempts = m.get('maxAttempts')

        if m.get('nextRetryTime') is not None:
            self.next_retry_time = m.get('nextRetryTime')

        if m.get('pipelineName') is not None:
            self.pipeline_name = m.get('pipelineName')

        if m.get('runId') is not None:
            self.run_id = m.get('runId')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('stats') is not None:
            self.stats = m.get('stats')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('taskVersion') is not None:
            self.task_version = m.get('taskVersion')

        if m.get('toTime') is not None:
            self.to_time = m.get('toTime')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        if m.get('triggerTime') is not None:
            self.trigger_time = m.get('triggerTime')

        if m.get('triggerType') is not None:
            self.trigger_type = m.get('triggerType')

        return self

