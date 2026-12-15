# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_bssopenapi20230930 import models as main_models
from darabonba.model import DaraModel

class ListConsumeDetailSummaryResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListConsumeDetailSummaryResponseBodyData] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The list of consumption bill summary records on the current page. An empty list is returned if no matching records are found within the query scope.
        self.data = data
        # The maximum number of records per page for this query. The actual number of returned records is determined by the number of elements in Data.
        self.max_results = max_results
        # The starting token for the next page. If a non-empty value is returned, pass it to the next request. An empty value indicates that the last page has been reached.
        self.next_token = next_token
        # The request ID for this API call. You can provide this ID when troubleshooting issues.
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
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.ListConsumeDetailSummaryResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListConsumeDetailSummaryResponseBodyData(DaraModel):
    def __init__(
        self,
        amount_after_discount: str = None,
        amount_after_subscription_deduction: str = None,
        billing_date: str = None,
        billing_formula: str = None,
        billing_item_code: str = None,
        billing_item_name: str = None,
        billing_month: str = None,
        charge_duration: str = None,
        charge_duration_unit: str = None,
        commodity_code: str = None,
        commodity_name: str = None,
        consume_type: str = None,
        coupon_deduction_amount: str = None,
        currency: str = None,
        discount_amount: str = None,
        gross_amount: str = None,
        instance_id: str = None,
        instance_name: str = None,
        instance_spec: str = None,
        line_item_id: str = None,
        line_item_type: str = None,
        list_price: str = None,
        list_price_unit: str = None,
        payable_amount: str = None,
        product_code: str = None,
        product_name: str = None,
        purchase_configuration: str = None,
        region: str = None,
        region_code: str = None,
        resource_id: str = None,
        resource_owner_account: str = None,
        resource_owner_account_id: str = None,
        resource_purchase_account: str = None,
        resource_purchase_account_id: str = None,
        service_entity: str = None,
        subscription_deduct_amount: str = None,
        subscription_deduct_gross_amount: str = None,
        usage: str = None,
        usage_unit: str = None,
    ):
        # The amount after discount. The amount after deducting the portion covered by the savings plan and the bill discounts. This amount still includes the portion that can be deducted by coupons.
        # 
        # Amount after discount (AmountAfterDiscount) = Gross amount (GrossAmount) - Gross amount deducted by the savings plan (SubscriptionDeductGrossAmount) - Discount amount (DiscountAmount).
        self.amount_after_discount = amount_after_discount
        # The amount after savings plan deduction. The remaining pay-as-you-go fees after deducting the list price of the portion covered by the savings plan from the gross amount.
        # 
        # Amount after savings plan deduction (AmountAfterSubscriptionDeduction) = Gross amount (GrossAmount) - Gross amount deducted by the savings plan (SubscriptionDeductGrossAmount).
        self.amount_after_subscription_deduction = amount_after_subscription_deduction
        # The billing date. The date when the user incurred consumption by using the cloud product. The API uses the YYYY-MM-DD format. This field may be empty when summarized by month.
        self.billing_date = billing_date
        # The billing formula. Describes how the list price of this record is calculated. The specific formula depends on the billing item.
        self.billing_formula = billing_formula
        # The billing item code, which identifies the billing item to which this cloud resource fee belongs. An example is the billing item code for the ECS instance type in the new bill.
        self.billing_item_code = billing_item_code
        # The billing item name, which is the name of the billing item to which this cloud resource fee belongs in the bill.
        self.billing_item_name = billing_item_name
        # The billing month. Corresponds to the billing month listed in the contract. The API uses the YYYY-MM format.
        self.billing_month = billing_month
        # The duration. The duration involved in billing when purchasing or using the cloud product. If duration deduction occurs, the value is the duration before deduction minus the deducted duration. This field has a value only when the billing formula includes duration.
        self.charge_duration = charge_duration
        # The duration unit, which indicates the time unit used to measure ChargeDuration, such as hours or days.
        self.charge_duration_unit = charge_duration_unit
        # The commodity code, used to uniquely identify the specific commodity sold under the cloud product.
        self.commodity_code = commodity_code
        # The commodity name, which is the specific commodity name corresponding to CommodityCode under the cloud product.
        self.commodity_name = commodity_name
        # The transaction type. Indicates the transaction that generated the bill, including new purchase, renewal, downgrade, upgrade, unsubscription, exchange, fixed-fee installment, pay-as-you-go, and adjustment. For example, the transaction type for pay-as-you-go products is pay-as-you-go, and a subscription order that is refunded after payment corresponds to unsubscription.
        self.consume_type = consume_type
        # The coupon deduction amount. The amount deducted by using coupons in the bill. This portion of the amount cannot be invoiced.
        self.coupon_deduction_amount = coupon_deduction_amount
        # The pricing currency. The currency used for the list price. For example, CNY indicates Chinese Yuan.
        self.currency = currency
        # The discount amount. The total amount of discounts enjoyed by this bill, including official website discounts and contract discounts.
        self.discount_amount = discount_amount
        # The gross amount. The total amount calculated based on the list price, according to the resource configuration selected by the user and the corresponding billing formula.
        self.gross_amount = gross_amount
        # The instance ID (billing granularity). Identifies the instance used by the cloud product to collect and aggregate fees. The billing granularity varies by product. If it is inconsistent with the resource management granularity, fees must be split to reconcile based on actual resources.
        self.instance_id = instance_id
        # The resource name. The custom name set by the user for the cloud resource, which is displayed as Resource Name in the bill details.
        self.instance_name = instance_name
        # The specification. Describes the specification corresponding to the billing item in the bill, such as the instance type of ECS.
        self.instance_spec = instance_spec
        # The bill line item ID, used to identify the record in this summary. For examples, refer to the truncated format of the bill detail ID in the Help Center. The actual value is subject to the API response.
        self.line_item_id = line_item_id
        # The fee type. Indicates the cause of the fee. For example, subscription prepaid fees correspond to the subscription payment made when placing an order, subscription postpaid fees correspond to the postpaid portion of a subscription, and subscription unsubscription fees correspond to refunds. Pay-as-you-go fees for cloud resources are generated based on actual usage within the billing cycle. Adjustment fees, rounding fees, minimum commitment and capping fees, and commission fees correspond to bill adjustments, settlement differences, contract agreements, and platform commissions, respectively.
        self.line_item_type = line_item_type
        # The list price. The list unit price of the commodity, priced according to the price unit specified by ListPriceUnit.
        self.list_price = list_price
        # The price unit. Describes the unit used to price the list price. For example, CNY/instance/hour indicates the list price for running one instance for one hour.
        self.list_price_unit = list_price_unit
        # <props="china">The payable amount (tax-inclusive): the actual amount payable by the user after enjoying savings plan deductions, discounts, and coupon deductions.
        # 
        # Payable amount = Gross amount (GrossAmount) - Gross amount deducted by the savings plan (SubscriptionDeductGrossAmount) - Discount amount (DiscountAmount) - Coupon deduction amount (CouponDeductionAmount).
        # <props="intl">The payable amount: the actual amount payable by the user after enjoying savings plan deductions, discounts, and coupon deductions. Taxes are listed separately as an independent fee type, so the payable amount in a single bill line is tax-exclusive.
        # 
        # Payable amount = Gross amount (GrossAmount) - Gross amount deducted by the savings plan (SubscriptionDeductGrossAmount) - Discount amount (DiscountAmount) - Coupon deduction amount (CouponDeductionAmount).
        self.payable_amount = payable_amount
        # The product code, used to uniquely identify the Alibaba Cloud product to which the fee belongs.
        self.product_code = product_code
        # The product name, which is the name of the cloud product corresponding to ProductCode in the bill.
        self.product_name = product_name
        # The purchase configuration. Describes the configuration adopted when this billing item is billed, such as the selected instance type.
        self.purchase_configuration = purchase_configuration
        # The region. For products deployed by region, this indicates the region selected when placing the order.
        self.region = region
        # The region code. The code of the logical region where the cloud resource is located. For example, the code for Beijing is cn-beijing, and the code for Shanghai is cn-shanghai.
        self.region_code = region_code
        # The resource ID. The unique identity that the cloud product or service will allocate during resource allocation for a specific resource, used to locate the actually used resource.
        self.resource_id = resource_id
        # The resource ownership account. The name of the account that actually uses the resource instance, which may be different from the account that purchased the resource.
        self.resource_owner_account = resource_owner_account
        # The resource ownership account ID. The identity of the account that actually uses the resource instance. The purchaser and the user can be different accounts.
        self.resource_owner_account_id = resource_owner_account_id
        # The account that purchased the resource. The name of the Alibaba Cloud account used to purchase the resource instance.
        self.resource_purchase_account = resource_purchase_account
        # The ID of the account that purchased the resource. Identifies the Alibaba Cloud account that purchased the resource instance.
        self.resource_purchase_account_id = resource_purchase_account_id
        # The service entity. The name of the company that provides the cloud product or service. Different products may be provided by different companies.
        self.service_entity = service_entity
        # The savings plan deduction amount. The committed amount actually consumed by the savings plan to cover this pay-as-you-go fee, calculated based on the savings plan discount.
        self.subscription_deduct_amount = subscription_deduct_amount
        # The gross amount deducted by the savings plan. The amount of pay-as-you-go resource fees covered by the savings plan, converted based on the original list price of the resources.
        self.subscription_deduct_gross_amount = subscription_deduct_gross_amount
        # The usage. The actual quantity involved in billing after purchasing or using the cloud product. If usage is deducted by using a resource plan or free quota, the value is the usage before deduction minus the deducted usage.
        self.usage = usage
        # The usage unit, which indicates the unit of measurement used for Usage. For example, when measured by the number of instances, the unit is instance.
        self.usage_unit = usage_unit

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.amount_after_discount is not None:
            result['AmountAfterDiscount'] = self.amount_after_discount

        if self.amount_after_subscription_deduction is not None:
            result['AmountAfterSubscriptionDeduction'] = self.amount_after_subscription_deduction

        if self.billing_date is not None:
            result['BillingDate'] = self.billing_date

        if self.billing_formula is not None:
            result['BillingFormula'] = self.billing_formula

        if self.billing_item_code is not None:
            result['BillingItemCode'] = self.billing_item_code

        if self.billing_item_name is not None:
            result['BillingItemName'] = self.billing_item_name

        if self.billing_month is not None:
            result['BillingMonth'] = self.billing_month

        if self.charge_duration is not None:
            result['ChargeDuration'] = self.charge_duration

        if self.charge_duration_unit is not None:
            result['ChargeDurationUnit'] = self.charge_duration_unit

        if self.commodity_code is not None:
            result['CommodityCode'] = self.commodity_code

        if self.commodity_name is not None:
            result['CommodityName'] = self.commodity_name

        if self.consume_type is not None:
            result['ConsumeType'] = self.consume_type

        if self.coupon_deduction_amount is not None:
            result['CouponDeductionAmount'] = self.coupon_deduction_amount

        if self.currency is not None:
            result['Currency'] = self.currency

        if self.discount_amount is not None:
            result['DiscountAmount'] = self.discount_amount

        if self.gross_amount is not None:
            result['GrossAmount'] = self.gross_amount

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.instance_spec is not None:
            result['InstanceSpec'] = self.instance_spec

        if self.line_item_id is not None:
            result['LineItemId'] = self.line_item_id

        if self.line_item_type is not None:
            result['LineItemType'] = self.line_item_type

        if self.list_price is not None:
            result['ListPrice'] = self.list_price

        if self.list_price_unit is not None:
            result['ListPriceUnit'] = self.list_price_unit

        if self.payable_amount is not None:
            result['PayableAmount'] = self.payable_amount

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        if self.product_name is not None:
            result['ProductName'] = self.product_name

        if self.purchase_configuration is not None:
            result['PurchaseConfiguration'] = self.purchase_configuration

        if self.region is not None:
            result['Region'] = self.region

        if self.region_code is not None:
            result['RegionCode'] = self.region_code

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_account_id is not None:
            result['ResourceOwnerAccountId'] = self.resource_owner_account_id

        if self.resource_purchase_account is not None:
            result['ResourcePurchaseAccount'] = self.resource_purchase_account

        if self.resource_purchase_account_id is not None:
            result['ResourcePurchaseAccountId'] = self.resource_purchase_account_id

        if self.service_entity is not None:
            result['ServiceEntity'] = self.service_entity

        if self.subscription_deduct_amount is not None:
            result['SubscriptionDeductAmount'] = self.subscription_deduct_amount

        if self.subscription_deduct_gross_amount is not None:
            result['SubscriptionDeductGrossAmount'] = self.subscription_deduct_gross_amount

        if self.usage is not None:
            result['Usage'] = self.usage

        if self.usage_unit is not None:
            result['UsageUnit'] = self.usage_unit

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AmountAfterDiscount') is not None:
            self.amount_after_discount = m.get('AmountAfterDiscount')

        if m.get('AmountAfterSubscriptionDeduction') is not None:
            self.amount_after_subscription_deduction = m.get('AmountAfterSubscriptionDeduction')

        if m.get('BillingDate') is not None:
            self.billing_date = m.get('BillingDate')

        if m.get('BillingFormula') is not None:
            self.billing_formula = m.get('BillingFormula')

        if m.get('BillingItemCode') is not None:
            self.billing_item_code = m.get('BillingItemCode')

        if m.get('BillingItemName') is not None:
            self.billing_item_name = m.get('BillingItemName')

        if m.get('BillingMonth') is not None:
            self.billing_month = m.get('BillingMonth')

        if m.get('ChargeDuration') is not None:
            self.charge_duration = m.get('ChargeDuration')

        if m.get('ChargeDurationUnit') is not None:
            self.charge_duration_unit = m.get('ChargeDurationUnit')

        if m.get('CommodityCode') is not None:
            self.commodity_code = m.get('CommodityCode')

        if m.get('CommodityName') is not None:
            self.commodity_name = m.get('CommodityName')

        if m.get('ConsumeType') is not None:
            self.consume_type = m.get('ConsumeType')

        if m.get('CouponDeductionAmount') is not None:
            self.coupon_deduction_amount = m.get('CouponDeductionAmount')

        if m.get('Currency') is not None:
            self.currency = m.get('Currency')

        if m.get('DiscountAmount') is not None:
            self.discount_amount = m.get('DiscountAmount')

        if m.get('GrossAmount') is not None:
            self.gross_amount = m.get('GrossAmount')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('InstanceSpec') is not None:
            self.instance_spec = m.get('InstanceSpec')

        if m.get('LineItemId') is not None:
            self.line_item_id = m.get('LineItemId')

        if m.get('LineItemType') is not None:
            self.line_item_type = m.get('LineItemType')

        if m.get('ListPrice') is not None:
            self.list_price = m.get('ListPrice')

        if m.get('ListPriceUnit') is not None:
            self.list_price_unit = m.get('ListPriceUnit')

        if m.get('PayableAmount') is not None:
            self.payable_amount = m.get('PayableAmount')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        if m.get('ProductName') is not None:
            self.product_name = m.get('ProductName')

        if m.get('PurchaseConfiguration') is not None:
            self.purchase_configuration = m.get('PurchaseConfiguration')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('RegionCode') is not None:
            self.region_code = m.get('RegionCode')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerAccountId') is not None:
            self.resource_owner_account_id = m.get('ResourceOwnerAccountId')

        if m.get('ResourcePurchaseAccount') is not None:
            self.resource_purchase_account = m.get('ResourcePurchaseAccount')

        if m.get('ResourcePurchaseAccountId') is not None:
            self.resource_purchase_account_id = m.get('ResourcePurchaseAccountId')

        if m.get('ServiceEntity') is not None:
            self.service_entity = m.get('ServiceEntity')

        if m.get('SubscriptionDeductAmount') is not None:
            self.subscription_deduct_amount = m.get('SubscriptionDeductAmount')

        if m.get('SubscriptionDeductGrossAmount') is not None:
            self.subscription_deduct_gross_amount = m.get('SubscriptionDeductGrossAmount')

        if m.get('Usage') is not None:
            self.usage = m.get('Usage')

        if m.get('UsageUnit') is not None:
            self.usage_unit = m.get('UsageUnit')

        return self

