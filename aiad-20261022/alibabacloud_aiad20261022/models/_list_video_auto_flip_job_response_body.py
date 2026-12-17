# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aiad20261022 import models as main_models
from darabonba.model import DaraModel

class ListVideoAutoFlipJobResponseBody(DaraModel):
    def __init__(
        self,
        jobs: List[main_models.ListVideoAutoFlipJobResponseBodyJobs] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        success: bool = None,
        total: int = None,
    ):
        # The tasks on the current page, sorted in descending order of creation time. If no data is found, an empty array is returned.
        # 
        # This parameter is required.
        self.jobs = jobs
        # The current page number. Pages start from 1.
        # 
        # This parameter is required.
        self.page_number = page_number
        # The number of entries returned per page.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The ID of the request.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Indicates whether the request is successful. A value of true indicates success.
        # 
        # This parameter is required.
        self.success = success
        # The total number of tasks that match the query conditions.
        # 
        # This parameter is required.
        self.total = total

    def validate(self):
        if self.jobs:
            for v1 in self.jobs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Jobs'] = []
        if self.jobs is not None:
            for k1 in self.jobs:
                result['Jobs'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.jobs = []
        if m.get('Jobs') is not None:
            for k1 in m.get('Jobs'):
                temp_model = main_models.ListVideoAutoFlipJobResponseBodyJobs()
                self.jobs.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class ListVideoAutoFlipJobResponseBodyJobs(DaraModel):
    def __init__(
        self,
        current_step: str = None,
        display_error_message: str = None,
        error_code: str = None,
        error_message: str = None,
        gmt_create_time: str = None,
        gmt_modified_time: str = None,
        job_id: str = None,
        media_id: str = None,
        output_height: int = None,
        output_width: int = None,
        result: main_models.ListVideoAutoFlipJobResponseBodyJobsResult = None,
        retryable: bool = None,
        status: str = None,
        user_data: str = None,
    ):
        # The current task step of the node.
        # 
        # This parameter is required.
        self.current_step = current_step
        # The error message that can be displayed to users. This parameter has a value only when the task status is FAILED. The language is determined by the YikeLang parameter in the current query.
        self.display_error_message = display_error_message
        # The error code returned when the task fails.
        self.error_code = error_code
        # The common English description of the task failure. This parameter has a value only when the task status is FAILED.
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
        # The business ID of the task, which is returned by the submit operation.
        # 
        # This parameter is required.
        self.job_id = job_id
        # The media asset ID of the source video when the task is submitted.
        # 
        # This parameter is required.
        self.media_id = media_id
        # The height of the output video, in pixels. This parameter is required and must be a positive integer. No default value is provided. The value is not limited to portrait mode or a 9:16 aspect ratio.
        # 
        # This parameter is required.
        self.output_height = output_height
        # The width of the output video, in pixels. This parameter is required and must be a positive integer. No default value is provided.
        # 
        # This parameter is required.
        self.output_width = output_width
        # The task result. This parameter has a value only when Status is FINISHED. Otherwise, the value is null.
        self.result = result
        # Indicates whether the task can be retried. This parameter is provided when the task fails. A value of true indicates that the task can be resubmitted. To re-execute the task, you must use a new ClientToken.
        self.retryable = retryable
        # The business status of the task. A value of FINISHED indicates success, and a value of FAILED indicates failure. A successful query does not mean that the task is successful. Valid values: CREATED, EXECUTING, FINISHED, and FAILED.
        # 
        # This parameter is required.
        self.status = status
        # The custom JSON string saved when the task is submitted. If this parameter is not specified, the value is null.
        self.user_data = user_data

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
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

        if self.output_height is not None:
            result['OutputHeight'] = self.output_height

        if self.output_width is not None:
            result['OutputWidth'] = self.output_width

        if self.result is not None:
            result['Result'] = self.result.to_map()

        if self.retryable is not None:
            result['Retryable'] = self.retryable

        if self.status is not None:
            result['Status'] = self.status

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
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

        if m.get('OutputHeight') is not None:
            self.output_height = m.get('OutputHeight')

        if m.get('OutputWidth') is not None:
            self.output_width = m.get('OutputWidth')

        if m.get('Result') is not None:
            temp_model = main_models.ListVideoAutoFlipJobResponseBodyJobsResult()
            self.result = temp_model.from_map(m.get('Result'))

        if m.get('Retryable') is not None:
            self.retryable = m.get('Retryable')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class ListVideoAutoFlipJobResponseBodyJobsResult(DaraModel):
    def __init__(
        self,
        media_id: str = None,
        media_url: str = None,
    ):
        # The new media asset ID of the output video. This ID is saved as a persistent identifier for the output.
        # 
        # This parameter is required.
        self.media_id = media_id
        # The temporary playback or download URL of the output. If the media asset is temporarily unavailable, you can query it later by using MediaId.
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

