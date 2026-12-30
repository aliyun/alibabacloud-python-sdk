# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_realtranslationagent20260622 import models as main_models
from darabonba.model import DaraModel

class GetTranslatedFileUrlResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetTranslatedFileUrlResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The return code.
        self.code = code
        # The business data.
        self.data = data
        # The return message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetTranslatedFileUrlResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetTranslatedFileUrlResponseBodyData(DaraModel):
    def __init__(
        self,
        download_url: str = None,
        expire_time: int = None,
        file_name: str = None,
        subtitle_ass_file_name: str = None,
        subtitle_ass_url: str = None,
        subtitle_srt_file_name: str = None,
        subtitle_srt_url: str = None,
        top_up_required: bool = None,
    ):
        # The file download URL.
        self.download_url = download_url
        # The expiration time. Unit: milliseconds.
        self.expire_time = expire_time
        # The name of the file.
        self.file_name = file_name
        # The ASS file name.
        self.subtitle_ass_file_name = subtitle_ass_file_name
        # The ASS download URL.
        self.subtitle_ass_url = subtitle_ass_url
        # The SRT file name.
        self.subtitle_srt_file_name = subtitle_srt_file_name
        # The SRT download URL.
        self.subtitle_srt_url = subtitle_srt_url
        # Indicates whether credits need to be topped up. A value of true indicates that the balance is insufficient during freezing. A value of false indicates that the download URL of the translated file is successfully obtained.
        self.top_up_required = top_up_required

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.download_url is not None:
            result['DownloadUrl'] = self.download_url

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.file_name is not None:
            result['FileName'] = self.file_name

        if self.subtitle_ass_file_name is not None:
            result['SubtitleAssFileName'] = self.subtitle_ass_file_name

        if self.subtitle_ass_url is not None:
            result['SubtitleAssUrl'] = self.subtitle_ass_url

        if self.subtitle_srt_file_name is not None:
            result['SubtitleSrtFileName'] = self.subtitle_srt_file_name

        if self.subtitle_srt_url is not None:
            result['SubtitleSrtUrl'] = self.subtitle_srt_url

        if self.top_up_required is not None:
            result['TopUpRequired'] = self.top_up_required

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DownloadUrl') is not None:
            self.download_url = m.get('DownloadUrl')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('FileName') is not None:
            self.file_name = m.get('FileName')

        if m.get('SubtitleAssFileName') is not None:
            self.subtitle_ass_file_name = m.get('SubtitleAssFileName')

        if m.get('SubtitleAssUrl') is not None:
            self.subtitle_ass_url = m.get('SubtitleAssUrl')

        if m.get('SubtitleSrtFileName') is not None:
            self.subtitle_srt_file_name = m.get('SubtitleSrtFileName')

        if m.get('SubtitleSrtUrl') is not None:
            self.subtitle_srt_url = m.get('SubtitleSrtUrl')

        if m.get('TopUpRequired') is not None:
            self.top_up_required = m.get('TopUpRequired')

        return self

