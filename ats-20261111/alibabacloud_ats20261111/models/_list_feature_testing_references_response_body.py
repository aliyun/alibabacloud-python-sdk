# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class ListFeatureTestingReferencesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListFeatureTestingReferencesResponseBodyData = None,
        request_id: str = None,
    ):
        # This parameter is required.
        self.data = data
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
            temp_model = main_models.ListFeatureTestingReferencesResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListFeatureTestingReferencesResponseBodyData(DaraModel):
    def __init__(
        self,
        has_more: bool = None,
        items: List[main_models.ListFeatureTestingReferencesResponseBodyDataItems] = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # This parameter is required.
        self.has_more = has_more
        # This parameter is required.
        self.items = items
        # 本页最多返回的条数，默认 20。
        # 
        # This parameter is required.
        self.max_results = max_results
        # 同一 Action 和筛选条件下上一页返回的游标。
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
                temp_model = main_models.ListFeatureTestingReferencesResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

class ListFeatureTestingReferencesResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        conversation_id: str = None,
        execution_id: str = None,
        feature_id: str = None,
        feature_revision: int = None,
        reference_type: str = None,
        report_id: str = None,
        report_revision: int = None,
        task_id: str = None,
    ):
        # This parameter is required.
        self.conversation_id = conversation_id
        self.execution_id = execution_id
        # 功能目录中的真实功能 UUID。
        # 
        # This parameter is required.
        self.feature_id = feature_id
        # 确认任务时保存的功能修订。
        self.feature_revision = feature_revision
        # task_scope 读取已确认任务，execution 读取已持久化执行范围中的引用。
        # 
        # This parameter is required.
        self.reference_type = reference_type
        self.report_id = report_id
        # 执行报告当前的修订号。
        self.report_revision = report_revision
        # 已确认的会话任务 ID。
        # 
        # This parameter is required.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.conversation_id is not None:
            result['ConversationId'] = self.conversation_id

        if self.execution_id is not None:
            result['ExecutionId'] = self.execution_id

        if self.feature_id is not None:
            result['FeatureId'] = self.feature_id

        if self.feature_revision is not None:
            result['FeatureRevision'] = self.feature_revision

        if self.reference_type is not None:
            result['ReferenceType'] = self.reference_type

        if self.report_id is not None:
            result['ReportId'] = self.report_id

        if self.report_revision is not None:
            result['ReportRevision'] = self.report_revision

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConversationId') is not None:
            self.conversation_id = m.get('ConversationId')

        if m.get('ExecutionId') is not None:
            self.execution_id = m.get('ExecutionId')

        if m.get('FeatureId') is not None:
            self.feature_id = m.get('FeatureId')

        if m.get('FeatureRevision') is not None:
            self.feature_revision = m.get('FeatureRevision')

        if m.get('ReferenceType') is not None:
            self.reference_type = m.get('ReferenceType')

        if m.get('ReportId') is not None:
            self.report_id = m.get('ReportId')

        if m.get('ReportRevision') is not None:
            self.report_revision = m.get('ReportRevision')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

