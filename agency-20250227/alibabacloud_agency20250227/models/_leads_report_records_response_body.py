# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class LeadsReportRecordsResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.LeadsReportRecordsResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        msg: str = None,
        request_id: str = None,
    ):
        # The details about the access denial when the RAM user does not have the required permissions.
        self.access_denied_detail = access_denied_detail
        # The status code of the returned result. A value of 200 indicates success.
        self.code = code
        # The returned data.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The prompt message.
        self.message = message
        # The prompt message.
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
            temp_model = main_models.LeadsReportRecordsResponseBodyData()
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

class LeadsReportRecordsResponseBodyData(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: List[main_models.LeadsReportRecordsResponseBodyDataData] = None,
        http_status_code: int = None,
        message: str = None,
        msg: str = None,
        next_token: str = None,
        page_info: main_models.LeadsReportRecordsResponseBodyDataPageInfo = None,
        page_no: int = None,
        page_size: int = None,
        request_id: str = None,
        total: int = None,
    ):
        # The details about the access denial when the RAM user does not have the required permissions.
        self.access_denied_detail = access_denied_detail
        # The status code of the returned result. A value of 200 indicates success.
        self.code = code
        # The returned data.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The prompt message.
        self.message = message
        self.msg = msg
        # The next token for cursor-based pagination. An empty value indicates that all data has been read.
        self.next_token = next_token
        # The pagination information compatible with the legacy fenxiao-service API.
        self.page_info = page_info
        # The current page number.
        self.page_no = page_no
        # The number of entries per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of entries.
        self.total = total

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()
        if self.page_info:
            self.page_info.validate()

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

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total is not None:
            result['Total'] = self.total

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
                temp_model = main_models.LeadsReportRecordsResponseBodyDataData()
                self.data.append(temp_model.from_map(k1))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Msg') is not None:
            self.msg = m.get('Msg')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PageInfo') is not None:
            temp_model = main_models.LeadsReportRecordsResponseBodyDataPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class LeadsReportRecordsResponseBodyDataPageInfo(DaraModel):
    def __init__(
        self,
        page: int = None,
        page_size: int = None,
        total: int = None,
    ):
        # The current page number.
        self.page = page
        # The number of entries per page.
        self.page_size = page_size
        # The total number of entries.
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page is not None:
            result['Page'] = self.page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Page') is not None:
            self.page = m.get('Page')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class LeadsReportRecordsResponseBodyDataData(DaraModel):
    def __init__(
        self,
        contact_name: str = None,
        end_user_uid: int = None,
        gmt_create: int = None,
        id: int = None,
        mobile: str = None,
        name: str = None,
        operator_name: str = None,
        remarks: str = None,
        report_status: int = None,
    ):
        # The name of the contact.
        self.contact_name = contact_name
        # The UID of the customer.
        self.end_user_uid = end_user_uid
        # The time when the record was created. The value is a UNIX timestamp in milliseconds.
        self.gmt_create = gmt_create
        # The ID of the registration record.
        self.id = id
        # The mobile phone number. The number is masked, such as 138****5678.
        self.mobile = mobile
        # The name of the customer.
        self.name = name
        # The name of the most recent operator. If the operation is performed by the Alibaba Cloud account, the logon name of the Alibaba Cloud account is returned. If the operation is performed by a RAM user, the logon name of the RAM user is returned.
        self.operator_name = operator_name
        # The remarks.
        self.remarks = remarks
        # The registration status. Valid values:
        # - 1: Registration succeeded.
        # - 2: Registration expired.
        # - 3: Association succeeded.
        self.report_status = report_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.contact_name is not None:
            result['ContactName'] = self.contact_name

        if self.end_user_uid is not None:
            result['EndUserUid'] = self.end_user_uid

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.id is not None:
            result['Id'] = self.id

        if self.mobile is not None:
            result['Mobile'] = self.mobile

        if self.name is not None:
            result['Name'] = self.name

        if self.operator_name is not None:
            result['OperatorName'] = self.operator_name

        if self.remarks is not None:
            result['Remarks'] = self.remarks

        if self.report_status is not None:
            result['ReportStatus'] = self.report_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContactName') is not None:
            self.contact_name = m.get('ContactName')

        if m.get('EndUserUid') is not None:
            self.end_user_uid = m.get('EndUserUid')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Mobile') is not None:
            self.mobile = m.get('Mobile')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OperatorName') is not None:
            self.operator_name = m.get('OperatorName')

        if m.get('Remarks') is not None:
            self.remarks = m.get('Remarks')

        if m.get('ReportStatus') is not None:
            self.report_status = m.get('ReportStatus')

        return self

