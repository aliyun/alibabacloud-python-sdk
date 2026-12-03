# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from alibabacloud_ats20261111 import models as main_models
from darabonba.model import DaraModel

class GetReportResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetReportResponseBodyData = None,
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
            temp_model = main_models.GetReportResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetReportResponseBodyData(DaraModel):
    def __init__(
        self,
        availability: str = None,
        digest: str = None,
        payload: Dict[str, Any] = None,
        published_at: str = None,
        reason_code: str = None,
        report_id: str = None,
        report_type: str = None,
        revision: int = None,
        schema_version: int = None,
        task_ref: main_models.GetReportResponseBodyDataTaskRef = None,
    ):
        # 可用性。
        # 
        # This parameter is required.
        self.availability = availability
        # 引用内容的摘要，用于核对所引用的版本。
        # 
        # This parameter is required.
        self.digest = digest
        # 查询报告使用的业务数据，按该操作的请求结构传入。
        self.payload = payload
        # 发布时刻，示例使用 ISO 8601 格式。
        # 
        # This parameter is required.
        self.published_at = published_at
        # 用于识别不可用或失败原因的代码。
        self.reason_code = reason_code
        # 报告 ID。
        # 
        # This parameter is required.
        self.report_id = report_id
        # 报告类型。
        self.report_type = report_type
        # 修订版本。
        # 
        # This parameter is required.
        self.revision = revision
        # 结构版本。
        self.schema_version = schema_version
        # 任务引用。
        # 
        # This parameter is required.
        self.task_ref = task_ref

    def validate(self):
        if self.task_ref:
            self.task_ref.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.availability is not None:
            result['Availability'] = self.availability

        if self.digest is not None:
            result['Digest'] = self.digest

        if self.payload is not None:
            result['Payload'] = self.payload

        if self.published_at is not None:
            result['PublishedAt'] = self.published_at

        if self.reason_code is not None:
            result['ReasonCode'] = self.reason_code

        if self.report_id is not None:
            result['ReportId'] = self.report_id

        if self.report_type is not None:
            result['ReportType'] = self.report_type

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.schema_version is not None:
            result['SchemaVersion'] = self.schema_version

        if self.task_ref is not None:
            result['TaskRef'] = self.task_ref.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Availability') is not None:
            self.availability = m.get('Availability')

        if m.get('Digest') is not None:
            self.digest = m.get('Digest')

        if m.get('Payload') is not None:
            self.payload = m.get('Payload')

        if m.get('PublishedAt') is not None:
            self.published_at = m.get('PublishedAt')

        if m.get('ReasonCode') is not None:
            self.reason_code = m.get('ReasonCode')

        if m.get('ReportId') is not None:
            self.report_id = m.get('ReportId')

        if m.get('ReportType') is not None:
            self.report_type = m.get('ReportType')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('SchemaVersion') is not None:
            self.schema_version = m.get('SchemaVersion')

        if m.get('TaskRef') is not None:
            temp_model = main_models.GetReportResponseBodyDataTaskRef()
            self.task_ref = temp_model.from_map(m.get('TaskRef'))

        return self

class GetReportResponseBodyDataTaskRef(DaraModel):
    def __init__(
        self,
        business_task_id: str = None,
        conversation_id: str = None,
        id: str = None,
        type: str = None,
    ):
        # 业务任务 ID。
        self.business_task_id = business_task_id
        # 对话 ID。
        self.conversation_id = conversation_id
        # 所引用资源的标识，须与引用类型匹配。
        # 
        # This parameter is required.
        self.id = id
        # 类型。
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
        if self.business_task_id is not None:
            result['BusinessTaskId'] = self.business_task_id

        if self.conversation_id is not None:
            result['ConversationId'] = self.conversation_id

        if self.id is not None:
            result['Id'] = self.id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessTaskId') is not None:
            self.business_task_id = m.get('BusinessTaskId')

        if m.get('ConversationId') is not None:
            self.conversation_id = m.get('ConversationId')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

