# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agency20250227 import models as main_models
from darabonba.model import DaraModel

class GetCustomerListResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        code: str = None,
        data: main_models.GetCustomerListResponseBodyData = None,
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
            temp_model = main_models.GetCustomerListResponseBodyData()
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

class GetCustomerListResponseBodyData(DaraModel):
    def __init__(
        self,
        list: List[main_models.GetCustomerListResponseBodyDataList] = None,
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
                temp_model = main_models.GetCustomerListResponseBodyDataList()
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

class GetCustomerListResponseBodyDataList(DaraModel):
    def __init__(
        self,
        association_time: int = None,
        business_relation_type: int = None,
        cash_balance: str = None,
        current_month_consumption_amount: str = None,
        customer_account: str = None,
        customer_classification: str = None,
        customer_pk: int = None,
        customer_rebate_type: int = None,
        follow_up_account_names: str = None,
        global_consumption_tag: str = None,
        is_new_customer: int = None,
        maas_consumption_tag: str = None,
        maas_library_type: int = None,
        payment_notification_status: int = None,
        pending_invoice_amount: str = None,
        plan_release_date: int = None,
        plan_release_reason: int = None,
        previous_month_consumption_amount: str = None,
        real_name: str = None,
        report_type: int = None,
    ):
        # The association time. The value is a millisecond timestamp.
        self.association_time = association_time
        # The account association type. Valid values:
        # - 1: Cloud association.
        # - 2: MaaS association.
        # For customers with both associations, two rows with the same UID may be returned.
        self.business_relation_type = business_relation_type
        # The cash balance of the account. The value is a string with two decimal places.
        self.cash_balance = cash_balance
        # The consumption amount in the current month. The value is a string with two decimal places. This parameter is empty for non-cloud associations.
        self.current_month_consumption_amount = current_month_consumption_amount
        # The customer account.
        self.customer_account = customer_account
        # The customer classification. This is mainly used to determine partner performance and commission calculations. Valid values:
        # - 1: Domestic channel.
        # - 2: Partner customer.
        # - 3: Customer associated after public pool open reporting.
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
        # The accounts of the staff members who follow up with the customer. Multiple accounts are separated by commas.
        self.follow_up_account_names = follow_up_account_names
        # The global consumption tag. Valid values: top customer, key customer, mid-tier customer, and other customer. This parameter is empty for non-cloud associations.
        self.global_consumption_tag = global_consumption_tag
        # Specifies whether the customer is a new customer. Valid values:
        # - 0: Not a new customer.
        # - 1: New customer.
        self.is_new_customer = is_new_customer
        # The MaaS consumption tag. Valid values: MaaS key customer and MaaS other customer. This parameter has a value only for MaaS associations.
        self.maas_consumption_tag = maas_consumption_tag
        # The pool type. Valid values:
        # - 1: Dynamic pool. Occupies a quota slot for the job. If the consumption target is met within 30 days after the partner and the customer associate, the customer is transferred to the locked pool and the quota slot is released.
        # - 2: Locked pool. Has no quota limit. If the consumption target is not met for 60 consecutive days, the system will dissociate the customer through Automatic deactivation.
        self.maas_library_type = maas_library_type
        # The payment-on-behalf notification status. Valid values:
        # - 0: Not pushed.
        # - 1: Pending to take effect.
        # - 2: In effect.
        # - 3: Voided.
        # This parameter is empty for MaaS associations.
        self.payment_notification_status = payment_notification_status
        # The pending invoice amount. The value is a string with two decimal places.
        self.pending_invoice_amount = pending_invoice_amount
        # The planned release time. The value is a millisecond timestamp.
        self.plan_release_date = plan_release_date
        # The reason for the planned release. Valid values:
        # - 2: No consumption for 60 days.
        # - 3: No consumption in the last 12 months.
        # - 4: No consumption for 90 days.
        # - 5: Consumption did not reach 10,000 CNY within 12 months of association.
        # - 6: Distribution relationship unbound through a ticket.
        # - 7: Customer account closed.
        # - 10: MaaS association consumption did not reach the standard within 30 days.
        # - 11: MaaS association consumption did not reach the standard within 60 days.
        self.plan_release_reason = plan_release_reason
        # The consumption amount in the previous month. The value is a string with two decimal places. This parameter is empty for non-cloud associations.
        self.previous_month_consumption_amount = previous_month_consumption_amount
        # The real name used for identity verification.
        self.real_name = real_name
        # The report type. Valid values:
        # - 1: Purely new.
        # - 2: Public pool without consumption.
        # - 3: Opportunity report.
        # - 4: Public pool with consumption.
        # For MaaS associations, valid values are:
        # - 1: Purely new.
        # - 2: Existing account customer.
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

        if self.cash_balance is not None:
            result['CashBalance'] = self.cash_balance

        if self.current_month_consumption_amount is not None:
            result['CurrentMonthConsumptionAmount'] = self.current_month_consumption_amount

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

        if self.global_consumption_tag is not None:
            result['GlobalConsumptionTag'] = self.global_consumption_tag

        if self.is_new_customer is not None:
            result['IsNewCustomer'] = self.is_new_customer

        if self.maas_consumption_tag is not None:
            result['MaasConsumptionTag'] = self.maas_consumption_tag

        if self.maas_library_type is not None:
            result['MaasLibraryType'] = self.maas_library_type

        if self.payment_notification_status is not None:
            result['PaymentNotificationStatus'] = self.payment_notification_status

        if self.pending_invoice_amount is not None:
            result['PendingInvoiceAmount'] = self.pending_invoice_amount

        if self.plan_release_date is not None:
            result['PlanReleaseDate'] = self.plan_release_date

        if self.plan_release_reason is not None:
            result['PlanReleaseReason'] = self.plan_release_reason

        if self.previous_month_consumption_amount is not None:
            result['PreviousMonthConsumptionAmount'] = self.previous_month_consumption_amount

        if self.real_name is not None:
            result['RealName'] = self.real_name

        if self.report_type is not None:
            result['ReportType'] = self.report_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssociationTime') is not None:
            self.association_time = m.get('AssociationTime')

        if m.get('BusinessRelationType') is not None:
            self.business_relation_type = m.get('BusinessRelationType')

        if m.get('CashBalance') is not None:
            self.cash_balance = m.get('CashBalance')

        if m.get('CurrentMonthConsumptionAmount') is not None:
            self.current_month_consumption_amount = m.get('CurrentMonthConsumptionAmount')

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

        if m.get('GlobalConsumptionTag') is not None:
            self.global_consumption_tag = m.get('GlobalConsumptionTag')

        if m.get('IsNewCustomer') is not None:
            self.is_new_customer = m.get('IsNewCustomer')

        if m.get('MaasConsumptionTag') is not None:
            self.maas_consumption_tag = m.get('MaasConsumptionTag')

        if m.get('MaasLibraryType') is not None:
            self.maas_library_type = m.get('MaasLibraryType')

        if m.get('PaymentNotificationStatus') is not None:
            self.payment_notification_status = m.get('PaymentNotificationStatus')

        if m.get('PendingInvoiceAmount') is not None:
            self.pending_invoice_amount = m.get('PendingInvoiceAmount')

        if m.get('PlanReleaseDate') is not None:
            self.plan_release_date = m.get('PlanReleaseDate')

        if m.get('PlanReleaseReason') is not None:
            self.plan_release_reason = m.get('PlanReleaseReason')

        if m.get('PreviousMonthConsumptionAmount') is not None:
            self.previous_month_consumption_amount = m.get('PreviousMonthConsumptionAmount')

        if m.get('RealName') is not None:
            self.real_name = m.get('RealName')

        if m.get('ReportType') is not None:
            self.report_type = m.get('ReportType')

        return self

