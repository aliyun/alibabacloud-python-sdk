# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitCopyrightExtractJobRequest(DaraModel):
    def __init__(
        self,
        call_back: str = None,
        input: str = None,
        params: str = None,
        url: str = None,
        user_data: str = None,
    ):
        # The callback URL for the node result. Only HTTP URLs are supported.
        self.call_back = call_back
        # The input Object Storage Service (OSS) URL of the file from which the copyright watermark is to be extracted.
        self.input = input
        # The watermark job parameters in JSON string format. The following parameters are supported:
        # 
        # - algoType: the algorithm type. Default value: v1.
        #   - v1: long video copyright extraction.
        #   - v2: short video copyright extraction.
        self.params = params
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

        if self.input is not None:
            result['Input'] = self.input

        if self.params is not None:
            result['Params'] = self.params

        if self.url is not None:
            result['Url'] = self.url

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallBack') is not None:
            self.call_back = m.get('CallBack')

        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('Params') is not None:
            self.params = m.get('Params')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

