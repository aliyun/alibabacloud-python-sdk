# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class ListSessionsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListSessionsResponseBodyData = None,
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
            temp_model = main_models.ListSessionsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListSessionsResponseBodyData(DaraModel):
    def __init__(
        self,
        has_more: bool = None,
        items: List[main_models.ListSessionsResponseBodyDataItems] = None,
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
                temp_model = main_models.ListSessionsResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

class ListSessionsResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        archived: bool = None,
        archived_at: str = None,
        created_at: str = None,
        lifecycle_etag: str = None,
        revision: int = None,
        session_id: str = None,
        title: str = None,
        updated_at: str = None,
    ):
        # 是否归档。
        # 
        # This parameter is required.
        self.archived = archived
        # 会话归档时间。仅在已归档且有时间记录时返回。
        self.archived_at = archived_at
        # 创建时刻，示例使用 ISO 8601 格式。
        # 
        # This parameter is required.
        self.created_at = created_at
        # 当前生命周期版本标签。归档或删除前原样回传，保留标签内的引号。
        # 
        # This parameter is required.
        self.lifecycle_etag = lifecycle_etag
        # 修订版本。
        # 
        # This parameter is required.
        self.revision = revision
        # 会话 ID。
        # 
        # This parameter is required.
        self.session_id = session_id
        # 标题。
        # 
        # This parameter is required.
        self.title = title
        # 更新时刻，示例使用 ISO 8601 格式。
        # 
        # This parameter is required.
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.archived is not None:
            result['Archived'] = self.archived

        if self.archived_at is not None:
            result['ArchivedAt'] = self.archived_at

        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.lifecycle_etag is not None:
            result['LifecycleETag'] = self.lifecycle_etag

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.title is not None:
            result['Title'] = self.title

        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Archived') is not None:
            self.archived = m.get('Archived')

        if m.get('ArchivedAt') is not None:
            self.archived_at = m.get('ArchivedAt')

        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('LifecycleETag') is not None:
            self.lifecycle_etag = m.get('LifecycleETag')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        return self

