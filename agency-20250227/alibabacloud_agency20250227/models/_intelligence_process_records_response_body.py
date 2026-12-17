# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class IntelligenceProcessRecordsResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: List[main_models.IntelligenceProcessRecordsResponseBodyData] = None,
        http_status_code: int = None,
        message: str = None,
        msg: str = None,
        request_id: str = None,
    ):
        # The detailed access denial information returned when the RAM user lacks permissions.
        self.access_denied_detail = access_denied_detail
        # The status code.
        self.code = code
        # The returned data.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The message.
        self.message = message
        self.msg = msg
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.code is not None:
            result['Code'] = self.code

        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['Message'] = self.message

        if self.msg is not None:
            result['Msg'] = self.msg

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.IntelligenceProcessRecordsResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Msg') is not None:
            self.msg = m.get('Msg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class IntelligenceProcessRecordsResponseBodyData(DaraModel):
    def __init__(
        self,
        call_summary: str = None,
        feedback_info: str = None,
        gmt_create: str = None,
        no_intention_reason: str = None,
        operator_emp_id: str = None,
        operator_name: str = None,
        record_type: str = None,
        status_after: int = None,
        status_before: int = None,
    ):
        # The outbound call summary.
        self.call_summary = call_summary
        # The feedback information.
        self.feedback_info = feedback_info
        # The creation time.
        self.gmt_create = gmt_create
        # The reason for no interest.
        self.no_intention_reason = no_intention_reason
        # The operator.
        # - If the operation is performed by the Alibaba Cloud account, the value is the UID of the Alibaba Cloud account.
        # - If the operation is performed by an employee account, the value is the UID of the employee account.
        self.operator_emp_id = operator_emp_id
        # The name of the operator.
        # - If the operation is performed by the Alibaba Cloud account, the value is the logon name of the Alibaba Cloud account.
        # - If the operation is performed by an employee account, the value is the logon name of the employee account.
        self.operator_name = operator_name
        # The record type. Valid values:
        # - create: Creation.
        # - update: Update.
        self.record_type = record_type
        # The status after the change.
        self.status_after = status_after
        # The status before the change.
        self.status_before = status_before

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.call_summary is not None:
            result['CallSummary'] = self.call_summary

        if self.feedback_info is not None:
            result['FeedbackInfo'] = self.feedback_info

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.no_intention_reason is not None:
            result['NoIntentionReason'] = self.no_intention_reason

        if self.operator_emp_id is not None:
            result['OperatorEmpId'] = self.operator_emp_id

        if self.operator_name is not None:
            result['OperatorName'] = self.operator_name

        if self.record_type is not None:
            result['RecordType'] = self.record_type

        if self.status_after is not None:
            result['StatusAfter'] = self.status_after

        if self.status_before is not None:
            result['StatusBefore'] = self.status_before

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallSummary') is not None:
            self.call_summary = m.get('CallSummary')

        if m.get('FeedbackInfo') is not None:
            self.feedback_info = m.get('FeedbackInfo')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('NoIntentionReason') is not None:
            self.no_intention_reason = m.get('NoIntentionReason')

        if m.get('OperatorEmpId') is not None:
            self.operator_emp_id = m.get('OperatorEmpId')

        if m.get('OperatorName') is not None:
            self.operator_name = m.get('OperatorName')

        if m.get('RecordType') is not None:
            self.record_type = m.get('RecordType')

        if m.get('StatusAfter') is not None:
            self.status_after = m.get('StatusAfter')

        if m.get('StatusBefore') is not None:
            self.status_before = m.get('StatusBefore')

        return self

