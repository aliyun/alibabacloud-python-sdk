# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class SubmitCopyrightExtractJobRequest(DaraModel):
    def __init__(
        self,
        input: main_models.SubmitCopyrightExtractJobRequestInput = None,
        params: str = None,
        user_data: str = None,
    ):
        # The video file from which the watermark is to be extracted.
        # 
        # > - The region of the OSS file or media asset must be the same as the region of the current IMS instance.
        # 
        # This parameter is required.
        self.input = input
        # The watermark job parameters in JSON string format. The following parameters are supported:
        # 
        # - algoType: the algorithm type. Default value: v1. The extraction algorithm type must be the same as the algorithm type used for embedding.
        # 
        #   - v1: the copyright extraction API operation for long videos.
        #   - v2: the copyright extraction API operation for short videos.
        self.params = params
        # The custom user data. The maximum length is 1,024 bytes.
        self.user_data = user_data

    def validate(self):
        if self.input:
            self.input.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input is not None:
            result['Input'] = self.input.to_map()

        if self.params is not None:
            result['Params'] = self.params

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Input') is not None:
            temp_model = main_models.SubmitCopyrightExtractJobRequestInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('Params') is not None:
            self.params = m.get('Params')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class SubmitCopyrightExtractJobRequestInput(DaraModel):
    def __init__(
        self,
        media: str = None,
        type: str = None,
    ):
        # The information about the input file. Both OSS URLs and media asset IDs are supported.
        # The OSS URL must be in one of the following formats:
        # 
        # 1. oss://bucket/object
        # 
        # 2. http(s)://bucket.oss-[regionId].aliyuncs.com/object
        # 
        # where bucket is the name of the OSS bucket that resides in the same region as the current project, and object is the file path.
        # 
        # This parameter is required.
        self.media = media
        # The type of the input file. Valid values:
        # - OSS: the URL of an OSS file.
        # - Media: the ID of a media asset.
        # 
        # This parameter is required.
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

