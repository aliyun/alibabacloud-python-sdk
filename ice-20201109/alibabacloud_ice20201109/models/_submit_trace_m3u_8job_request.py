# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class SubmitTraceM3u8JobRequest(DaraModel):
    def __init__(
        self,
        key_uri: str = None,
        output: main_models.SubmitTraceM3u8JobRequestOutput = None,
        params: str = None,
        trace: str = None,
        trace_media_id: str = None,
    ):
        # The URI of the key server.
        self.key_uri = key_uri
        # The OSS output address of the m3u8 file.
        # 
        # 
        # > The region of the OSS bucket must be the same as the region of the current MPS.
        # 
        # This parameter is required.
        self.output = output
        # The watermark job parameters. The value is a JSON string. The following parameters are supported:
        # 
        # - m3u8Type: the algorithm type. Default value: v1.
        # 
        #   - v1: generates an m3u8 file with an absolute path, which can be played directly. The signature authentication is valid for 24 hours. After the authentication expires, you must resubmit the job to obtain the m3u8 file.
        # 
        #   - v2: generates an m3u8 file with a relative path, which must be placed in the same directory as the TS files.
        self.params = params
        # The tracing watermark information.
        self.trace = trace
        # The media ID of the processed tracing watermark AB stream. You can obtain this ID from the response parameters of the operation that submits a video tracing watermark AB stream job.
        self.trace_media_id = trace_media_id

    def validate(self):
        if self.output:
            self.output.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key_uri is not None:
            result['KeyUri'] = self.key_uri

        if self.output is not None:
            result['Output'] = self.output.to_map()

        if self.params is not None:
            result['Params'] = self.params

        if self.trace is not None:
            result['Trace'] = self.trace

        if self.trace_media_id is not None:
            result['TraceMediaId'] = self.trace_media_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('KeyUri') is not None:
            self.key_uri = m.get('KeyUri')

        if m.get('Output') is not None:
            temp_model = main_models.SubmitTraceM3u8JobRequestOutput()
            self.output = temp_model.from_map(m.get('Output'))

        if m.get('Params') is not None:
            self.params = m.get('Params')

        if m.get('Trace') is not None:
            self.trace = m.get('Trace')

        if m.get('TraceMediaId') is not None:
            self.trace_media_id = m.get('TraceMediaId')

        return self

class SubmitTraceM3u8JobRequestOutput(DaraModel):
    def __init__(
        self,
        media: str = None,
        type: str = None,
    ):
        # The output file information. OSS addresses are supported. The OSS address rules are as follows:
        # 
        # 1. oss://bucket/object
        # 
        # 2. http(s)://bucket.oss-[regionId].aliyuncs.com/object
        # where bucket is the name of the OSS bucket that resides in the same region as the current project, and object is the file path.
        # 
        # This parameter is required.
        self.media = media
        # The output file type. Valid values:
        # 
        # 1. OSS: OSS file address.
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

