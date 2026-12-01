# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitTraceM3u8JobShrinkRequest(DaraModel):
    def __init__(
        self,
        key_uri: str = None,
        output_shrink: str = None,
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
        self.output_shrink = output_shrink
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
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key_uri is not None:
            result['KeyUri'] = self.key_uri

        if self.output_shrink is not None:
            result['Output'] = self.output_shrink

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
            self.output_shrink = m.get('Output')

        if m.get('Params') is not None:
            self.params = m.get('Params')

        if m.get('Trace') is not None:
            self.trace = m.get('Trace')

        if m.get('TraceMediaId') is not None:
            self.trace_media_id = m.get('TraceMediaId')

        return self

