# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class GetCustomerBasicDetailResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.GetCustomerBasicDetailResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The details of the RAM permission denial.
        self.access_denied_detail = access_denied_detail
        # The result code.
        self.code = code
        # The basic details of the customer.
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
            temp_model = main_models.GetCustomerBasicDetailResponseBodyData()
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

class GetCustomerBasicDetailResponseBodyData(DaraModel):
    def __init__(
        self,
        association_time: int = None,
        business_relation_type: int = None,
        customer_account: str = None,
        customer_classification: str = None,
        customer_pk: int = None,
        customer_rebate_type: int = None,
        email: str = None,
        global_consumption_tag: str = None,
        maas_consumption_tag: str = None,
        payment_notification_status: int = None,
        phone: str = None,
        real_name: str = None,
        remark: str = None,
        report_type: int = None,
    ):
        # The association date. The value is a millisecond timestamp and is returned only for strong associations.
        self.association_time = association_time
        # The account association type. Valid values: 1: Cloud association. 2: MaaS association.
        self.business_relation_type = business_relation_type
        # The logon name.
        self.customer_account = customer_account
        # The customer classification. Valid values: 1: Domestic channel. 2: Partner customer. 3: Customer associated after public pool open reporting. 4: International customer. 5: Domestic direct sales. 6: Telesales. 7: Other. 8: Public pool.
        self.customer_classification = customer_classification
        # The account ID (customer UID).
        self.customer_pk = customer_pk
        # The transaction mode. Valid values: 1: Domestic agency. 2: Domestic payment delegation. This parameter is returned only for strong associations.
        self.customer_rebate_type = customer_rebate_type
        # The email address. This parameter is returned only when the association is strong and the account has a value.
        self.email = email
        # The global consumption tag. Valid values: Top customer, Key customer, Mid-tier customer, and Other customer. This parameter is returned only for cloud associations.
        self.global_consumption_tag = global_consumption_tag
        # The MaaS consumption tag. Valid values: MaaS key customer and MaaS other customer. This parameter is returned only for MaaS associations.
        self.maas_consumption_tag = maas_consumption_tag
        # The payment delegation notification status. Valid values: 0: Not pushed. 1: Pending effectiveness. 2: Effective. 3: Voided. This parameter is returned only for cloud associations.
        self.payment_notification_status = payment_notification_status
        # The secure phone number. This parameter is returned only when the association is strong and the account has a value.
        self.phone = phone
        # The real-name verification name.
        self.real_name = real_name
        # The remark. This field is not exposed externally.
        self.remark = remark
        # The report type. Valid values for cloud association: 1: Purely new. 2: Public pool without consumption. 3: Opportunity report. 4: Public pool with consumption. Valid values for MaaS association: 1: Purely new. 2: Existing account customer.
        self.report_type = report_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.association_time is not None:
            result['AssociationTime'] = self.association_time

        if self.business_relation_type is not None:
            result['BusinessRelationType'] = self.business_relation_type

        if self.customer_account is not None:
            result['CustomerAccount'] = self.customer_account

        if self.customer_classification is not None:
            result['CustomerClassification'] = self.customer_classification

        if self.customer_pk is not None:
            result['CustomerPk'] = self.customer_pk

        if self.customer_rebate_type is not None:
            result['CustomerRebateType'] = self.customer_rebate_type

        if self.email is not None:
            result['Email'] = self.email

        if self.global_consumption_tag is not None:
            result['GlobalConsumptionTag'] = self.global_consumption_tag

        if self.maas_consumption_tag is not None:
            result['MaasConsumptionTag'] = self.maas_consumption_tag

        if self.payment_notification_status is not None:
            result['PaymentNotificationStatus'] = self.payment_notification_status

        if self.phone is not None:
            result['Phone'] = self.phone

        if self.real_name is not None:
            result['RealName'] = self.real_name

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.report_type is not None:
            result['ReportType'] = self.report_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssociationTime') is not None:
            self.association_time = m.get('AssociationTime')

        if m.get('BusinessRelationType') is not None:
            self.business_relation_type = m.get('BusinessRelationType')

        if m.get('CustomerAccount') is not None:
            self.customer_account = m.get('CustomerAccount')

        if m.get('CustomerClassification') is not None:
            self.customer_classification = m.get('CustomerClassification')

        if m.get('CustomerPk') is not None:
            self.customer_pk = m.get('CustomerPk')

        if m.get('CustomerRebateType') is not None:
            self.customer_rebate_type = m.get('CustomerRebateType')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('GlobalConsumptionTag') is not None:
            self.global_consumption_tag = m.get('GlobalConsumptionTag')

        if m.get('MaasConsumptionTag') is not None:
            self.maas_consumption_tag = m.get('MaasConsumptionTag')

        if m.get('PaymentNotificationStatus') is not None:
            self.payment_notification_status = m.get('PaymentNotificationStatus')

        if m.get('Phone') is not None:
            self.phone = m.get('Phone')

        if m.get('RealName') is not None:
            self.real_name = m.get('RealName')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ReportType') is not None:
            self.report_type = m.get('ReportType')

        return self

