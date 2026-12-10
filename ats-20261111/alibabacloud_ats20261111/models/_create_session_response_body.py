# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class CreateSessionResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.CreateSessionResponseBodyData = None,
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
            temp_model = main_models.CreateSessionResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class CreateSessionResponseBodyData(DaraModel):
    def __init__(
        self,
        archived: bool = None,
        archived_at: str = None,
        created_at: str = None,
        lifecycle_etag: str = None,
        model_tier: str = None,
        revision: int = None,
        session_id: str = None,
        thinking_option: str = None,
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
        # 会话的新任务使用的模型档位。无法确定时省略。
        self.model_tier = model_tier
        # 修订版本。
        # 
        # This parameter is required.
        self.revision = revision
        # 会话 ID。
        # 
        # This parameter is required.
        self.session_id = session_id
        # 会话的新任务使用的思考选项。无法确定时省略。
        self.thinking_option = thinking_option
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

        if self.model_tier is not None:
            result['ModelTier'] = self.model_tier

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.thinking_option is not None:
            result['ThinkingOption'] = self.thinking_option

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

        if m.get('ModelTier') is not None:
            self.model_tier = m.get('ModelTier')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('ThinkingOption') is not None:
            self.thinking_option = m.get('ThinkingOption')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        return self

