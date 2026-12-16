# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitVideoEnhanceJobRequest(DaraModel):
    def __init__(
        self,
        height: int = None,
        input: str = None,
        job_params: str = None,
        model: str = None,
        name: str = None,
        output: str = None,
        target_short_edge: int = None,
        user_data: str = None,
        width: int = None,
    ):
        # The height of the output resolution in pixels. Valid values: 240 to 1920. This parameter must be used together with Width and cannot be specified together with TargetShortEdge.
        self.height = height
        # The input video configuration. The value is a JSON string that contains the following fields:
        # - Type: the input type. Valid values: `OSS` (an OSS storage path) and `Media` (a media asset ID).
        # - Media: the OSS path or media asset ID.
        # 
        # This parameter is required.
        self.input = input
        # The job parameters. The value is a JSON string that contains the following fields:
        # - OutputFormat: the output format. Valid values: `mp4` and `mov`.
        # - EncodeParams: the encoding parameters. This is an object that contains the following fields: Codec (the codec, valid values: `H264` and `H265`) and Bitrate (the target bitrate in Mbit/s, valid values: 1 to 100).
        self.job_params = job_params
        # The enhancement model. Set the value to `WonderVSR-Pro`, which is the proprietary generative enhancement model of Wanjing Yike.
        self.model = model
        # The name of the task.
        self.name = name
        # The output configuration. The value is a JSON string that contains the following fields:
        # - Type: the output type, which specifies the storage destination for the generated result. Valid values: `Auto` (automatically registers the result as a media asset in Wanjing Yike) and `OSS` (a custom Alibaba Cloud OSS path).
        # - Media: the OSS path. This field is required when Type is set to `OSS`.
        # 
        # This parameter is required.
        self.output = output
        # The target short edge of the resolution. Valid values: `720` and `1080`.
        # > This parameter is required if Width and Height are not specified. In this case, the system automatically calculates the output Width and Height based on the aspect ratio of the input video.
        self.target_short_edge = target_short_edge
        # The custom user data. The value is a JSON string that is returned as-is in the callback result.
        # The system reserves the NotifyAddress field, which specifies the callback URL. The system sends a callback request to this URL after the task is completed.
        self.user_data = user_data
        # The width of the output resolution in pixels. Valid values: 240 to 1920. This parameter must be used together with Height and cannot be specified together with TargetShortEdge.
        self.width = width

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.height is not None:
            result['Height'] = self.height

        if self.input is not None:
            result['Input'] = self.input

        if self.job_params is not None:
            result['JobParams'] = self.job_params

        if self.model is not None:
            result['Model'] = self.model

        if self.name is not None:
            result['Name'] = self.name

        if self.output is not None:
            result['Output'] = self.output

        if self.target_short_edge is not None:
            result['TargetShortEdge'] = self.target_short_edge

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.width is not None:
            result['Width'] = self.width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Height') is not None:
            self.height = m.get('Height')

        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('JobParams') is not None:
            self.job_params = m.get('JobParams')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Output') is not None:
            self.output = m.get('Output')

        if m.get('TargetShortEdge') is not None:
            self.target_short_edge = m.get('TargetShortEdge')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('Width') is not None:
            self.width = m.get('Width')

        return self

