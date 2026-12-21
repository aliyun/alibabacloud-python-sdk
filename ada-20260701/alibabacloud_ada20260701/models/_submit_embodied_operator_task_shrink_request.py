# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitEmbodiedOperatorTaskShrinkRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        input_shrink: str = None,
        name: str = None,
        operator_id: str = None,
        operator_version: str = None,
        output_uri: str = None,
        parameters_shrink: str = None,
        target_source_id: str = None,
    ):
        # The creator-scoped idempotency token. It must be 1 to 128 characters in length and can contain letters, digits, periods, underscores, colons, and hyphens. Identical requests return the original task, while different requests return 409 EmbodiedOperator.IdempotencyConflict.
        # 
        # This parameter is required.
        self.client_token = client_token
        # The task input object. Pass the corresponding fields based on `Input.Type`: `OSS_VIDEO` (an `oss://` MP4 path with `SourceId` or a native OSS HTTPS MP4 signed URL without `SourceId`), `OSS_PATH` (a single collection directory with `SourceId`), or `DATASET_VERSION` (a published dataset, where `VersionId` can be omitted). For specific fields, refer to the supplementary request parameter descriptions.
        # 
        # This parameter is required.
        self.input_shrink = input_shrink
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
        self.parameters_shrink = parameters_shrink
        # The optional target write data source ID. It is used to write task results to a specified customer-owned OSS data source for read-only public datasets or native OSS HTTPS `VideoUri` without `SourceId`. If this parameter is not passed, the customer `OutputUri` cannot be specified; otherwise, `403 Forbidden` is returned. After this parameter is specified, the platform temporarily stores the input video in the target customer OSS.
        self.target_source_id = target_source_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.input_shrink is not None:
            result['Input'] = self.input_shrink

        if self.name is not None:
            result['Name'] = self.name

        if self.operator_id is not None:
            result['OperatorId'] = self.operator_id

        if self.operator_version is not None:
            result['OperatorVersion'] = self.operator_version

        if self.output_uri is not None:
            result['OutputUri'] = self.output_uri

        if self.parameters_shrink is not None:
            result['Parameters'] = self.parameters_shrink

        if self.target_source_id is not None:
            result['TargetSourceId'] = self.target_source_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Input') is not None:
            self.input_shrink = m.get('Input')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OperatorId') is not None:
            self.operator_id = m.get('OperatorId')

        if m.get('OperatorVersion') is not None:
            self.operator_version = m.get('OperatorVersion')

        if m.get('OutputUri') is not None:
            self.output_uri = m.get('OutputUri')

        if m.get('Parameters') is not None:
            self.parameters_shrink = m.get('Parameters')

        if m.get('TargetSourceId') is not None:
            self.target_source_id = m.get('TargetSourceId')

        return self

