# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class SubmitSessionRunInputResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.SubmitSessionRunInputResponseBodyData = None,
        request_id: str = None,
    ):
        # 本次操作返回的业务数据，字段含义见下级参数。
        # 
        # This parameter is required.
        self.data = data
        # 请求的唯一标识，可用于定位本次调用。
        # 
        # This parameter is required.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.SubmitSessionRunInputResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class SubmitSessionRunInputResponseBodyData(DaraModel):
    def __init__(
        self,
        input_id: str = None,
        ordinal: int = None,
        run_id: str = None,
        session_id: str = None,
        status: str = None,
    ):
        # 调用方提交的补充输入标识。
        # 
        # This parameter is required.
        self.input_id = input_id
        # 该输入在目标轮内的受理顺序，从 1 开始。
        # 
        # This parameter is required.
        self.ordinal = ordinal
        # 运行 ID。
        # 
        # This parameter is required.
        self.run_id = run_id
        # 会话 ID。
        # 
        # This parameter is required.
        self.session_id = session_id
        # 这条补充输入的处理状态。
        # 
        # This parameter is required.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input_id is not None:
            result['InputId'] = self.input_id

        if self.ordinal is not None:
            result['Ordinal'] = self.ordinal

        if self.run_id is not None:
            result['RunId'] = self.run_id

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InputId') is not None:
            self.input_id = m.get('InputId')

        if m.get('Ordinal') is not None:
            self.ordinal = m.get('Ordinal')

        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

