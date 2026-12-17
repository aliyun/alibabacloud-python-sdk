# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class GetCustomerReportListResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.GetCustomerReportListResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The details of the RAM permission denial.
        self.access_denied_detail = access_denied_detail
        # The result code.
        self.code = code
        # The paginated data.
        self.data = data
        # The HTTP status code. This parameter is returned when permission verification fails.
        self.http_status_code = http_status_code
        # The result message.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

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

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetCustomerReportListResponseBodyData()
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

class GetCustomerReportListResponseBodyData(DaraModel):
    def __init__(
        self,
        list: List[main_models.GetCustomerReportListResponseBodyDataList] = None,
        page_num: int = None,
        page_size: int = None,
        total: int = None,
        total_pages: int = None,
    ):
        # The list of records.
        self.list = list
        # The page number.
        self.page_num = page_num
        # The number of records per page.
        self.page_size = page_size
        # The total number of records.
        self.total = total
        # The total number of pages.
        self.total_pages = total_pages

    def validate(self):
        if self.list:
            for v1 in self.list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['List'] = []
        if self.list is not None:
            for k1 in self.list:
                result['List'].append(k1.to_map() if k1 else None)

        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total is not None:
            result['Total'] = self.total

        if self.total_pages is not None:
            result['TotalPages'] = self.total_pages

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.list = []
        if m.get('List') is not None:
            for k1 in m.get('List'):
                temp_model = main_models.GetCustomerReportListResponseBodyDataList()
                self.list.append(temp_model.from_map(k1))

        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        if m.get('TotalPages') is not None:
            self.total_pages = m.get('TotalPages')

        return self

class GetCustomerReportListResponseBodyDataList(DaraModel):
    def __init__(
        self,
        apply_type: int = None,
        association_time: int = None,
        business_relation_type: int = None,
        customer_account: str = None,
        customer_pk: int = None,
        phone: str = None,
        real_name: str = None,
        record_id: int = None,
        registration_time: int = None,
        report_invalid_time: int = None,
        report_name: str = None,
        report_status: int = None,
        report_time: int = None,
        scene_type: int = None,
        submitted_by_account: str = None,
        submitted_by_name: str = None,
    ):
        # The application type. Valid values:
        # - 1: Customer registration.
        # - 2: Multi-account association.
        # - 3: QR code registration.
        self.apply_type = apply_type
        # The association time. The value is a millisecond timestamp.
        self.association_time = association_time
        # The account association type. Valid values:
        # - 1: Cloud association.
        # - 2: MaaS association.
        # - 3: Cloud and MaaS association.
        self.business_relation_type = business_relation_type
        # The customer account.
        self.customer_account = customer_account
        # The account ID.
        self.customer_pk = customer_pk
        # The phone number used for filing.
        self.phone = phone
        # The name used for real-name verification.
        self.real_name = real_name
        # The ID of the filing record.
        self.record_id = record_id
        # The registration time. The value is a millisecond timestamp.
        self.registration_time = registration_time
        # The expiration time of the filing. The value is a millisecond timestamp. This parameter is empty for associated records.
        self.report_invalid_time = report_invalid_time
        # The name of the registration.
        self.report_name = report_name
        # The registration status. Valid values:
        # - 1: Applied.
        # - 2: Invalidated.
        # - 3: Associated.
        # - 4: Registered.
        self.report_status = report_status
        # The filing time. The value is a millisecond timestamp.
        self.report_time = report_time
        # The registration type. Valid values:
        # - 1: Purely new (for cloud association or MaaS association).
        # - 2: Public pool without consumption (for cloud association) or customer with an existing account (for MaaS association).
        # - 3: Public pool with consumption (for cloud association).
        self.scene_type = scene_type
        # The account of the submitter. This is the logon name of the Alibaba Cloud account or the RAM user account.
        self.submitted_by_account = submitted_by_account
        # The name of the submitter. This is the name of the RAM user. This parameter is empty if the submission is made by using the partner\"s Alibaba Cloud account.
        self.submitted_by_name = submitted_by_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.apply_type is not None:
            result['ApplyType'] = self.apply_type

        if self.association_time is not None:
            result['AssociationTime'] = self.association_time

        if self.business_relation_type is not None:
            result['BusinessRelationType'] = self.business_relation_type

        if self.customer_account is not None:
            result['CustomerAccount'] = self.customer_account

        if self.customer_pk is not None:
            result['CustomerPk'] = self.customer_pk

        if self.phone is not None:
            result['Phone'] = self.phone

        if self.real_name is not None:
            result['RealName'] = self.real_name

        if self.record_id is not None:
            result['RecordId'] = self.record_id

        if self.registration_time is not None:
            result['RegistrationTime'] = self.registration_time

        if self.report_invalid_time is not None:
            result['ReportInvalidTime'] = self.report_invalid_time

        if self.report_name is not None:
            result['ReportName'] = self.report_name

        if self.report_status is not None:
            result['ReportStatus'] = self.report_status

        if self.report_time is not None:
            result['ReportTime'] = self.report_time

        if self.scene_type is not None:
            result['SceneType'] = self.scene_type

        if self.submitted_by_account is not None:
            result['SubmittedByAccount'] = self.submitted_by_account

        if self.submitted_by_name is not None:
            result['SubmittedByName'] = self.submitted_by_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplyType') is not None:
            self.apply_type = m.get('ApplyType')

        if m.get('AssociationTime') is not None:
            self.association_time = m.get('AssociationTime')

        if m.get('BusinessRelationType') is not None:
            self.business_relation_type = m.get('BusinessRelationType')

        if m.get('CustomerAccount') is not None:
            self.customer_account = m.get('CustomerAccount')

        if m.get('CustomerPk') is not None:
            self.customer_pk = m.get('CustomerPk')

        if m.get('Phone') is not None:
            self.phone = m.get('Phone')

        if m.get('RealName') is not None:
            self.real_name = m.get('RealName')

        if m.get('RecordId') is not None:
            self.record_id = m.get('RecordId')

        if m.get('RegistrationTime') is not None:
            self.registration_time = m.get('RegistrationTime')

        if m.get('ReportInvalidTime') is not None:
            self.report_invalid_time = m.get('ReportInvalidTime')

        if m.get('ReportName') is not None:
            self.report_name = m.get('ReportName')

        if m.get('ReportStatus') is not None:
            self.report_status = m.get('ReportStatus')

        if m.get('ReportTime') is not None:
            self.report_time = m.get('ReportTime')

        if m.get('SceneType') is not None:
            self.scene_type = m.get('SceneType')

        if m.get('SubmittedByAccount') is not None:
            self.submitted_by_account = m.get('SubmittedByAccount')

        if m.get('SubmittedByName') is not None:
            self.submitted_by_name = m.get('SubmittedByName')

        return self

