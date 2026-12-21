# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class GetEmbodiedOperatorTaskResponseBody(DaraModel):
    def __init__(
        self,
        cancel_requested: bool = None,
        created_at: int = None,
        error_code: str = None,
        error_message: str = None,
        input: main_models.GetEmbodiedOperatorTaskResponseBodyInput = None,
        name: str = None,
        operator_id: str = None,
        output_uri: str = None,
        parameters: main_models.GetEmbodiedOperatorTaskResponseBodyParameters = None,
        progress: main_models.GetEmbodiedOperatorTaskResponseBodyProgress = None,
        request_id: str = None,
        resolved_version: str = None,
        result_error_code: str = None,
        result_status: str = None,
        state: str = None,
        success: bool = None,
        task_id: str = None,
        updated_at: int = None,
    ):
        # Indicates whether a cancellation request has been accepted. A value of `true` does not mean that remote execution has stopped.
        # 
        # This parameter is required.
        self.cancel_requested = cancel_requested
        # The time when the task was accepted. The value is a UNIX timestamp in milliseconds.
        # 
        # This parameter is required.
        self.created_at = created_at
        # The public error code for the task failure cause. `null` is returned if no task error occurs.
        self.error_code = error_code
        # The task error description and recovery suggestions. `null` is returned if no known description is available, which does not indicate a data quality conclusion.
        self.error_message = error_message
        # The normalized frozen input object. For specific fields, refer to the additional response parameter descriptions.
        # 
        # This parameter is required.
        self.input = input
        # The display name of the task. If Name is not specified during creation, TaskId is returned.
        self.name = name
        # The unique identifier of the operator used by the task.
        # 
        # This parameter is required.
        self.operator_id = operator_id
        # Optional. For single-video quality inspection tasks, if `OutputUri` is explicitly specified, the directory where the report is located is returned (the report file name is `<TaskId>.json`). If no directory is specified or batch input is used, the actual result directory is returned. This field is omitted for tasks that use platform-managed storage.
        self.output_uri = output_uri
        # The normalized business parameters of the task. For specific fields, refer to the additional response parameter descriptions.
        # 
        # This parameter is required.
        self.parameters = parameters
        # Optional. The verified task progress after post-collection quality inspection. This field is omitted if the list is not frozen, the task is not `embodied_precheck_mc`, or the progress is unavailable. For specific fields, refer to the additional response parameter descriptions.
        self.progress = progress
        # The request ID, which is used for Tracing Analysis and troubleshooting.
        # 
        # This parameter is required.
        self.request_id = request_id
        # The operator version fixed at the time of acceptance.
        # 
        # This parameter is required.
        self.resolved_version = resolved_version
        # The independent error code for the artifact archiving or export failure cause. `null` is returned if no archiving error occurs.
        self.result_error_code = result_error_code
        # The readiness status of the artifact, which is independent of the execution status. Valid values: `pending` (waiting for results), `available` (readable), `unavailable` (no available artifacts), and `failed` (archiving failed).
        # 
        # This parameter is required.
        self.result_status = result_status
        # The execution status of the task. Valid values: `accepted`, `submitting`, `queued`, `running`, `cancelling`, `succeeded`, `failed`, `cancelled`, and `unknown`.
        # 
        # This parameter is required.
        self.state = state
        # Indicates whether the operation is successful. `true` is returned for a successful response, and an error response is returned upon failure.
        # 
        # This parameter is required.
        self.success = success
        # The unique identifier of the task. The format is `opt_` followed by 32 lowercase hexadecimal characters.
        # 
        # This parameter is required.
        self.task_id = task_id
        # The time when the task status was last updated. The value is a UNIX timestamp in milliseconds.
        # 
        # This parameter is required.
        self.updated_at = updated_at

    def validate(self):
        if self.input:
            self.input.validate()
        if self.parameters:
            self.parameters.validate()
        if self.progress:
            self.progress.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cancel_requested is not None:
            result['CancelRequested'] = self.cancel_requested

        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.input is not None:
            result['Input'] = self.input.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.operator_id is not None:
            result['OperatorId'] = self.operator_id

        if self.output_uri is not None:
            result['OutputUri'] = self.output_uri

        if self.parameters is not None:
            result['Parameters'] = self.parameters.to_map()

        if self.progress is not None:
            result['Progress'] = self.progress.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.resolved_version is not None:
            result['ResolvedVersion'] = self.resolved_version

        if self.result_error_code is not None:
            result['ResultErrorCode'] = self.result_error_code

        if self.result_status is not None:
            result['ResultStatus'] = self.result_status

        if self.state is not None:
            result['State'] = self.state

        if self.success is not None:
            result['Success'] = self.success

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CancelRequested') is not None:
            self.cancel_requested = m.get('CancelRequested')

        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('Input') is not None:
            temp_model = main_models.GetEmbodiedOperatorTaskResponseBodyInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OperatorId') is not None:
            self.operator_id = m.get('OperatorId')

        if m.get('OutputUri') is not None:
            self.output_uri = m.get('OutputUri')

        if m.get('Parameters') is not None:
            temp_model = main_models.GetEmbodiedOperatorTaskResponseBodyParameters()
            self.parameters = temp_model.from_map(m.get('Parameters'))

        if m.get('Progress') is not None:
            temp_model = main_models.GetEmbodiedOperatorTaskResponseBodyProgress()
            self.progress = temp_model.from_map(m.get('Progress'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResolvedVersion') is not None:
            self.resolved_version = m.get('ResolvedVersion')

        if m.get('ResultErrorCode') is not None:
            self.result_error_code = m.get('ResultErrorCode')

        if m.get('ResultStatus') is not None:
            self.result_status = m.get('ResultStatus')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        return self

class GetEmbodiedOperatorTaskResponseBodyProgress(DaraModel):
    def __init__(
        self,
        failed: int = None,
        remaining: int = None,
        running: int = None,
        succeeded: int = None,
        total: int = None,
    ):
        # The number of logical details that failed to be processed.
        # 
        # This parameter is required.
        self.failed = failed
        # The number of logical details that have not started or remain incomplete after task termination.
        # 
        # This parameter is required.
        self.remaining = remaining
        # The number of logical details currently being processed.
        # 
        # This parameter is required.
        self.running = running
        # The number of logical details for which valid evaluation results have been generated, including details identified with quality issues.
        # 
        # This parameter is required.
        self.succeeded = succeeded
        # The total number of frozen logical details, which is equal to the sum of Remaining, Running, Succeeded, and Failed.
        # 
        # This parameter is required.
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.failed is not None:
            result['Failed'] = self.failed

        if self.remaining is not None:
            result['Remaining'] = self.remaining

        if self.running is not None:
            result['Running'] = self.running

        if self.succeeded is not None:
            result['Succeeded'] = self.succeeded

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Failed') is not None:
            self.failed = m.get('Failed')

        if m.get('Remaining') is not None:
            self.remaining = m.get('Remaining')

        if m.get('Running') is not None:
            self.running = m.get('Running')

        if m.get('Succeeded') is not None:
            self.succeeded = m.get('Succeeded')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class GetEmbodiedOperatorTaskResponseBodyParameters(DaraModel):
    def __init__(
        self,
        options: Dict[str, Any] = None,
        timeout_seconds: int = None,
    ):
        # The dictionary of operator extension parameters, which retains inner key names and original JSON types. Optional for `embodied_precheck_mc`. You can use `DecisionThresholds` to adjust the judgment thresholds for `R01` to `R12`. For specific fields, refer to the supplementary request parameter descriptions.
        self.options = options
        # The maximum allowed runtime duration in seconds for a single task, calculated from the acceptance time (`CreatedAt`). This includes queuing, input preparation, and remote computing. Valid values: 60 to 259200 (72 hours). The actual maximum upper limit is subject to the region configuration. If omitted, the default value of the current region is used. The default value for `embodied_precheck_mc` is 259200 seconds. After a timeout, the platform automatically triggers cancellation and sets `ErrorCode` to `TaskTimeout`. There may be a short delay in cancellation convergence.
        self.timeout_seconds = timeout_seconds

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.options is not None:
            result['Options'] = self.options

        if self.timeout_seconds is not None:
            result['TimeoutSeconds'] = self.timeout_seconds

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Options') is not None:
            self.options = m.get('Options')

        if m.get('TimeoutSeconds') is not None:
            self.timeout_seconds = m.get('TimeoutSeconds')

        return self

class GetEmbodiedOperatorTaskResponseBodyInput(DaraModel):
    def __init__(
        self,
        dataset_id: str = None,
        dataset_uris: List[str] = None,
        source_id: str = None,
        type: str = None,
        version_id: str = None,
        video_uri: str = None,
    ):
        # Required for `DATASET_VERSION`. Specify the ID of the published embodied dataset.
        self.dataset_id = dataset_id
        # Required for `OSS_PATH`. Specify non-overlapping OSS directory URIs within the same authorized data source. `embodied_precheck_mc` accepts only a single complete collection directory and automatically identifies its format.
        self.dataset_uris = dataset_uris
        # Required for `OSS_PATH` and for `OSS_VIDEO` that uses the `oss://` protocol. Do not pass this parameter for `OSS_VIDEO` that uses native OSS HTTPS signed links or for `DATASET_VERSION`.
        self.source_id = source_id
        # The input type, which corresponds to the input types supported by the operator version. Valid values: `OSS_VIDEO`, `OSS_PATH`, and `DATASET_VERSION`.
        # 
        # This parameter is required.
        self.type = type
        # Optional for `DATASET_VERSION`. Specify an explicit immutable version ID. If this parameter is omitted or an empty string is passed, the acceptance phase automatically resolves and freezes the latest published version. GetEmbodiedOperatorTask echoes the actual frozen version ID.
        self.version_id = version_id
        # Required for `OSS_VIDEO`. Supports an authorized `oss://` MP4 path with SourceId (up to 2,048 characters) or a native OSS HTTPS MP4 signed download link without SourceId (up to 1 GiB per file and up to 16,384 characters). You can use TargetSourceId to write the results to the customer\"s own OSS.
        self.video_uri = video_uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dataset_id is not None:
            result['DatasetId'] = self.dataset_id

        if self.dataset_uris is not None:
            result['DatasetUris'] = self.dataset_uris

        if self.source_id is not None:
            result['SourceId'] = self.source_id

        if self.type is not None:
            result['Type'] = self.type

        if self.version_id is not None:
            result['VersionId'] = self.version_id

        if self.video_uri is not None:
            result['VideoUri'] = self.video_uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DatasetId') is not None:
            self.dataset_id = m.get('DatasetId')

        if m.get('DatasetUris') is not None:
            self.dataset_uris = m.get('DatasetUris')

        if m.get('SourceId') is not None:
            self.source_id = m.get('SourceId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('VersionId') is not None:
            self.version_id = m.get('VersionId')

        if m.get('VideoUri') is not None:
            self.video_uri = m.get('VideoUri')

        return self

