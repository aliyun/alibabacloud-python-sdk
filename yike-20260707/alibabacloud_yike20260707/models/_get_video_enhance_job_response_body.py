# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_yike20260707 import models as main_models
from darabonba.model import DaraModel

class GetVideoEnhanceJobResponseBody(DaraModel):
    def __init__(
        self,
        artifacts: List[main_models.GetVideoEnhanceJobResponseBodyArtifacts] = None,
        job: main_models.GetVideoEnhanceJobResponseBodyJob = None,
        polling: int = None,
        request_id: str = None,
    ):
        # **[Deprecated]**.
        self.artifacts = artifacts
        # The job details.
        self.job = job
        # **[Deprecated]**.
        self.polling = polling
        # RequestId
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

        if self.polling is not None:
            result['Polling'] = self.polling

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.artifacts = []
        if m.get('Artifacts') is not None:
            for k1 in m.get('Artifacts'):
                temp_model = main_models.GetVideoEnhanceJobResponseBodyArtifacts()
                self.artifacts.append(temp_model.from_map(k1))

        if m.get('Job') is not None:
            temp_model = main_models.GetVideoEnhanceJobResponseBodyJob()
            self.job = temp_model.from_map(m.get('Job'))

        if m.get('Polling') is not None:
            self.polling = m.get('Polling')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetVideoEnhanceJobResponseBodyJob(DaraModel):
    def __init__(
        self,
        codec: str = None,
        create_time: str = None,
        enhance_result: main_models.GetVideoEnhanceJobResponseBodyJobEnhanceResult = None,
        error_code: str = None,
        error_message: str = None,
        finish_time: str = None,
        input: str = None,
        job_id: str = None,
        media_id: str = None,
        model: str = None,
        name: str = None,
        output: str = None,
        progress: int = None,
        status: str = None,
        submit_time: str = None,
        target_short_edge: int = None,
        user_data: str = None,
    ):
        # The output codec. Valid values: H264 and H265.
        self.codec = codec
        # The time when the task was created.
        self.create_time = create_time
        # The task result.
        self.enhance_result = enhance_result
        # The error code.
        self.error_code = error_code
        # The error message.
        self.error_message = error_message
        # The time when the task was completed.
        self.finish_time = finish_time
        # The input configuration.
        self.input = input
        # The job ID.
        self.job_id = job_id
        # The output media asset ID.
        self.media_id = media_id
        # The enhancement model type. Valid value: WonderVSR-Pro.
        self.model = model
        # The job name.
        self.name = name
        # The output configuration.
        self.output = output
        # The task progress. Valid values: 0 to 100.
        self.progress = progress
        # The job status. Valid values:
        # - Init: Initialized.
        # - Processing: Running.
        # - Success: Succeeded.
        # - Fail: Failed.
        # - Cancelled: Canceled.
        self.status = status
        # The time when the task was submitted.
        self.submit_time = submit_time
        # The short edge of the target resolution.
        self.target_short_edge = target_short_edge
        # The user pass-through data.
        self.user_data = user_data

    def validate(self):
        if self.enhance_result:
            self.enhance_result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.codec is not None:
            result['Codec'] = self.codec

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.enhance_result is not None:
            result['EnhanceResult'] = self.enhance_result.to_map()

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.finish_time is not None:
            result['FinishTime'] = self.finish_time

        if self.input is not None:
            result['Input'] = self.input

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.model is not None:
            result['Model'] = self.model

        if self.name is not None:
            result['Name'] = self.name

        if self.output is not None:
            result['Output'] = self.output

        if self.progress is not None:
            result['Progress'] = self.progress

        if self.status is not None:
            result['Status'] = self.status

        if self.submit_time is not None:
            result['SubmitTime'] = self.submit_time

        if self.target_short_edge is not None:
            result['TargetShortEdge'] = self.target_short_edge

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Codec') is not None:
            self.codec = m.get('Codec')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('EnhanceResult') is not None:
            temp_model = main_models.GetVideoEnhanceJobResponseBodyJobEnhanceResult()
            self.enhance_result = temp_model.from_map(m.get('EnhanceResult'))

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('FinishTime') is not None:
            self.finish_time = m.get('FinishTime')

        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Output') is not None:
            self.output = m.get('Output')

        if m.get('Progress') is not None:
            self.progress = m.get('Progress')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubmitTime') is not None:
            self.submit_time = m.get('SubmitTime')

        if m.get('TargetShortEdge') is not None:
            self.target_short_edge = m.get('TargetShortEdge')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class GetVideoEnhanceJobResponseBodyJobEnhanceResult(DaraModel):
    def __init__(
        self,
        file_size: int = None,
        output_url: str = None,
        signed_url: str = None,
    ):
        # The size of the output file, in bytes.
        self.file_size = file_size
        # The URL of the output file.
        self.output_url = output_url
        # The signed download URL.
        self.signed_url = signed_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_size is not None:
            result['FileSize'] = self.file_size

        if self.output_url is not None:
            result['OutputUrl'] = self.output_url

        if self.signed_url is not None:
            result['SignedUrl'] = self.signed_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileSize') is not None:
            self.file_size = m.get('FileSize')

        if m.get('OutputUrl') is not None:
            self.output_url = m.get('OutputUrl')

        if m.get('SignedUrl') is not None:
            self.signed_url = m.get('SignedUrl')

        return self

class GetVideoEnhanceJobResponseBodyArtifacts(DaraModel):
    def __init__(
        self,
        asset_id: str = None,
        name: str = None,
        status: str = None,
        type: str = None,
    ):
        # The artifact ID, which is the media asset ID. This parameter is returned only when the status is completed.
        self.asset_id = asset_id
        # The artifact name, which remains consistent across calls.
        self.name = name
        # The artifact status. Valid values: generating, completed, and failed.
        self.status = status
        # The Asset Type (video).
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

