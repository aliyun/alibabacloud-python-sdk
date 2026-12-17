# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_aiad20261022 import models as main_models
from darabonba.model import DaraModel

class GetVideoSuperResolutionJobResponseBody(DaraModel):
    def __init__(
        self,
        job: main_models.GetVideoSuperResolutionJobResponseBodyJob = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The job details.
        # 
        # This parameter is required.
        self.job = job
        # The ID of the request.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Indicates whether the request is successful. The value is true if the request is successful.
        # 
        # This parameter is required.
        self.success = success

    def validate(self):
        if self.job:
            self.job.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.job is not None:
            result['Job'] = self.job.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Job') is not None:
            temp_model = main_models.GetVideoSuperResolutionJobResponseBodyJob()
            self.job = temp_model.from_map(m.get('Job'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetVideoSuperResolutionJobResponseBodyJob(DaraModel):
    def __init__(
        self,
        algo_type: str = None,
        current_step: str = None,
        display_error_message: str = None,
        error_code: str = None,
        error_message: str = None,
        gmt_create_time: str = None,
        gmt_modified_time: str = None,
        job_id: str = None,
        media_id: str = None,
        result: main_models.GetVideoSuperResolutionJobResponseBodyJobResult = None,
        retryable: bool = None,
        status: str = None,
        strength: str = None,
        target_resolution: int = None,
        user_data: str = None,
    ):
        # The actual effective algorithm tier.
        # 
        # This parameter is required.
        self.algo_type = algo_type
        # The current processing stage. SUPER_RESOLUTION indicates video super resolution, and MEDIA_REGISTER indicates registering the video after super resolution.
        # 
        # This parameter is required.
        self.current_step = current_step
        # The error message that can be displayed to users. This field has a value only when the status is FAILED. The language is determined by the YikeLang parameter of the current query.
        self.display_error_message = display_error_message
        # The error code when the job fails.
        self.error_code = error_code
        # The common English description of the job failure. This field has a value only when the status is FAILED.
        self.error_message = error_message
        # The creation time in ISO 8601 format.
        # 
        # This parameter is required.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.gmt_create_time = gmt_create_time
        # The last update time in ISO 8601 format.
        # 
        # This parameter is required.
        # 
        # Use the UTC time format: yyyy-MM-ddTHH:mmZ
        self.gmt_modified_time = gmt_modified_time
        # The business ID of the job, which is returned by the submit operation.
        # 
        # This parameter is required.
        self.job_id = job_id
        # The media asset ID of the source video when the job is submitted.
        # 
        # This parameter is required.
        self.media_id = media_id
        # The super-resolution result. This is returned when the job status is FINISHED, and is null in other states.
        self.result = result
        # Provided when the job fails. A value of true indicates that the job can be resubmitted. A new ClientToken must be used to re-execute the job.
        self.retryable = retryable
        # The business status of the job. FINISHED indicates success, and FAILED indicates failure. A successful query does not mean that the job is successful. Valid values: CREATED, EXECUTING, FINISHED, and FAILED.
        # 
        # This parameter is required.
        self.status = status
        # The actual effective enhancement strength. This value is null for standard. If not specified for pro, the value is mid.
        self.strength = strength
        # The actual effective pixel count of the short side of the output.
        # 
        # This parameter is required.
        self.target_resolution = target_resolution
        # The custom JSON string saved during submission. This value is null if not provided.
        self.user_data = user_data

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algo_type is not None:
            result['AlgoType'] = self.algo_type

        if self.current_step is not None:
            result['CurrentStep'] = self.current_step

        if self.display_error_message is not None:
            result['DisplayErrorMessage'] = self.display_error_message

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.gmt_create_time is not None:
            result['GmtCreateTime'] = self.gmt_create_time

        if self.gmt_modified_time is not None:
            result['GmtModifiedTime'] = self.gmt_modified_time

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.result is not None:
            result['Result'] = self.result.to_map()

        if self.retryable is not None:
            result['Retryable'] = self.retryable

        if self.status is not None:
            result['Status'] = self.status

        if self.strength is not None:
            result['Strength'] = self.strength

        if self.target_resolution is not None:
            result['TargetResolution'] = self.target_resolution

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlgoType') is not None:
            self.algo_type = m.get('AlgoType')

        if m.get('CurrentStep') is not None:
            self.current_step = m.get('CurrentStep')

        if m.get('DisplayErrorMessage') is not None:
            self.display_error_message = m.get('DisplayErrorMessage')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('GmtCreateTime') is not None:
            self.gmt_create_time = m.get('GmtCreateTime')

        if m.get('GmtModifiedTime') is not None:
            self.gmt_modified_time = m.get('GmtModifiedTime')

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('Result') is not None:
            temp_model = main_models.GetVideoSuperResolutionJobResponseBodyJobResult()
            self.result = temp_model.from_map(m.get('Result'))

        if m.get('Retryable') is not None:
            self.retryable = m.get('Retryable')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Strength') is not None:
            self.strength = m.get('Strength')

        if m.get('TargetResolution') is not None:
            self.target_resolution = m.get('TargetResolution')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class GetVideoSuperResolutionJobResponseBodyJobResult(DaraModel):
    def __init__(
        self,
        media_id: str = None,
        media_url: str = None,
    ):
        # The new media asset ID of the output video. This is saved as a persistent identifier for the output.
        # 
        # This parameter is required.
        self.media_id = media_id
        # The temporary playback or download URL of the super-resolved video. This field can be null if the URL is temporarily unavailable. You can query it later by MediaId.
        self.media_url = media_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.media_url is not None:
            result['MediaUrl'] = self.media_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('MediaUrl') is not None:
            self.media_url = m.get('MediaUrl')

        return self

