# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class LeadsProcessRecordsResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: List[main_models.LeadsProcessRecordsResponseBodyData] = None,
        http_status_code: int = None,
        message: str = None,
        msg: str = None,
        request_id: str = None,
    ):
        # The details of the access denial when the RAM user does not have the required permissions.
        self.access_denied_detail = access_denied_detail
        # The status code of the response. A value of 200 indicates success.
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
                temp_model = main_models.LeadsProcessRecordsResponseBodyData()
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

class LeadsProcessRecordsResponseBodyData(DaraModel):
    def __init__(
        self,
        call_summary: str = None,
        feedback_info: str = None,
        gmt_create: int = None,
        leads_status_after: int = None,
        leads_status_before: int = None,
        no_intention_reason: str = None,
        operator_name: str = None,
        record_type: str = None,
    ):
        # The outbound call summary.
        self.call_summary = call_summary
        # The feedback information.
        self.feedback_info = feedback_info
        # The creation time. The value is a millisecond timestamp.
        self.gmt_create = gmt_create
        # The status after the change.
        self.leads_status_after = leads_status_after
        # The status before the change.
        self.leads_status_before = leads_status_before
        # The reason for no intention. This field is filled when the status is 3. Valid values:
        # - refuse: The customer explicitly refused to be contacted.
        # - competitor: The customer is already using a competitor\"s product.
        # - closed: The customer\"s business is closed.
        # - unreachable: The customer is unreachable.
        # - other: Other reasons.
        self.no_intention_reason = no_intention_reason
        # The name of the operator.
        # - If the operation is performed by the Alibaba Cloud account, the value is the UID of the Alibaba Cloud account.
        # - If the operation is performed by a RAM user, the value is the UID of the RAM user.
        self.operator_name = operator_name
        # The record type. Valid values:
        # - create: The lead is created.
        # - change: The status is changed.
        # - update: The feedback information is updated.
        self.record_type = record_type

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

        if self.leads_status_after is not None:
            result['LeadsStatusAfter'] = self.leads_status_after

        if self.leads_status_before is not None:
            result['LeadsStatusBefore'] = self.leads_status_before

        if self.no_intention_reason is not None:
            result['NoIntentionReason'] = self.no_intention_reason

        if self.operator_name is not None:
            result['OperatorName'] = self.operator_name

        if self.record_type is not None:
            result['RecordType'] = self.record_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallSummary') is not None:
            self.call_summary = m.get('CallSummary')

        if m.get('FeedbackInfo') is not None:
            self.feedback_info = m.get('FeedbackInfo')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('LeadsStatusAfter') is not None:
            self.leads_status_after = m.get('LeadsStatusAfter')

        if m.get('LeadsStatusBefore') is not None:
            self.leads_status_before = m.get('LeadsStatusBefore')

        if m.get('NoIntentionReason') is not None:
            self.no_intention_reason = m.get('NoIntentionReason')

        if m.get('OperatorName') is not None:
            self.operator_name = m.get('OperatorName')

        if m.get('RecordType') is not None:
            self.record_type = m.get('RecordType')

        return self

