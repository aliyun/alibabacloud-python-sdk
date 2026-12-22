# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class OfflineFactTableResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.OfflineFactTableResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # 请求结果码。请求失败时结合 Message 排查参数、权限或业务校验错误。
        self.code = code
        # 受理结果。请保存 SubmissionId，调用 GetModelAsyncResult 查询最终状态。
        self.data = data
        # 本次请求的 HTTP 状态码。业务是否成功以 Success 和具体操作结果为准。
        self.http_status_code = http_status_code
        # 请求结果说明。异步操作中各对象的失败原因另见 GetModelAsyncResult 返回的 Items[].ErrorMessage。
        self.message = message
        # 本次请求的追踪 ID。排查接口错误时提供此值，不可用作模型 ID 或异步查询凭证。
        self.request_id = request_id
        # 本次请求是否成功。false 时检查 Code 和 Message。异步操作受理成功后还须查询最终状态。
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.OfflineFactTableResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class OfflineFactTableResponseBodyData(DaraModel):
    def __init__(
        self,
        submission_id: str = None,
    ):
        # 本次操作的异步查询凭证。完整保留 S_ 或 T_ 前缀和后续字符，连同原 ProjectId、租户和操作用户传给 GetModelAsyncResult。
        self.submission_id = submission_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.submission_id is not None:
            result['SubmissionId'] = self.submission_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SubmissionId') is not None:
            self.submission_id = m.get('SubmissionId')

        return self

