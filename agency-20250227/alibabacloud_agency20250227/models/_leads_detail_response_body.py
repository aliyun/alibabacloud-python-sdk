# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class LeadsDetailResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.LeadsDetailResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        msg: str = None,
        request_id: str = None,
    ):
        # The detailed information about the access denial when RAM permissions are missing.
        self.access_denied_detail = access_denied_detail
        # The status code.
        self.code = code
        # The returned data.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The message.
        self.message = message
        # The message. This parameter is the same as Message.
        self.msg = msg
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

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

        if m.get('Data') is not None:
            temp_model = main_models.LeadsDetailResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Msg') is not None:
            self.msg = m.get('Msg')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class LeadsDetailResponseBodyData(DaraModel):
    def __init__(
        self,
        assigned_emp_id: str = None,
        assigned_emp_name: str = None,
        cid: int = None,
        customer_name: str = None,
        gmt_create: int = None,
        gmt_last_operate: int = None,
        gmt_protection_end: int = None,
        id: int = None,
        leads_name: str = None,
        leads_status: int = None,
        leads_tag: str = None,
        leads_type: int = None,
        operator_name: str = None,
        recommend_reason: str = None,
    ):
        # The ID of the assigned employee.
        self.assigned_emp_id = assigned_emp_id
        # The name of the assigned employee.
        self.assigned_emp_name = assigned_emp_name
        # The customer CID.
        self.cid = cid
        # The customer name.
        self.customer_name = customer_name
        # The creation time. The value is a millisecond timestamp.
        self.gmt_create = gmt_create
        # The time of the last operation. The value is a millisecond timestamp.
        self.gmt_last_operate = gmt_last_operate
        # The end time of the protection period. The value is a millisecond timestamp.
        self.gmt_protection_end = gmt_protection_end
        # The lead ID.
        self.id = id
        # The lead name.
        self.leads_name = leads_name
        # The lead status. Valid values: 1: Pending. 2: Following up. 3: No interest. 4: Interested. 5: Expired.
        self.leads_status = leads_status
        # The lead tag.
        self.leads_tag = leads_tag
        # The lead type.
        self.leads_type = leads_type
        # The name of the last operator.
        self.operator_name = operator_name
        # The recommendation reason.
        self.recommend_reason = recommend_reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.assigned_emp_id is not None:
            result['AssignedEmpId'] = self.assigned_emp_id

        if self.assigned_emp_name is not None:
            result['AssignedEmpName'] = self.assigned_emp_name

        if self.cid is not None:
            result['Cid'] = self.cid

        if self.customer_name is not None:
            result['CustomerName'] = self.customer_name

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_last_operate is not None:
            result['GmtLastOperate'] = self.gmt_last_operate

        if self.gmt_protection_end is not None:
            result['GmtProtectionEnd'] = self.gmt_protection_end

        if self.id is not None:
            result['Id'] = self.id

        if self.leads_name is not None:
            result['LeadsName'] = self.leads_name

        if self.leads_status is not None:
            result['LeadsStatus'] = self.leads_status

        if self.leads_tag is not None:
            result['LeadsTag'] = self.leads_tag

        if self.leads_type is not None:
            result['LeadsType'] = self.leads_type

        if self.operator_name is not None:
            result['OperatorName'] = self.operator_name

        if self.recommend_reason is not None:
            result['RecommendReason'] = self.recommend_reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssignedEmpId') is not None:
            self.assigned_emp_id = m.get('AssignedEmpId')

        if m.get('AssignedEmpName') is not None:
            self.assigned_emp_name = m.get('AssignedEmpName')

        if m.get('Cid') is not None:
            self.cid = m.get('Cid')

        if m.get('CustomerName') is not None:
            self.customer_name = m.get('CustomerName')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtLastOperate') is not None:
            self.gmt_last_operate = m.get('GmtLastOperate')

        if m.get('GmtProtectionEnd') is not None:
            self.gmt_protection_end = m.get('GmtProtectionEnd')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LeadsName') is not None:
            self.leads_name = m.get('LeadsName')

        if m.get('LeadsStatus') is not None:
            self.leads_status = m.get('LeadsStatus')

        if m.get('LeadsTag') is not None:
            self.leads_tag = m.get('LeadsTag')

        if m.get('LeadsType') is not None:
            self.leads_type = m.get('LeadsType')

        if m.get('OperatorName') is not None:
            self.operator_name = m.get('OperatorName')

        if m.get('RecommendReason') is not None:
            self.recommend_reason = m.get('RecommendReason')

        return self

