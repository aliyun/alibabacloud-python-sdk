# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_qwencreate20261120 import models as main_models
from darabonba.model import DaraModel

class GetGenerationTaskResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetGenerationTaskResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The result code of the request. A value of OK indicates that the call is successful, and the task progress is subject to data.taskStatus. If the call fails, the corresponding error code is returned.
        self.code = code
        # The current status and time information of the queried task. If the task is successful, this field also contains the list of generation results. If the call fails, the value is null.
        self.data = data
        # The result description of the API call. The value is SUCCESS if the call is successful, or the cause of the failure if the call fails.
        self.message = message
        # The request ID of the API call. Provide this value when you troubleshoot call issues. To query the task progress, use data.taskId.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.GetGenerationTaskResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetGenerationTaskResponseBodyData(DaraModel):
    def __init__(
        self,
        code: str = None,
        end_time: str = None,
        message: str = None,
        results: List[main_models.GetGenerationTaskResponseBodyDataResults] = None,
        submit_time: str = None,
        task_id: str = None,
        task_status: str = None,
        task_type: str = None,
        usage: main_models.GetGenerationTaskResponseBodyDataUsage = None,
    ):
        # The error code returned when the task execution fails. This code is used to locate the cause of the task failure. The top-level code field indicates the result of the API call. For the task status, see data.taskStatus.
        self.code = code
        # The time when the task ended. The time is in ISO 8601 format with the UTC+8 offset. This field is omitted if the task has not ended.
        self.end_time = end_time
        # The cause description returned when the task execution fails. You can use this description together with data.code for troubleshooting. The top-level message field describes the result of the API call.
        self.message = message
        # The list of generation results. This field is returned only when taskStatus is SUCCEEDED. Each item contains the URL of a generated video.
        self.results = results
        # The time when the task was submitted. The time is in ISO 8601 format with the UTC+8 offset, such as 2026-11-19T00:00:00+08:00.
        self.submit_time = submit_time
        # The ID of the task corresponding to this query. This value corresponds to the data.taskId returned by the create operation.
        self.task_id = task_id
        # The status of the task. Valid values: PENDING: The task is waiting to be processed. RUNNING: The task is being processed. SUCCEEDED: The task is successful. FAILED: The task failed. CANCELED: The task is canceled.
        self.task_status = task_status
        # The type of the task. A value of VIDEO_GENERATION indicates video generation, and a value of VIRAL_REPLICA indicates viral video replication.
        self.task_type = task_type
        # The usage information returned after a video is generated or a viral video is successfully replicated. Durations are rounded to two decimal places, and fields that cannot be retrieved are omitted.
        self.usage = usage

    def validate(self):
        if self.results:
            for v1 in self.results:
                 if v1:
                    v1.validate()
        if self.usage:
            self.usage.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.message is not None:
            result['message'] = self.message

        result['results'] = []
        if self.results is not None:
            for k1 in self.results:
                result['results'].append(k1.to_map() if k1 else None)

        if self.submit_time is not None:
            result['submitTime'] = self.submit_time

        if self.task_id is not None:
            result['taskId'] = self.task_id

        if self.task_status is not None:
            result['taskStatus'] = self.task_status

        if self.task_type is not None:
            result['taskType'] = self.task_type

        if self.usage is not None:
            result['usage'] = self.usage.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('message') is not None:
            self.message = m.get('message')

        self.results = []
        if m.get('results') is not None:
            for k1 in m.get('results'):
                temp_model = main_models.GetGenerationTaskResponseBodyDataResults()
                self.results.append(temp_model.from_map(k1))

        if m.get('submitTime') is not None:
            self.submit_time = m.get('submitTime')

        if m.get('taskId') is not None:
            self.task_id = m.get('taskId')

        if m.get('taskStatus') is not None:
            self.task_status = m.get('taskStatus')

        if m.get('taskType') is not None:
            self.task_type = m.get('taskType')

        if m.get('usage') is not None:
            temp_model = main_models.GetGenerationTaskResponseBodyDataUsage()
            self.usage = temp_model.from_map(m.get('usage'))

        return self

class GetGenerationTaskResponseBodyDataUsage(DaraModel):
    def __init__(
        self,
        duration: float = None,
        input_video_duration: float = None,
        output_video_duration: float = None,
        ratio: str = None,
        sr: int = None,
        video_count: int = None,
    ):
        # The sum of the input video duration and the output video duration, in seconds.
        self.duration = duration
        # The total duration of the input videos, in seconds. For viral video replication, only the main video is counted.
        self.input_video_duration = input_video_duration
        # The total duration of the actually generated videos, in seconds.
        self.output_video_duration = output_video_duration
        # The aspect ratio of the output video.
        self.ratio = ratio
        # The output resolution tier. For example, 720 indicates 720p.
        self.sr = sr
        # The number of generated videos.
        self.video_count = video_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.duration is not None:
            result['duration'] = self.duration

        if self.input_video_duration is not None:
            result['inputVideoDuration'] = self.input_video_duration

        if self.output_video_duration is not None:
            result['outputVideoDuration'] = self.output_video_duration

        if self.ratio is not None:
            result['ratio'] = self.ratio

        if self.sr is not None:
            result['sr'] = self.sr

        if self.video_count is not None:
            result['videoCount'] = self.video_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('duration') is not None:
            self.duration = m.get('duration')

        if m.get('inputVideoDuration') is not None:
            self.input_video_duration = m.get('inputVideoDuration')

        if m.get('outputVideoDuration') is not None:
            self.output_video_duration = m.get('outputVideoDuration')

        if m.get('ratio') is not None:
            self.ratio = m.get('ratio')

        if m.get('sr') is not None:
            self.sr = m.get('sr')

        if m.get('videoCount') is not None:
            self.video_count = m.get('videoCount')

        return self

class GetGenerationTaskResponseBodyDataResults(DaraModel):
    def __init__(
        self,
        last_frame_url: str = None,
        output_format: str = None,
        url: str = None,
    ):
        # The URL of the last frame image of the generated video. This field is returned when returnLastFrame is set to true and the last frame is successfully generated.
        self.last_frame_url = last_frame_url
        # The file format of the generated video. Valid values: mp4 and mov.
        self.output_format = output_format
        # The URL of the generated video. You can use this URL to obtain the video file generated by the task.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.last_frame_url is not None:
            result['lastFrameUrl'] = self.last_frame_url

        if self.output_format is not None:
            result['outputFormat'] = self.output_format

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('lastFrameUrl') is not None:
            self.last_frame_url = m.get('lastFrameUrl')

        if m.get('outputFormat') is not None:
            self.output_format = m.get('outputFormat')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

