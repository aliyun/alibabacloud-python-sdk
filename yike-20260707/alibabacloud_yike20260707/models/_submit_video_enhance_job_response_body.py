# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_yike20260707 import models as main_models
from darabonba.model import DaraModel

class SubmitVideoEnhanceJobResponseBody(DaraModel):
    def __init__(
        self,
        artifacts: List[main_models.SubmitVideoEnhanceJobResponseBodyArtifacts] = None,
        job: main_models.SubmitVideoEnhanceJobResponseBodyJob = None,
        job_id: str = None,
        request_id: str = None,
    ):
        # **[Deprecated]** This parameter is deprecated.
        self.artifacts = artifacts
        # The task details.
        self.job = job
        # The ID of the task.
        self.job_id = job_id
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.artifacts:
            for v1 in self.artifacts:
                 if v1:
                    v1.validate()
        if self.job:
            self.job.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Artifacts'] = []
        if self.artifacts is not None:
            for k1 in self.artifacts:
                result['Artifacts'].append(k1.to_map() if k1 else None)

        if self.job is not None:
            result['Job'] = self.job.to_map()

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.artifacts = []
        if m.get('Artifacts') is not None:
            for k1 in m.get('Artifacts'):
                temp_model = main_models.SubmitVideoEnhanceJobResponseBodyArtifacts()
                self.artifacts.append(temp_model.from_map(k1))

        if m.get('Job') is not None:
            temp_model = main_models.SubmitVideoEnhanceJobResponseBodyJob()
            self.job = temp_model.from_map(m.get('Job'))

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class SubmitVideoEnhanceJobResponseBodyJob(DaraModel):
    def __init__(
        self,
        codec: str = None,
        job_id: str = None,
        media_id: str = None,
        model: str = None,
        name: str = None,
        status: str = None,
        target_short_edge: int = None,
    ):
        # The output codec. Valid values: `H264` and `H265`.
        self.codec = codec
        # The ID of the task.
        self.job_id = job_id
        # The media asset ID in Wanjing Yike.
        self.media_id = media_id
        # The enhancement model type. Valid value: `WonderVSR-Pro`. This parameter is returned only if the Model parameter is specified when the task is submitted.
        self.model = model
        # The name of the task.
        self.name = name
        # The status of the task. Valid values:
        # - Init: The task is initialized.
        # - Processing: The task is running.
        # - Success: The task is successful.
        # - Fail: The task failed.
        # - Cancelled: The task is canceled.
        self.status = status
        # The target short edge of the resolution.
        self.target_short_edge = target_short_edge

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.codec is not None:
            result['Codec'] = self.codec

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.model is not None:
            result['Model'] = self.model

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        if self.target_short_edge is not None:
            result['TargetShortEdge'] = self.target_short_edge

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Codec') is not None:
            self.codec = m.get('Codec')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TargetShortEdge') is not None:
            self.target_short_edge = m.get('TargetShortEdge')

        return self

class SubmitVideoEnhanceJobResponseBodyArtifacts(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        name: str = None,
        status: str = None,
        type: str = None,
    ):
        # The ID of the artifact, which is the media asset ID. This parameter is returned when the artifact status is completed.
        self.asset_id = asset_id
        # The name of the artifact. The name remains consistent across calls.
        self.name = name
        # The status of the artifact. Valid values: generating, completed, and failed.
        self.status = status
        # The asset type. Valid value: video.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_id is not None:
            result['AssetId'] = self.asset_id

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetId') is not None:
            self.asset_id = m.get('AssetId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

