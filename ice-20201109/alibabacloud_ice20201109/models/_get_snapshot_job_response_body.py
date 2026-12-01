# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class GetSnapshotJobResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        snapshot_job: main_models.GetSnapshotJobResponseBodySnapshotJob = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The snapshot job information.
        self.snapshot_job = snapshot_job

    def validate(self):
        if self.snapshot_job:
            self.snapshot_job.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.snapshot_job is not None:
            result['SnapshotJob'] = self.snapshot_job.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SnapshotJob') is not None:
            temp_model = main_models.GetSnapshotJobResponseBodySnapshotJob()
            self.snapshot_job = temp_model.from_map(m.get('SnapshotJob'))

        return self

class GetSnapshotJobResponseBodySnapshotJob(DaraModel):
    def __init__(
        self,
        async_: bool = None,
        code: str = None,
        count: int = None,
        create_time: str = None,
        finish_time: str = None,
        input: main_models.GetSnapshotJobResponseBodySnapshotJobInput = None,
        job_id: str = None,
        message: str = None,
        modified_time: str = None,
        name: str = None,
        output: main_models.GetSnapshotJobResponseBodySnapshotJobOutput = None,
        pipeline_id: str = None,
        status: str = None,
        submit_time: str = None,
        template_config: str = None,
        template_id: str = None,
        trigger_source: str = None,
        type: str = None,
        user_data: str = None,
    ):
        # Specifies whether to capture snapshots asynchronously. Default value: true.
        self.async_ = async_
        # The error code.
        self.code = code
        # The number of snapshots.
        self.count = count
        # The creation time. The time follows the ISO 8601 standard in UTC (ending with Z).
        self.create_time = create_time
        # The time when the job was completed. The time follows the ISO 8601 standard in UTC (ending with Z).
        self.finish_time = finish_time
        # The job input.
        self.input = input
        # The job ID.
        self.job_id = job_id
        # The error message.
        self.message = message
        # The last modification time. The time follows the ISO 8601 standard in UTC (ending with Z).
        self.modified_time = modified_time
        # The job name.
        self.name = name
        # The job output.
        self.output = output
        # The pipeline ID.
        self.pipeline_id = pipeline_id
        # The job status.
        self.status = status
        # The time when the job was submitted. The time follows the ISO 8601 standard in UTC (ending with Z).
        self.submit_time = submit_time
        # The snapshot template configuration.
        self.template_config = template_config
        # The template ID.
        self.template_id = template_id
        # The trigger source of the request.
        self.trigger_source = trigger_source
        # The snapshot type.
        self.type = type
        # The custom user data.
        self.user_data = user_data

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

        if self.code is not None:
            result['Code'] = self.code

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

        if self.message is not None:
            result['Message'] = self.message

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

        if self.template_config is not None:
            result['TemplateConfig'] = self.template_config

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.trigger_source is not None:
            result['TriggerSource'] = self.trigger_source

        if self.type is not None:
            result['Type'] = self.type

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Async') is not None:
            self.async_ = m.get('Async')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('FinishTime') is not None:
            self.finish_time = m.get('FinishTime')

        if m.get('Input') is not None:
            temp_model = main_models.GetSnapshotJobResponseBodySnapshotJobInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('JobId') is not None:
            self.job_id = m.get('JobId')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('ModifiedTime') is not None:
            self.modified_time = m.get('ModifiedTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Output') is not None:
            temp_model = main_models.GetSnapshotJobResponseBodySnapshotJobOutput()
            self.output = temp_model.from_map(m.get('Output'))

        if m.get('PipelineId') is not None:
            self.pipeline_id = m.get('PipelineId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubmitTime') is not None:
            self.submit_time = m.get('SubmitTime')

        if m.get('TemplateConfig') is not None:
            self.template_config = m.get('TemplateConfig')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TriggerSource') is not None:
            self.trigger_source = m.get('TriggerSource')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class GetSnapshotJobResponseBodySnapshotJobOutput(DaraModel):
    def __init__(
        self,
        media: str = None,
        oss_file: main_models.GetSnapshotJobResponseBodySnapshotJobOutputOssFile = None,
        type: str = None,
    ):
        # The output media. If Type is set to OSS, enter the OSS object URL. If Type is set to Media, enter the media asset ID.
        # The OSS object URL must be in one of the following formats:
        # - oss://bucket/object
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
        # The OSS triplet.
        self.oss_file = oss_file
        # The output type. Valid values:
        # - OSS: the URL of an OSS object.
        # - Media: the media asset ID.
        self.type = type

    def validate(self):
        if self.oss_file:
            self.oss_file.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media is not None:
            result['Media'] = self.media

        if self.oss_file is not None:
            result['OssFile'] = self.oss_file.to_map()

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Media') is not None:
            self.media = m.get('Media')

        if m.get('OssFile') is not None:
            temp_model = main_models.GetSnapshotJobResponseBodySnapshotJobOutputOssFile()
            self.oss_file = temp_model.from_map(m.get('OssFile'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetSnapshotJobResponseBodySnapshotJobOutputOssFile(DaraModel):
    def __init__(
        self,
        bucket: str = None,
        location: str = None,
        object: str = None,
    ):
        # OSS Bucket
        self.bucket = bucket
        # OSS Location
        self.location = location
        # OSS Object
        self.object = object

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket is not None:
            result['Bucket'] = self.bucket

        if self.location is not None:
            result['Location'] = self.location

        if self.object is not None:
            result['Object'] = self.object

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bucket') is not None:
            self.bucket = m.get('Bucket')

        if m.get('Location') is not None:
            self.location = m.get('Location')

        if m.get('Object') is not None:
            self.object = m.get('Object')

        return self

class GetSnapshotJobResponseBodySnapshotJobInput(DaraModel):
    def __init__(
        self,
        media: str = None,
        oss_file: main_models.GetSnapshotJobResponseBodySnapshotJobInputOssFile = None,
        type: str = None,
    ):
        # The input media. If Type is set to OSS, enter the OSS object URL. If Type is set to Media, enter the media asset ID.
        # The OSS object URL must be in one of the following formats:
        # - oss://bucket/object
        # - http(s)://bucket.oss-[RegionId].aliyuncs.com/object
        # In the URLs, bucket is the name of the OSS bucket that resides in the same region as the current project, and object is the file path.
        self.media = media
        # The OSS triplet.
        self.oss_file = oss_file
        # The input type. Valid values:
        # - OSS: the URL of an OSS object.
        # - Media: the media asset ID.
        self.type = type

    def validate(self):
        if self.oss_file:
            self.oss_file.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media is not None:
            result['Media'] = self.media

        if self.oss_file is not None:
            result['OssFile'] = self.oss_file.to_map()

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Media') is not None:
            self.media = m.get('Media')

        if m.get('OssFile') is not None:
            temp_model = main_models.GetSnapshotJobResponseBodySnapshotJobInputOssFile()
            self.oss_file = temp_model.from_map(m.get('OssFile'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetSnapshotJobResponseBodySnapshotJobInputOssFile(DaraModel):
    def __init__(
        self,
        bucket: str = None,
        location: str = None,
        object: str = None,
    ):
        # OSS Bucket
        self.bucket = bucket
        # OSS Location
        self.location = location
        # OSS Object
        self.object = object

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket is not None:
            result['Bucket'] = self.bucket

        if self.location is not None:
            result['Location'] = self.location

        if self.object is not None:
            result['Object'] = self.object

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bucket') is not None:
            self.bucket = m.get('Bucket')

        if m.get('Location') is not None:
            self.location = m.get('Location')

        if m.get('Object') is not None:
            self.object = m.get('Object')

        return self

