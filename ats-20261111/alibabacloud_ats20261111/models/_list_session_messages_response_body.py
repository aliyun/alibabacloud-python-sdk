# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class ListSessionMessagesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListSessionMessagesResponseBodyData = None,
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
            temp_model = main_models.ListSessionMessagesResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListSessionMessagesResponseBodyData(DaraModel):
    def __init__(
        self,
        has_more: bool = None,
        items: List[main_models.ListSessionMessagesResponseBodyDataItems] = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # 是否还有下一页。为 true 时使用返回的 NextToken 继续查询。
        # 
        # This parameter is required.
        self.has_more = has_more
        # 本页查询返回的记录列表。
        # 
        # This parameter is required.
        self.items = items
        # 单页最多返回的记录数。
        # 
        # This parameter is required.
        self.max_results = max_results
        # HasMore 为 true 时返回。在同一会话或相同列表筛选条件下原样续页。
        self.next_token = next_token

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.has_more is not None:
            result['HasMore'] = self.has_more

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HasMore') is not None:
            self.has_more = m.get('HasMore')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListSessionMessagesResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

class ListSessionMessagesResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        message_id: str = None,
        role: str = None,
        run_id: str = None,
        runtime_input: main_models.ListSessionMessagesResponseBodyDataItemsRuntimeInput = None,
        text: str = None,
    ):
        # 创建时刻，示例使用 ISO 8601 格式。
        self.created_at = created_at
        # 不透明字符串。适用于用户及服务端分配的助手消息标识。
        # 
        # This parameter is required.
        self.message_id = message_id
        # 角色。
        # 
        # This parameter is required.
        self.role = role
        # 运行 ID。
        self.run_id = run_id
        # 仅补充输入消息携带，状态变化时按 InputId 更新对应消息。
        self.runtime_input = runtime_input
        # 文本。
        self.text = text

    def validate(self):
        if self.runtime_input:
            self.runtime_input.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.message_id is not None:
            result['MessageId'] = self.message_id

        if self.role is not None:
            result['Role'] = self.role

        if self.run_id is not None:
            result['RunId'] = self.run_id

        if self.runtime_input is not None:
            result['RuntimeInput'] = self.runtime_input.to_map()

        if self.text is not None:
            result['Text'] = self.text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        if m.get('Role') is not None:
            self.role = m.get('Role')

        if m.get('RunId') is not None:
            self.run_id = m.get('RunId')

        if m.get('RuntimeInput') is not None:
            temp_model = main_models.ListSessionMessagesResponseBodyDataItemsRuntimeInput()
            self.runtime_input = temp_model.from_map(m.get('RuntimeInput'))

        if m.get('Text') is not None:
            self.text = m.get('Text')

        return self

class ListSessionMessagesResponseBodyDataItemsRuntimeInput(DaraModel):
    def __init__(
        self,
        input_id: str = None,
        ordinal: int = None,
        reply: str = None,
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
        # 服务端提供的处理说明，有值时返回。
        self.reply = reply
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

        if self.reply is not None:
            result['Reply'] = self.reply

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InputId') is not None:
            self.input_id = m.get('InputId')

        if m.get('Ordinal') is not None:
            self.ordinal = m.get('Ordinal')

        if m.get('Reply') is not None:
            self.reply = m.get('Reply')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

