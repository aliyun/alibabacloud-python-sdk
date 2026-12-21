# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class SubmitEmbodiedOperatorTaskRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        input: main_models.SubmitEmbodiedOperatorTaskRequestInput = None,
        name: str = None,
        operator_id: str = None,
        operator_version: str = None,
        output_uri: str = None,
        parameters: main_models.SubmitEmbodiedOperatorTaskRequestParameters = None,
        target_source_id: str = None,
    ):
        # The creator-scoped idempotency token. It must be 1 to 128 characters in length and can contain letters, digits, periods, underscores, colons, and hyphens. Identical requests return the original task, while different requests return 409 EmbodiedOperator.IdempotencyConflict.
        # 
        # This parameter is required.
        self.client_token = client_token
        # The task input object. Pass the corresponding fields based on `Input.Type`: `OSS_VIDEO` (an `oss://` MP4 path with `SourceId` or a native OSS HTTPS MP4 signed URL without `SourceId`), `OSS_PATH` (a single collection directory with `SourceId`), or `DATASET_VERSION` (a published dataset, where `VersionId` can be omitted). For specific fields, refer to the supplementary request parameter descriptions.
        # 
        # This parameter is required.
        self.input = input
        # Optional. The name must be 1 to 128 characters in length, cannot be empty after leading and trailing spaces are removed, and cannot contain control characters.
        self.name = name
        # The unique identifier of the operator. It must be 1 to 128 characters in length and can contain letters, digits, underscores, and hyphens. Currently, only `embodied_precheck_mc` is available.
        # 
        # This parameter is required.
        self.operator_id = operator_id
        # Optional. The explicit semantic version (for example, `v1.0.0` for `embodied_precheck_mc`). If omitted, the current default version is automatically fixed during the acceptance phase. For idempotent retries, this parameter must be omitted or match the initially fixed version.
        self.operator_version = operator_version
        # The optional OSS result output directory. It must be within the scope of a customer-authorized writable data source. For a single-video quality check task (`OSS_VIDEO`), if explicitly specified, the report is written to this directory with the file name `<TaskId>.json`. If not specified or for batch input, refer to the actual result directory returned by `GetEmbodiedOperatorTask`.
        self.output_uri = output_uri
        # Optional. The unified task parameter object, which includes the timeout period `TimeoutSeconds` and the extended operator dictionary `Options`. If omitted, default values are used. For specific fields, refer to the supplementary request parameter descriptions.
        self.parameters = parameters
        # The optional target write data source ID. It is used to write task results to a specified customer-owned OSS data source for read-only public datasets or native OSS HTTPS `VideoUri` without `SourceId`. If this parameter is not passed, the customer `OutputUri` cannot be specified; otherwise, `403 Forbidden` is returned. After this parameter is specified, the platform temporarily stores the input video in the target customer OSS.
        self.target_source_id = target_source_id

    def validate(self):
        if self.input:
            self.input.validate()
        if self.parameters:
            self.parameters.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.input is not None:
            result['Input'] = self.input.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.operator_id is not None:
            result['OperatorId'] = self.operator_id

        if self.operator_version is not None:
            result['OperatorVersion'] = self.operator_version

        if self.output_uri is not None:
            result['OutputUri'] = self.output_uri

        if self.parameters is not None:
            result['Parameters'] = self.parameters.to_map()

        if self.target_source_id is not None:
            result['TargetSourceId'] = self.target_source_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Input') is not None:
            temp_model = main_models.SubmitEmbodiedOperatorTaskRequestInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OperatorId') is not None:
            self.operator_id = m.get('OperatorId')

        if m.get('OperatorVersion') is not None:
            self.operator_version = m.get('OperatorVersion')

        if m.get('OutputUri') is not None:
            self.output_uri = m.get('OutputUri')

        if m.get('Parameters') is not None:
            temp_model = main_models.SubmitEmbodiedOperatorTaskRequestParameters()
            self.parameters = temp_model.from_map(m.get('Parameters'))

        if m.get('TargetSourceId') is not None:
            self.target_source_id = m.get('TargetSourceId')

        return self

class SubmitEmbodiedOperatorTaskRequestParameters(DaraModel):
    def __init__(
        self,
        options: Dict[str, Any] = None,
        timeout_seconds: int = None,
    ):
        # The dictionary of extended operator parameters, which retains inner key names and original JSON types. Optional for `embodied_precheck_mc`. Supports adjusting the decision thresholds for `R01` to `R12` through `DecisionThresholds`. For specific fields, refer to the supplementary request parameter descriptions.
        self.options = options
        # The maximum allowed runtime in seconds for a single task, calculated from the acceptance time (`CreatedAt`). This includes queuing, input preparation, and remote computing. Valid values: 60 to 259200 (72 hours). The actual maximum limit is subject to the region configuration. If omitted, the default value of the current region is used (259200 seconds for `embodied_precheck_mc`). Upon timeout, the platform automatically triggers a cancellation and sets `ErrorCode` to `TaskTimeout`. A short delay may occur during cancellation convergence.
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

class SubmitEmbodiedOperatorTaskRequestInput(DaraModel):
    def __init__(
        self,
        dataset_id: str = None,
        dataset_uris: List[str] = None,
        source_id: str = None,
        type: str = None,
        version_id: str = None,
        video_uri: str = None,
    ):
        # Required for `DATASET_VERSION`. The ID of the published embodied dataset.
        self.dataset_id = dataset_id
        # Required for `OSS_PATH`. The non-overlapping OSS directory URIs within the same authorized data source. `embodied_precheck_mc` accepts only a single complete collection directory and automatically identifies its format.
        self.dataset_uris = dataset_uris
        # Required for `OSS_PATH` and `OSS_VIDEO` that uses the `oss://` protocol. Do not pass this parameter for `OSS_VIDEO` that uses native OSS HTTPS signed URLs or for `DATASET_VERSION`.
        self.source_id = source_id
        # The input type supported by the operator version. Valid values: `OSS_VIDEO`, `OSS_PATH`, and `DATASET_VERSION`.
        # 
        # This parameter is required.
        self.type = type
        # Optional for `DATASET_VERSION`. The explicit immutable version ID. If omitted or an empty string is passed, the acceptance phase automatically resolves and freezes the latest published version. `GetEmbodiedOperatorTask` echoes the actually frozen version ID.
        self.version_id = version_id
        # Required for `OSS_VIDEO`. Supports an authorized `oss://` MP4 path with `SourceId` (up to 2,048 characters) or a native OSS HTTPS MP4 signed download URL without `SourceId` (up to 1 GiB per file, up to 16,384 characters. Can be used with `TargetSourceId` to write results to the customer\"s own OSS).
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

