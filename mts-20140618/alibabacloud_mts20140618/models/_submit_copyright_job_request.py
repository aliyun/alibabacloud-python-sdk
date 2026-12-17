# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitCopyrightJobRequest(DaraModel):
    def __init__(
        self,
        call_back: str = None,
        description: str = None,
        input: str = None,
        level: int = None,
        message: str = None,
        output: str = None,
        params: str = None,
        start_time: int = None,
        total_time: int = None,
        url: str = None,
        user_data: str = None,
    ):
        # The callback URL for the node result. Currently, only HTTP URLs are supported.
        self.call_back = call_back
        # The description of the watermark information.
        self.description = description
        # The OSS URL of the media file to which you want to add a watermark. Currently, only video files are supported. The value is a JSON object. For more information, see [Input details](https://help.aliyun.com/document_detail/29253.html).
        # 
        # > - The region of the OSS bucket must be the same as the region where MPS is deployed.
        #   
        # - Bucket: the name of the OSS bucket for the input file.
        # - Location: the region where OSS is deployed. The region must be the same as the region where MPS is deployed.
        # - Object: the OSS object to be processed.
        self.input = input
        # The watermark level, which indicates the embedding channel. Valid values: 0 (u channel), 1 (uv channel), and 2 (yuv channel).
        self.level = level
        # The watermark information to be added.
        # 
        # This parameter is required.
        self.message = message
        # The OSS URL for the output file. The value is a JSON object.
        # 
        # > - The region of the OSS bucket must be the same as the region where MPS is deployed.
        # 
        # This parameter is required.
        self.output = output
        # The parameters for the watermark job. The value is a JSON string. The following parameters are supported:
        # 
        # - algoType: the algorithm type. Default value: v1.
        #   - v1: long video copyright watermark. Only videos longer than 3 minutes are supported.
        #   - v2: short video copyright watermark.
        self.params = params
        # The start time of watermark embedding, in seconds. If you do not specify this parameter, the default value is 0.
        self.start_time = start_time
        # The total duration of watermark embedding, in seconds. If you do not specify this parameter, the default value is the duration of the video.
        self.total_time = total_time
        # The video URL that supports public network access. If you specify this parameter, it is preferentially used as the node input. Otherwise, the Input parameter is used.
        self.url = url
        # The custom user data. The maximum length is 1,024 bytes.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.call_back is not None:
            result['CallBack'] = self.call_back

        if self.description is not None:
            result['Description'] = self.description

        if self.input is not None:
            result['Input'] = self.input

        if self.level is not None:
            result['Level'] = self.level

        if self.message is not None:
            result['Message'] = self.message

        if self.output is not None:
            result['Output'] = self.output

        if self.params is not None:
            result['Params'] = self.params

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.total_time is not None:
            result['TotalTime'] = self.total_time

        if self.url is not None:
            result['Url'] = self.url

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallBack') is not None:
            self.call_back = m.get('CallBack')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Output') is not None:
            self.output = m.get('Output')

        if m.get('Params') is not None:
            self.params = m.get('Params')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TotalTime') is not None:
            self.total_time = m.get('TotalTime')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

