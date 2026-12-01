# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class ListSnapshotJobsResponseBody(DaraModel):
    def __init__(
        self,
        jobs: List[main_models.ListSnapshotJobsResponseBodyJobs] = None,
        next_page_token: str = None,
        request_id: str = None,
    ):
        # The list of jobs.
        self.jobs = jobs
        # The pagination token for querying the next page.
        self.next_page_token = next_page_token
        # The request ID.
        self.request_id = request_id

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

        if self.next_page_token is not None:
            result['NextPageToken'] = self.next_page_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.jobs = []
        if m.get('Jobs') is not None:
            for k1 in m.get('Jobs'):
                temp_model = main_models.ListSnapshotJobsResponseBodyJobs()
                self.jobs.append(temp_model.from_map(k1))

        if m.get('NextPageToken') is not None:
            self.next_page_token = m.get('NextPageToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListSnapshotJobsResponseBodyJobs(DaraModel):
    def __init__(
        self,
        async_: bool = None,
        count: int = None,
        create_time: str = None,
        finish_time: str = None,
        input: main_models.ListSnapshotJobsResponseBodyJobsInput = None,
        job_id: str = None,
        modified_time: str = None,
        name: str = None,
        output: main_models.ListSnapshotJobsResponseBodyJobsOutput = None,
        pipeline_id: str = None,
        status: str = None,
        submit_time: str = None,
        template_id: str = None,
        trigger_source: str = None,
        type: str = None,
    ):
        # Specifies whether to capture snapshots asynchronously.
        self.async_ = async_
        # The number of snapshots.
        self.count = count
        # The creation time. The time is in ISO 8601 format and uses UTC (ending with Z).
        self.create_time = create_time
        # The time when the job was completed. The time is in ISO 8601 format and uses UTC (ending with Z).
        self.finish_time = finish_time
        # The job input.
        self.input = input
        # The job ID.
        self.job_id = job_id
        # The last modification time. The time is in ISO 8601 format and uses UTC (ending with Z).
        self.modified_time = modified_time
        # The job name.
        self.name = name
        # The job output.
        self.output = output
        # The pipeline ID.
        self.pipeline_id = pipeline_id
        # The job status.
        # 
        # - **Success**: Success.
        # 
        # - **Fail**: Failed.
        # 
        # - **Init**: Submitted.
        self.status = status
        # The time when the job was submitted. The time is in ISO 8601 format and uses UTC (ending with Z).
        self.submit_time = submit_time
        # The template ID.
        self.template_id = template_id
        # The trigger source of the request.
        self.trigger_source = trigger_source
        # The job type.
        self.type = type

    def validate(self):
        if self.input:
            self.input.validate()
        if self.output:
            self.output.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.async_ is not None:
            result['Async'] = self.async_

        if self.count is not None:
            result['Count'] = self.count

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.finish_time is not None:
            result['FinishTime'] = self.finish_time

        if self.input is not None:
            result['Input'] = self.input.to_map()

        if self.job_id is not None:
            result['JobId'] = self.job_id

        if self.modified_time is not None:
            result['ModifiedTime'] = self.modified_time

        if self.name is not None:
            result['Name'] = self.name

        if self.output is not None:
            result['Output'] = self.output.to_map()

        if self.pipeline_id is not None:
            result['PipelineId'] = self.pipeline_id

        if self.status is not None:
            result['Status'] = self.status

        if self.submit_time is not None:
            result['SubmitTime'] = self.submit_time

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.trigger_source is not None:
            result['TriggerSource'] = self.trigger_source

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Async') is not None:
            self.async_ = m.get('Async')

        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('FinishTime') is not None:
            self.finish_time = m.get('FinishTime')

        if m.get('Input') is not None:
            temp_model = main_models.ListSnapshotJobsResponseBodyJobsInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('ModifiedTime') is not None:
            self.modified_time = m.get('ModifiedTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Output') is not None:
            temp_model = main_models.ListSnapshotJobsResponseBodyJobsOutput()
            self.output = temp_model.from_map(m.get('Output'))

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubmitTime') is not None:
            self.submit_time = m.get('SubmitTime')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TriggerSource') is not None:
            self.trigger_source = m.get('TriggerSource')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class ListSnapshotJobsResponseBodyJobsOutput(DaraModel):
    def __init__(
        self,
        media: str = None,
        type: str = None,
    ):
        # The output media. If Type is set to OSS, enter the OSS URL. If Type is set to Media, enter the media asset ID.
        # The OSS URL must follow these rules:
        # 
        # - OSS://bucket/object
        # 
        # - http(s)://bucket.oss-[RegionId].aliyuncs.com/object
        # 
        # In the URLs, bucket is the name of the OSS bucket that resides in the same region as the current project, and object is the file path.
        # 
        # - When capturing multiple static snapshots, the object must contain the "{Count}" placeholder.
        # 
        # - When capturing sprite snapshots, the object must contain the "{TileCount}" placeholder.
        # 
        # - For WebVTT snapshots, the object extension must be ".vtt".
        self.media = media
        # The output type. Valid values:
        # 1. OSS: URL of an OSS object
        # 2. Media: media asset ID
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media is not None:
            result['Media'] = self.media

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Media') is not None:
            self.media = m.get('Media')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class ListSnapshotJobsResponseBodyJobsInput(DaraModel):
    def __init__(
        self,
        media: str = None,
        type: str = None,
    ):
        # The input media. If Type is set to OSS, enter the OSS URL. If Type is set to Media, enter the media asset ID.
        # The OSS URL must follow these rules:
        # 
        # - OSS://bucket/object
        # 
        # - http(s)://bucket.oss-[RegionId].aliyuncs.com/object
        # 
        # In the URLs, bucket is the name of the OSS bucket that resides in the same region as the current project, and object is the file path.
        self.media = media
        # The input type. Valid values:
        # 1. OSS: URL of an OSS object
        # 2. Media: media asset ID
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media is not None:
            result['Media'] = self.media

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Media') is not None:
            self.media = m.get('Media')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

