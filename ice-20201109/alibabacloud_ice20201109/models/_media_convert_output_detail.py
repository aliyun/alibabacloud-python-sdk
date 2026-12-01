# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class MediaConvertOutputDetail(DaraModel):
    def __init__(
        self,
        code: str = None,
        create_time: str = None,
        finish_time: str = None,
        message: str = None,
        name: str = None,
        result: main_models.MediaConvertOutputDetailResult = None,
        status: str = None,
        task_id: str = None,
    ):
        # The error code for a transcoding failure.
        self.code = code
        # The time when the output was created. The time is displayed in the <i>yyyy-MM-dd</i>T<i>HH:mm:ss</i>Z format (UTC).
        self.create_time = create_time
        # The time when the output was completed. The time is displayed in the <i>yyyy-MM-dd</i>T<i>HH:mm:ss</i>Z format (UTC).
        self.finish_time = finish_time
        # The detailed cause of the transcoding failure.
        self.message = message
        # The name of the transcoding output.
        self.name = name
        # The details of the output result.
        self.result = result
        # The task status. Valid values:
        # - Init: Initialized.
        # - Scheduled: Scheduled.
        # - Success: Succeeded.
        # - Failed: Failed.
        # - Skipped: Skipped.
        self.status = status
        # The ID of the transcoding output task.
        self.task_id = task_id

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.finish_time is not None:
            result['FinishTime'] = self.finish_time

        if self.message is not None:
            result['Message'] = self.message

        if self.name is not None:
            result['Name'] = self.name

        if self.result is not None:
            result['Result'] = self.result.to_map()

        if self.status is not None:
            result['Status'] = self.status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('FinishTime') is not None:
            self.finish_time = m.get('FinishTime')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Result') is not None:
            temp_model = main_models.MediaConvertOutputDetailResult()
            self.result = temp_model.from_map(m.get('Result'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

class MediaConvertOutputDetailResult(DaraModel):
    def __init__(
        self,
        out_file_meta: main_models.MediaConvertOutputDetailFileMeta = None,
        output_file: main_models.MediaConvertOutputDetailResultOutputFile = None,
    ):
        # The metadata of the audio and video streams.
        self.out_file_meta = out_file_meta
        # The details of the output file.
        self.output_file = output_file

    def validate(self):
        if self.out_file_meta:
            self.out_file_meta.validate()
        if self.output_file:
            self.output_file.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.out_file_meta is not None:
            result['OutFileMeta'] = self.out_file_meta.to_map()

        if self.output_file is not None:
            result['OutputFile'] = self.output_file.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OutFileMeta') is not None:
            temp_model = main_models.MediaConvertOutputDetailFileMeta()
            self.out_file_meta = temp_model.from_map(m.get('OutFileMeta'))

        if m.get('OutputFile') is not None:
            temp_model = main_models.MediaConvertOutputDetailResultOutputFile()
            self.output_file = temp_model.from_map(m.get('OutputFile'))

        return self

class MediaConvertOutputDetailResultOutputFile(DaraModel):
    def __init__(
        self,
        media: str = None,
        type: str = None,
        url: str = None,
    ):
        # The media value.
        # 
        # - When Type is set to OSS, the URL supports the OSS and HTTP protocols.
        # - When Type is set to Media, the value is the media asset ID.
        self.media = media
        # The media object type. Valid values:
        # - OSS: OSS file.
        # - Media: Media asset ID.
        self.type = type
        # The actual file URL when Type is set to Media.
        self.url = url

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

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Media') is not None:
            self.media = m.get('Media')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

