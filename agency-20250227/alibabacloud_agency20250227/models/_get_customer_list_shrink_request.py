# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetCustomerListShrinkRequest(DaraModel):
    def __init__(
        self,
        business_relation_type: int = None,
        cash_balance_max: float = None,
        cash_balance_min: float = None,
        customer_account: str = None,
        customer_classification: str = None,
        customer_pk: int = None,
        customer_rebate_type: int = None,
        global_consumption_tag_shrink: str = None,
        is_new_customer: int = None,
        maas_consumption_tag_shrink: str = None,
        maas_library_type: int = None,
        page_num: int = None,
        page_size: int = None,
        payment_notification_status: int = None,
        pending_invoice_amount_max: float = None,
        pending_invoice_amount_min: float = None,
        plan_release_date_end: int = None,
        plan_release_date_start: int = None,
        plan_release_reason: int = None,
        real_name: str = None,
        report_type: int = None,
    ):
        # The account association type. Valid values:
        # - 3: Cloud association only.
        # - 4: MaaS association only.
        # - 5: Dual association.
        self.business_relation_type = business_relation_type
        # The maximum cash balance of the account.
        self.cash_balance_max = cash_balance_max
        # The minimum cash balance of the account.
        self.cash_balance_min = cash_balance_min
        # The customer account.
        self.customer_account = customer_account
        # The customer classification. This is mainly used to determine partner performance and commission calculations. Valid values:
        # - 1: Domestic channel.
        # - 2: Partner customer.
        # - 3: Customer associated after public pool open report.
        # - 4: International customer.
        # - 5: Domestic direct sales.
        # - 6: Telesales.
        # - 7: Other.
        # - 8: Public pool.
        self.customer_classification = customer_classification
        # The account ID of the customer.
        self.customer_pk = customer_pk
        # The transaction mode. Valid values:
        # - 1: Domestic agency.
        # - 2: Domestic payment on behalf.
        self.customer_rebate_type = customer_rebate_type
        # The global consumption tags. Multiple values are supported. Pass the Chinese tags. Valid values: 头部客户, 重点客户, 腰部客户, and 其他客户.
        self.global_consumption_tag_shrink = global_consumption_tag_shrink
        # Specifies whether the customer is a new customer. Valid values:
        # - 0: Not a new customer.
        # - 1: New customer.
        self.is_new_customer = is_new_customer
        # The MaaS consumption tags. Multiple values are supported. Pass the Chinese tags. Valid values: MaaS重点 and MaaS其他.
        self.maas_consumption_tag_shrink = maas_consumption_tag_shrink
        # The library to which you associate the MaaS customer. Valid values:
        # - 1: Dynamic library. Occupies a capacity slot for job personnel. If the consumption reaches the standard within 30 days after you associate the customer, the customer is transferred to the locked library and the capacity slot is released.
        # - 2: Locked library. Has no capacity limit. If the consumption fails to reach the standard for 60 consecutive days, the customer is automatically dissociated.
        self.maas_library_type = maas_library_type
        # The page number. Pages start from 1. Default value: 1.
        # 
        # This parameter is required.
        self.page_num = page_num
        # The number of entries per page. Default value: 10. Maximum value: 20.
        self.page_size = page_size
        # The notification status for payment on behalf. Valid values:
        # - 0: Not pushed.
        # - 1: Pending to take effect.
        # - 2: In effect.
        # - 3: Voided.
        self.payment_notification_status = payment_notification_status
        # The maximum pending invoice amount.
        self.pending_invoice_amount_max = pending_invoice_amount_max
        # The minimum pending invoice amount.
        self.pending_invoice_amount_min = pending_invoice_amount_min
        # The end time of the planned release. The value is a millisecond timestamp.
        self.plan_release_date_end = plan_release_date_end
        # The start time of the planned release. The value is a millisecond timestamp and cannot be later than the end time.
        self.plan_release_date_start = plan_release_date_start
        # The planned release reason. Valid values:
        # - 2: No consumption for 60 days.
        # - 3: No consumption in the last 12 months.
        # - 4: No consumption for 90 days.
        # - 5: Consumption did not reach 10,000 CNY within 12 months of association.
        # - 6: Distribution relationship unbound through a ticket.
        # - 7: Customer account closed.
        # - 10: MaaS association consumption did not reach the standard within 30 days.
        # - 11: MaaS association consumption did not reach the standard within 60 days.
        self.plan_release_reason = plan_release_reason
        # The real-name authentication name.
        self.real_name = real_name
        # The report type. Valid values:
        # - 1: Purely new.
        # - 2: Public pool without consumption.
        # - 3: Opportunity report.
        # - 4: Public pool with consumption.
        # For MaaS associations, the valid values are:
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
        if self.business_relation_type is not None:
            result['BusinessRelationType'] = self.business_relation_type

        if self.cash_balance_max is not None:
            result['CashBalanceMax'] = self.cash_balance_max

        if self.cash_balance_min is not None:
            result['CashBalanceMin'] = self.cash_balance_min

        if self.customer_account is not None:
            result['CustomerAccount'] = self.customer_account

        if self.customer_classification is not None:
            result['CustomerClassification'] = self.customer_classification

        if self.customer_pk is not None:
            result['CustomerPk'] = self.customer_pk

        if self.customer_rebate_type is not None:
            result['CustomerRebateType'] = self.customer_rebate_type

        if self.global_consumption_tag_shrink is not None:
            result['GlobalConsumptionTag'] = self.global_consumption_tag_shrink

        if self.is_new_customer is not None:
            result['IsNewCustomer'] = self.is_new_customer

        if self.maas_consumption_tag_shrink is not None:
            result['MaasConsumptionTag'] = self.maas_consumption_tag_shrink

        if self.maas_library_type is not None:
            result['MaasLibraryType'] = self.maas_library_type

        if self.page_num is not None:
            result['PageNum'] = self.page_num

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.payment_notification_status is not None:
            result['PaymentNotificationStatus'] = self.payment_notification_status

        if self.pending_invoice_amount_max is not None:
            result['PendingInvoiceAmountMax'] = self.pending_invoice_amount_max

        if self.pending_invoice_amount_min is not None:
            result['PendingInvoiceAmountMin'] = self.pending_invoice_amount_min

        if self.plan_release_date_end is not None:
            result['PlanReleaseDateEnd'] = self.plan_release_date_end

        if self.plan_release_date_start is not None:
            result['PlanReleaseDateStart'] = self.plan_release_date_start

        if self.plan_release_reason is not None:
            result['PlanReleaseReason'] = self.plan_release_reason

        if self.real_name is not None:
            result['RealName'] = self.real_name

        if self.report_type is not None:
            result['ReportType'] = self.report_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessRelationType') is not None:
            self.business_relation_type = m.get('BusinessRelationType')

        if m.get('CashBalanceMax') is not None:
            self.cash_balance_max = m.get('CashBalanceMax')

        if m.get('CashBalanceMin') is not None:
            self.cash_balance_min = m.get('CashBalanceMin')

        if m.get('CustomerAccount') is not None:
            self.customer_account = m.get('CustomerAccount')

        if m.get('CustomerClassification') is not None:
            self.customer_classification = m.get('CustomerClassification')

        if m.get('CustomerPk') is not None:
            self.customer_pk = m.get('CustomerPk')

        if m.get('CustomerRebateType') is not None:
            self.customer_rebate_type = m.get('CustomerRebateType')

        if m.get('GlobalConsumptionTag') is not None:
            self.global_consumption_tag_shrink = m.get('GlobalConsumptionTag')

        if m.get('IsNewCustomer') is not None:
            self.is_new_customer = m.get('IsNewCustomer')

        if m.get('MaasConsumptionTag') is not None:
            self.maas_consumption_tag_shrink = m.get('MaasConsumptionTag')

        if m.get('MaasLibraryType') is not None:
            self.maas_library_type = m.get('MaasLibraryType')

        if m.get('PageNum') is not None:
            self.page_num = m.get('PageNum')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PaymentNotificationStatus') is not None:
            self.payment_notification_status = m.get('PaymentNotificationStatus')

        if m.get('PendingInvoiceAmountMax') is not None:
            self.pending_invoice_amount_max = m.get('PendingInvoiceAmountMax')

        if m.get('PendingInvoiceAmountMin') is not None:
            self.pending_invoice_amount_min = m.get('PendingInvoiceAmountMin')

        if m.get('PlanReleaseDateEnd') is not None:
            self.plan_release_date_end = m.get('PlanReleaseDateEnd')

        if m.get('PlanReleaseDateStart') is not None:
            self.plan_release_date_start = m.get('PlanReleaseDateStart')

        if m.get('PlanReleaseReason') is not None:
            self.plan_release_reason = m.get('PlanReleaseReason')

        if m.get('RealName') is not None:
            self.real_name = m.get('RealName')

        if m.get('ReportType') is not None:
            self.report_type = m.get('ReportType')

        return self

