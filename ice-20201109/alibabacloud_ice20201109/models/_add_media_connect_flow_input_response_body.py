# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class AddMediaConnectFlowInputResponseBody(DaraModel):
    def __init__(
        self,
        content: main_models.AddMediaConnectFlowInputResponseBodyContent = None,
        description: str = None,
        request_id: str = None,
        ret_code: int = None,
    ):
        # The response body.
        self.content = content
        # The API call description.
        self.description = description
        # The request ID.
        self.request_id = request_id
        # The returned error code. A value of 0 indicates success.
        self.ret_code = ret_code

    def validate(self):
        if self.content:
            self.content.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content.to_map()

        if self.description is not None:
            result['Description'] = self.description

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.ret_code is not None:
            result['RetCode'] = self.ret_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            temp_model = main_models.AddMediaConnectFlowInputResponseBodyContent()
            self.content = temp_model.from_map(m.get('Content'))

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RetCode') is not None:
            self.ret_code = m.get('RetCode')

        return self

class AddMediaConnectFlowInputResponseBodyContent(DaraModel):
    def __init__(
        self,
        inner_input_url: str = None,
        input_url: str = None,
    ):
        # The internal network push IP address. This parameter is valid only when cloud access is established through an Express Connect circuit.
        self.inner_input_url = inner_input_url
        # The input URL.
        self.input_url = input_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.inner_input_url is not None:
            result['InnerInputUrl'] = self.inner_input_url

        if self.input_url is not None:
            result['InputUrl'] = self.input_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InnerInputUrl') is not None:
            self.inner_input_url = m.get('InnerInputUrl')

        if m.get('InputUrl') is not None:
            self.input_url = m.get('InputUrl')

        return self

