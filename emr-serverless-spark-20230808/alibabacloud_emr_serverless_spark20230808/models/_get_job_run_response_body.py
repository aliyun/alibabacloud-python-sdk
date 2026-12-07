# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_emr_serverless_spark20230808 import models as main_models
from darabonba.model import DaraModel

class GetJobRunResponseBody(DaraModel):
    def __init__(
        self,
        job_run: main_models.GetJobRunResponseBodyJobRun = None,
        request_id: str = None,
    ):
        # The job run details.
        self.job_run = job_run
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.job_run:
            self.job_run.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job_run is not None:
            result['jobRun'] = self.job_run.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('jobRun') is not None:
            temp_model = main_models.GetJobRunResponseBodyJobRun()
            self.job_run = temp_model.from_map(m.get('jobRun'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetJobRunResponseBodyJobRun(DaraModel):
    def __init__(
        self,
        code_type: str = None,
        configuration_overrides: main_models.GetJobRunResponseBodyJobRunConfigurationOverrides = None,
        display_release_version: str = None,
        end_time: int = None,
        environment_id: str = None,
        execution_timeout_seconds: int = None,
        first_report_time: int = None,
        fusion: bool = None,
        job_driver: main_models.JobDriver = None,
        job_run_id: str = None,
        log: main_models.RunLog = None,
        name: str = None,
        notebook_access_url: str = None,
        priority: str = None,
        release_version: str = None,
        resource_owner_id: str = None,
        resource_queue_id: str = None,
        resource_startup_duration_ms: int = None,
        run_duration_ms: int = None,
        state: str = None,
        state_change_reason: main_models.GetJobRunResponseBodyJobRunStateChangeReason = None,
        submit_time: int = None,
        tags: List[main_models.Tag] = None,
        token_details: List[main_models.GetJobRunResponseBodyJobRunTokenDetails] = None,
        total_tokens: int = None,
        web_ui: str = None,
        workspace_id: str = None,
    ):
        # The code type of the job run. Valid values:
        # 
        # - SQL
        # 
        # - JAR
        # 
        # - PYTHON
        self.code_type = code_type
        # The configuration overrides for the Spark job.
        self.configuration_overrides = configuration_overrides
        # The version actually displayed in the console.
        self.display_release_version = display_release_version
        # The end time of the job run. The value is a UNIX timestamp in milliseconds.
        self.end_time = end_time
        # The environment ID.
        self.environment_id = environment_id
        # The execution timeout period.
        self.execution_timeout_seconds = execution_timeout_seconds
        # The timestamp in milliseconds when the resources are ready, which is the first report time. If the first report time is empty, the job report time is used. If both are empty, null is returned.
        self.first_report_time = first_report_time
        # Specifies whether Fusion engine acceleration is enabled.
        self.fusion = fusion
        # The information about the Spark driver.
        self.job_driver = job_driver
        # The job run ID.
        self.job_run_id = job_run_id
        # The path to the execution log.
        self.log = log
        # The name of the job run.
        self.name = name
        # The download URL of the notebook file. This parameter is returned only when the job type is NOTEBOOK.
        self.notebook_access_url = notebook_access_url
        # The priority of the job run.
        self.priority = priority
        # The Spark DPI engine version used to run the job.
        self.release_version = release_version
        # The UID of the user who created the job run.
        self.resource_owner_id = resource_owner_id
        # The name of the queue used to run the job.
        self.resource_queue_id = resource_queue_id
        # The resource startup duration in milliseconds, which is calculated by subtracting the first submission time from the resource ready time. If the first submission time or the resource ready time is missing, or if the calculation result is negative, null is returned instead of 0.
        self.resource_startup_duration_ms = resource_startup_duration_ms
        # The job run duration in milliseconds, which is calculated by subtracting the resource ready time from the job end time. If the job is not ended, the current time is used. If the resource ready time is missing or the calculation result is negative, null is returned instead of 0.
        self.run_duration_ms = run_duration_ms
        # The state of the job run.
        self.state = state
        # The reason for the state change.
        self.state_change_reason = state_change_reason
        # The submission time of the job run. The value is a UNIX timestamp in milliseconds.
        self.submit_time = submit_time
        # The list of tags.
        self.tags = tags
        # The details of the tokens consumed.
        self.token_details = token_details
        # The total number of tokens consumed.
        self.total_tokens = total_tokens
        # The Web UI of the job run.
        self.web_ui = web_ui
        # The workspace ID.
        self.workspace_id = workspace_id

    def validate(self):
        if self.configuration_overrides:
            self.configuration_overrides.validate()
        if self.job_driver:
            self.job_driver.validate()
        if self.log:
            self.log.validate()
        if self.state_change_reason:
            self.state_change_reason.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()
        if self.token_details:
            for v1 in self.token_details:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code_type is not None:
            result['codeType'] = self.code_type

        if self.configuration_overrides is not None:
            result['configurationOverrides'] = self.configuration_overrides.to_map()

        if self.display_release_version is not None:
            result['displayReleaseVersion'] = self.display_release_version

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.environment_id is not None:
            result['environmentId'] = self.environment_id

        if self.execution_timeout_seconds is not None:
            result['executionTimeoutSeconds'] = self.execution_timeout_seconds

        if self.first_report_time is not None:
            result['firstReportTime'] = self.first_report_time

        if self.fusion is not None:
            result['fusion'] = self.fusion

        if self.job_driver is not None:
            result['jobDriver'] = self.job_driver.to_map()

        if self.job_run_id is not None:
            result['jobRunId'] = self.job_run_id

        if self.log is not None:
            result['log'] = self.log.to_map()

        if self.name is not None:
            result['name'] = self.name

        if self.notebook_access_url is not None:
            result['notebookAccessUrl'] = self.notebook_access_url

        if self.priority is not None:
            result['priority'] = self.priority

        if self.release_version is not None:
            result['releaseVersion'] = self.release_version

        if self.resource_owner_id is not None:
            result['resourceOwnerId'] = self.resource_owner_id

        if self.resource_queue_id is not None:
            result['resourceQueueId'] = self.resource_queue_id

        if self.resource_startup_duration_ms is not None:
            result['resourceStartupDurationMs'] = self.resource_startup_duration_ms

        if self.run_duration_ms is not None:
            result['runDurationMs'] = self.run_duration_ms

        if self.state is not None:
            result['state'] = self.state

        if self.state_change_reason is not None:
            result['stateChangeReason'] = self.state_change_reason.to_map()

        if self.submit_time is not None:
            result['submitTime'] = self.submit_time

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        result['tokenDetails'] = []
        if self.token_details is not None:
            for k1 in self.token_details:
                result['tokenDetails'].append(k1.to_map() if k1 else None)

        if self.total_tokens is not None:
            result['totalTokens'] = self.total_tokens

        if self.web_ui is not None:
            result['webUI'] = self.web_ui

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('codeType') is not None:
            self.code_type = m.get('codeType')

        if m.get('configurationOverrides') is not None:
            temp_model = main_models.GetJobRunResponseBodyJobRunConfigurationOverrides()
            self.configuration_overrides = temp_model.from_map(m.get('configurationOverrides'))

        if m.get('displayReleaseVersion') is not None:
            self.display_release_version = m.get('displayReleaseVersion')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('environmentId') is not None:
            self.environment_id = m.get('environmentId')

        if m.get('executionTimeoutSeconds') is not None:
            self.execution_timeout_seconds = m.get('executionTimeoutSeconds')

        if m.get('firstReportTime') is not None:
            self.first_report_time = m.get('firstReportTime')

        if m.get('fusion') is not None:
            self.fusion = m.get('fusion')

        if m.get('jobDriver') is not None:
            temp_model = main_models.JobDriver()
            self.job_driver = temp_model.from_map(m.get('jobDriver'))

        if m.get('jobRunId') is not None:
            self.job_run_id = m.get('jobRunId')

        if m.get('log') is not None:
            temp_model = main_models.RunLog()
            self.log = temp_model.from_map(m.get('log'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('notebookAccessUrl') is not None:
            self.notebook_access_url = m.get('notebookAccessUrl')

        if m.get('priority') is not None:
            self.priority = m.get('priority')

        if m.get('releaseVersion') is not None:
            self.release_version = m.get('releaseVersion')

        if m.get('resourceOwnerId') is not None:
            self.resource_owner_id = m.get('resourceOwnerId')

        if m.get('resourceQueueId') is not None:
            self.resource_queue_id = m.get('resourceQueueId')

        if m.get('resourceStartupDurationMs') is not None:
            self.resource_startup_duration_ms = m.get('resourceStartupDurationMs')

        if m.get('runDurationMs') is not None:
            self.run_duration_ms = m.get('runDurationMs')

        if m.get('state') is not None:
            self.state = m.get('state')

        if m.get('stateChangeReason') is not None:
            temp_model = main_models.GetJobRunResponseBodyJobRunStateChangeReason()
            self.state_change_reason = temp_model.from_map(m.get('stateChangeReason'))

        if m.get('submitTime') is not None:
            self.submit_time = m.get('submitTime')

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.Tag()
                self.tags.append(temp_model.from_map(k1))

        self.token_details = []
        if m.get('tokenDetails') is not None:
            for k1 in m.get('tokenDetails'):
                temp_model = main_models.GetJobRunResponseBodyJobRunTokenDetails()
                self.token_details.append(temp_model.from_map(k1))

        if m.get('totalTokens') is not None:
            self.total_tokens = m.get('totalTokens')

        if m.get('webUI') is not None:
            self.web_ui = m.get('webUI')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class GetJobRunResponseBodyJobRunTokenDetails(DaraModel):
    def __init__(
        self,
        enable_thinking: str = None,
        input_modality: str = None,
        item_code: str = None,
        meter_kind: str = None,
        model_name: str = None,
        quantity: int = None,
        token_range: str = None,
        token_source: str = None,
        token_used: int = None,
    ):
        # Specifies whether thinking mode is enabled.
        self.enable_thinking = enable_thinking
        # The input modality.
        self.input_modality = input_modality
        # The metering item.
        self.item_code = item_code
        # The metering type. Valid values: LANGUAGE, EMBEDDING, COUNT, MULTI, BATCH, ASR, TTS, and REQUEST.
        self.meter_kind = meter_kind
        # The name of the model.
        self.model_name = model_name
        # The quantity.
        self.quantity = quantity
        # The range of input tokens.
        self.token_range = token_range
        # The source of the tokens, such as input or output.
        self.token_source = token_source
        # The number of tokens consumed.
        self.token_used = token_used

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_thinking is not None:
            result['enableThinking'] = self.enable_thinking

        if self.input_modality is not None:
            result['inputModality'] = self.input_modality

        if self.item_code is not None:
            result['itemCode'] = self.item_code

        if self.meter_kind is not None:
            result['meterKind'] = self.meter_kind

        if self.model_name is not None:
            result['modelName'] = self.model_name

        if self.quantity is not None:
            result['quantity'] = self.quantity

        if self.token_range is not None:
            result['tokenRange'] = self.token_range

        if self.token_source is not None:
            result['tokenSource'] = self.token_source

        if self.token_used is not None:
            result['tokenUsed'] = self.token_used

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enableThinking') is not None:
            self.enable_thinking = m.get('enableThinking')

        if m.get('inputModality') is not None:
            self.input_modality = m.get('inputModality')

        if m.get('itemCode') is not None:
            self.item_code = m.get('itemCode')

        if m.get('meterKind') is not None:
            self.meter_kind = m.get('meterKind')

        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')

        if m.get('quantity') is not None:
            self.quantity = m.get('quantity')

        if m.get('tokenRange') is not None:
            self.token_range = m.get('tokenRange')

        if m.get('tokenSource') is not None:
            self.token_source = m.get('tokenSource')

        if m.get('tokenUsed') is not None:
            self.token_used = m.get('tokenUsed')

        return self

class GetJobRunResponseBodyJobRunStateChangeReason(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The error code.
        self.code = code
        # The error message.
        self.message = message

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('message') is not None:
            self.message = m.get('message')

        return self

class GetJobRunResponseBodyJobRunConfigurationOverrides(DaraModel):
    def __init__(
        self,
        configurations: List[main_models.Configuration] = None,
    ):
        # The list of configurations.
        self.configurations = configurations

    def validate(self):
        if self.configurations:
            for v1 in self.configurations:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['configurations'] = []
        if self.configurations is not None:
            for k1 in self.configurations:
                result['configurations'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.configurations = []
        if m.get('configurations') is not None:
            for k1 in m.get('configurations'):
                temp_model = main_models.Configuration()
                self.configurations.append(temp_model.from_map(k1))

        return self

