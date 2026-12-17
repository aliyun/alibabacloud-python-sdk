# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class GetReleasedCustomerListResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.GetReleasedCustomerListResponseBodyData = None,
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
            temp_model = main_models.GetReleasedCustomerListResponseBodyData()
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

class GetReleasedCustomerListResponseBodyData(DaraModel):
    def __init__(
        self,
        list: List[main_models.GetReleasedCustomerListResponseBodyDataList] = None,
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
                temp_model = main_models.GetReleasedCustomerListResponseBodyDataList()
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

class GetReleasedCustomerListResponseBodyDataList(DaraModel):
    def __init__(
        self,
        actual_release_date: int = None,
        actual_release_reason: int = None,
        association_time: int = None,
        business_relation_type: int = None,
        cash_balance: str = None,
        customer_account: str = None,
        customer_classification: str = None,
        customer_pk: int = None,
        customer_rebate_type: int = None,
        follow_up_account_names: str = None,
        payment_notification_status: int = None,
        pending_invoice_amount: str = None,
        real_name: str = None,
        report_type: int = None,
    ):
        # The actual release time. The value is a millisecond timestamp.
        self.actual_release_date = actual_release_date
        # The actual release reason. Valid values:
        # - 2: No consumption in 60 days.
        # - 3: No consumption in the last 12 months.
        # - 4: No consumption in 90 days.
        # - 5: Consumption did not reach 10,000 CNY within 12 months after association.
        # - 6: Distribution relationship unbound through a ticket.
        # - 7: Customer account closed.
        # - 10: MaaS association consumption did not meet the standard within 30 days.
        # - 11: MaaS association consumption did not meet the standard within 60 days.
        self.actual_release_reason = actual_release_reason
        # The association time. The value is a millisecond timestamp.
        self.association_time = association_time
        # The account association type. Valid values:
        # - 1: Cloud association.
        # - 2: MaaS association.
        self.business_relation_type = business_relation_type
        # The cash balance of the account. The value is a string with two decimal places.
        self.cash_balance = cash_balance
        # The customer account.
        self.customer_account = customer_account
        # The customer classification at the time of release. Valid values:
        # - 1: Domestic channel.
        # - 2: Partner customer.
        # - 3: Customer associated after public pool open registration.
        # - 4: International customer.
        # - 5: Domestic direct sales.
        # - 6: Telesales.
        # - 7: Other.
        # - 8: Public pool.
        self.customer_classification = customer_classification
        # The account ID.
        self.customer_pk = customer_pk
        # The transaction mode. Valid values:
        # - 1: Domestic agency.
        # - 2: Domestic payment on behalf.
        self.customer_rebate_type = customer_rebate_type
        # The snapshot of the follow-up employee accounts. Multiple accounts are separated by commas.
        self.follow_up_account_names = follow_up_account_names
        # The payment delegation notification status. This parameter is empty for MaaS associations. Valid values:
        # - 0: Not pushed.
        # - 1: Pending effectiveness.
        # - 2: Effective.
        # - 3: Voided.
        self.payment_notification_status = payment_notification_status
        # The pending invoice amount. The value is a string with two decimal places.
        self.pending_invoice_amount = pending_invoice_amount
        # The real-name verification name.
        self.real_name = real_name
        # The report type. Valid values:
        # - 1: Purely new customer.
        # - 2: Public pool without consumption.
        # - 3: Opportunity report.
        # - 4: Public pool with consumption.
        # For MaaS associations, valid values are 1 (Purely new customer) and 2 (Existing account customer).
        self.report_type = report_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actual_release_date is not None:
            result['ActualReleaseDate'] = self.actual_release_date

        if self.actual_release_reason is not None:
            result['ActualReleaseReason'] = self.actual_release_reason

        if self.association_time is not None:
            result['AssociationTime'] = self.association_time

        if self.business_relation_type is not None:
            result['BusinessRelationType'] = self.business_relation_type

        if self.cash_balance is not None:
            result['CashBalance'] = self.cash_balance

        if self.customer_account is not None:
            result['CustomerAccount'] = self.customer_account

        if self.customer_classification is not None:
            result['CustomerClassification'] = self.customer_classification

        if self.customer_pk is not None:
            result['CustomerPk'] = self.customer_pk

        if self.customer_rebate_type is not None:
            result['CustomerRebateType'] = self.customer_rebate_type

        if self.follow_up_account_names is not None:
            result['FollowUpAccountNames'] = self.follow_up_account_names

        if self.payment_notification_status is not None:
            result['PaymentNotificationStatus'] = self.payment_notification_status

        if self.pending_invoice_amount is not None:
            result['PendingInvoiceAmount'] = self.pending_invoice_amount

        if self.real_name is not None:
            result['RealName'] = self.real_name

        if self.report_type is not None:
            result['ReportType'] = self.report_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActualReleaseDate') is not None:
            self.actual_release_date = m.get('ActualReleaseDate')

        if m.get('ActualReleaseReason') is not None:
            self.actual_release_reason = m.get('ActualReleaseReason')

        if m.get('AssociationTime') is not None:
            self.association_time = m.get('AssociationTime')

        if m.get('BusinessRelationType') is not None:
            self.business_relation_type = m.get('BusinessRelationType')

        if m.get('CashBalance') is not None:
            self.cash_balance = m.get('CashBalance')

        if m.get('CustomerAccount') is not None:
            self.customer_account = m.get('CustomerAccount')

        if m.get('CustomerClassification') is not None:
            self.customer_classification = m.get('CustomerClassification')

        if m.get('CustomerPk') is not None:
            self.customer_pk = m.get('CustomerPk')

        if m.get('CustomerRebateType') is not None:
            self.customer_rebate_type = m.get('CustomerRebateType')

        if m.get('FollowUpAccountNames') is not None:
            self.follow_up_account_names = m.get('FollowUpAccountNames')

        if m.get('PaymentNotificationStatus') is not None:
            self.payment_notification_status = m.get('PaymentNotificationStatus')

        if m.get('PendingInvoiceAmount') is not None:
            self.pending_invoice_amount = m.get('PendingInvoiceAmount')

        if m.get('RealName') is not None:
            self.real_name = m.get('RealName')

        if m.get('ReportType') is not None:
            self.report_type = m.get('ReportType')

        return self

