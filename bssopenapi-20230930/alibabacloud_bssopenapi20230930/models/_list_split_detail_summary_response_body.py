# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_bssopenapi20230930 import models as main_models
from darabonba.model import DaraModel

class ListSplitDetailSummaryResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.ListSplitDetailSummaryResponseBodyData] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
    ):
        # The split bill summary records on the current page. Each record corresponds to a split bill summary result at the selected daily or monthly granularity.
        self.data = data
        # The maximum number of records returned per page for this query.
        self.max_results = max_results
        # The pagination cursor for the next page. An empty value indicates that the last page has been reached.
        self.next_token = next_token
        # The unique identifier for this API request. You can provide this value when troubleshooting issues.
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
                temp_model = main_models.ListSplitDetailSummaryResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListSplitDetailSummaryResponseBodyData(DaraModel):
    def __init__(
        self,
        amount_after_discount: str = None,
        amount_after_subscription_deduction: str = None,
        billing_date: str = None,
        billing_item_code: str = None,
        billing_item_name: str = None,
        billing_month: str = None,
        charge_duration: str = None,
        charge_duration_unit: str = None,
        commodity_code: str = None,
        commodity_name: str = None,
        consume_type: str = None,
        cost_categories: str = None,
        cost_center: str = None,
        coupon_deduction_amount: str = None,
        currency: str = None,
        discount_amount: str = None,
        gross_amount: str = None,
        instance_id: str = None,
        instance_spec: str = None,
        internet_ip: str = None,
        intranet_ip: str = None,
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
        resource_group: str = None,
        resource_id: str = None,
        resource_name: str = None,
        resource_owner_account: str = None,
        resource_owner_account_id: str = None,
        resource_purchase_account: str = None,
        resource_purchase_account_id: str = None,
        resource_tag: str = None,
        service_entity: str = None,
        split_item_id: str = None,
        split_item_name: str = None,
        subscription_deduct_amount: str = None,
        subscription_deduct_gross_amount: str = None,
        usage: str = None,
        usage_unit: str = None,
        zone: str = None,
    ):
        # The amount after discount. The amount after deducting the subscription-covered portion and bill discounts, which still includes the portion that can be offset by coupons.
        # Amount after discount (AmountAfterDiscount) = Gross amount (GrossAmount) - Subscription deducted gross amount (SubscriptionDeductGrossAmount) - Discount amount (DiscountAmount).
        self.amount_after_discount = amount_after_discount
        # The amount after subscription deduction. The remaining pay-as-you-go costs after deducting the gross amount of the subscription-covered portion from the total gross amount.
        # Amount after subscription deduction (AmountAfterSubscriptionDeduction) = Gross amount (GrossAmount) - Subscription deducted gross amount (SubscriptionDeductGrossAmount).
        # In the example, the 5 CNY pay-as-you-go costs are fully covered by the savings plan, leaving 0 CNY.
        self.amount_after_subscription_deduction = amount_after_subscription_deduction
        # The billing date. The date when the customer incurred consumption by using cloud products. For daily summaries, this value is returned in the yyyy-MM-dd format. For example, August 6, 2025 is returned as 2025-08-06.
        self.billing_date = billing_date
        # The billing item code. Identifies the specific item within a commodity that incurred the cost. In the new version of bills, the billing item code for the instance type of the ecs commodity is instance_type.
        self.billing_item_code = billing_item_code
        # The billing item name. Indicates the specific charge item to which this cloud resource cost belongs, such as the instance type of ECS.
        self.billing_item_name = billing_item_name
        # The billing month. The month to which the bill belongs as listed in the contract. The API returns this value in the yyyy-MM format. For example, August 2025 is returned as 2025-08.
        self.billing_month = billing_month
        # The charge duration. The duration used for billing when purchasing or using a cloud product. If benefits such as reserved instances are used to offset the duration, the billed duration is equal to the original duration minus the offset duration.
        self.charge_duration = charge_duration
        # The charge duration unit. Used to interpret the value of ChargeDuration. For example, 1 hour corresponds to the value 1 and the unit Hour.
        self.charge_duration_unit = charge_duration_unit
        # The commodity code. Identifies a specific commodity sold under a cloud product. For example, the Elastic Compute Service product also includes the snapshot commodity with the code snapshot.
        self.commodity_code = commodity_code
        # The commodity name. The name of the commodity sold, corresponding to CommodityCode. For example, when the commodity code is snapshot, the commodity name is snapshot.
        self.commodity_name = commodity_name
        # The transaction type. Subscription orders can correspond to new purchases, renewals, downgrades, upgrades, unsubscriptions, or exchanges. Pay-as-you-go corresponds to postpayment. Increases or decreases to historical bills correspond to adjustments. Installment services can correspond to fixed-fee installments.
        self.consume_type = consume_type
        # The cost category. Records the name and value of the cost category that this cost hits, returned as a string. The example indicates that this cost is classified under the "Business line" category as "Retail".
        self.cost_categories = cost_categories
        # The financial unit. A cost classification unit maintained by the customer that can be used to aggregate split bill costs by department or project.
        self.cost_center = cost_center
        # The coupon deduction amount. The amount offset by coupons for this bill. This amount cannot be used for invoicing.
        self.coupon_deduction_amount = coupon_deduction_amount
        # The currency. The currency used for the list price. CNY indicates Chinese Yuan.
        self.currency = currency
        # The discount amount. The total amount of discounts enjoyed by this bill, including website discounts and contract discounts. The coupon deduction amount is separately listed in CouponDeductionAmount.
        self.discount_amount = discount_amount
        # The gross amount. The total cost calculated based on the list price of the resource configuration selected by the customer. In the savings plan example in the documentation, 5 instances run for 1 hour each, and the list price is 1 CNY per instance per hour, resulting in a total gross amount of 5 CNY.
        self.gross_amount = gross_amount
        # The instance ID (billing granularity). The cloud product aggregates costs based on this object. The billing granularity varies across products. If the billing object is inconsistent with the resource granularity managed by the enterprise, costs can be further aggregated by attached resource.
        self.instance_id = instance_id
        # The instance specification. Indicates the cloud resource specification corresponding to this billing item. For example, ecs.g6.xlarge is an instance type of ECS.
        self.instance_spec = instance_spec
        # The public IP address. The public IP address of the cloud resource corresponding to the bill.
        self.internet_ip = internet_ip
        # The private IP address. The private IP address of the cloud resource corresponding to the bill.
        self.intranet_ip = intranet_ip
        # The split bill summary record ID. Used to identify a record in the current daily or monthly summary results.
        self.line_item_id = line_item_id
        # The line item type. Indicates the cause of the cost. Subscription prepaid costs are incurred when paying for subscription, resource plan, or savings plan orders. Subscription postpaid costs correspond to the postpaid portion of a subscription. Subscription unsubscription costs correspond to refunds for unsubscriptions. Pay-as-you-go costs for cloud resources are incurred based on the actual usage within a billing cycle. Other types include adjustment costs, rounding costs, guaranteed minimum and capped maximum costs, and commission costs.
        self.line_item_type = line_item_type
        # The list price. The list unit price applicable to the commodity billing item. For example, when ECS is priced by instance and by hour, this field indicates the list unit price per instance per hour.
        self.list_price = list_price
        # The price unit. The pricing unit of the list price, corresponding to the usage and duration units of the billing item.
        self.list_price_unit = list_price_unit
        # <props="china">The payable amount (tax-inclusive): The actual amount payable by the user after enjoying subscription deductions, discounts, and coupon deductions.
        # Payable amount = Gross amount (GrossAmount) - Subscription deducted gross amount (SubscriptionDeductGrossAmount) - Discount amount (DiscountAmount) - Coupon deduction amount (CouponDeductionAmount).
        # <props="intl">The payable amount: The actual amount payable by the user after enjoying subscription deductions, discounts, and coupon deductions. Taxes are listed separately as an independent line item type, so the payable amount in a single bill line is tax-exclusive.
        # Payable amount = Gross amount (GrossAmount) - Subscription deducted gross amount (SubscriptionDeductGrossAmount) - Discount amount (DiscountAmount) - Coupon deduction amount (CouponDeductionAmount).
        self.payable_amount = payable_amount
        # The product code. Identifies the Alibaba Cloud product that incurred the cost. Under a product, costs can also be verified by specific commodity and billing item.
        self.product_code = product_code
        # The product name. The name of the cloud product corresponding to ProductCode.
        self.product_name = product_name
        # The purchase configuration. Describes the configuration adopted for the current billing item, such as the vCPU and memory combination corresponding to the instance type.
        self.purchase_configuration = purchase_configuration
        # The region. The region selected when placing an order for a product deployed across regions, corresponding to RegionCode.
        self.region = region
        # The region code. The standard code of the logical region to which the cloud resource belongs. For example, cn-beijing indicates China (Beijing), and cn-shanghai indicates China (Shanghai).
        self.region_code = region_code
        # The resource group. The group specified by the customer for the cloud resource in the Resource Management console.
        self.resource_group = resource_group
        # The resource ID. The identifier used to uniquely identify the resource in the cloud product, allowing customers to verify costs by actual cloud resource.
        self.resource_id = resource_id
        # The resource name. The name set by the customer for the cloud resource, which can be used to identify the resource in the bill.
        self.resource_name = resource_name
        # The resource ownership account. The name of the account that actually uses the cloud resource instance, corresponding to ResourceOwnerAccountId.
        self.resource_owner_account = resource_owner_account
        # The ID of the resource ownership account. The identity of the account that actually uses the cloud resource instance, which can be different from the ID of the account that purchased the instance.
        self.resource_owner_account_id = resource_owner_account_id
        # The account that purchased the resource. The name of the Alibaba Cloud account that purchased the cloud resource instance, corresponding to ResourcePurchaseAccountId.
        self.resource_purchase_account = resource_purchase_account
        # The ID of the account that purchased the resource. Identifies the Alibaba Cloud account that purchased the cloud resource instance.
        self.resource_purchase_account_id = resource_purchase_account_id
        # The resource tag. The key-value pair added by the customer to the cloud resource. In the example, the tag key is department and the tag value is R&D.
        self.resource_tag = resource_tag
        # The service entity. The company that provides the product or service listed in the bill. The service entity may vary for different products.
        self.service_entity = service_entity
        # The ID of the attached resource. The identity of the specific object to which the cost is split. When bills are split by OSS bucket, this field returns the identity of the corresponding bucket. When bills are split by elastic IP address (EIP) under an Internet Shared Bandwidth, this field returns the identity of the corresponding EIP.
        self.split_item_id = split_item_id
        # The name of the attached resource. The name of the specific object to which this cost is split. For example, when Object Storage Service (OSS) splits bills by bucket, this field returns the name of the corresponding bucket.
        self.split_item_name = split_item_name
        # The subscription deducted amount. The committed spend actually consumed by the savings plan to cover pay-as-you-go costs. In the example, the 5 CNY list price is offset at a 40% rate, consuming 2 CNY of the committed spend.
        self.subscription_deduct_amount = subscription_deduct_amount
        # The subscription deducted gross amount. The pay-as-you-go resource costs covered by the savings plan are valued at the list price. In the documentation example, 5 instances run for 1 hour each, and the list price is 1 CNY per instance per hour, resulting in a total deducted gross amount of 5 CNY.
        self.subscription_deduct_gross_amount = subscription_deduct_gross_amount
        # The usage. The actual quantity entered into the billing formula after purchasing or using a cloud product. When resource plans or free quotas are used to offset the usage, the billed usage is equal to the original usage minus the offset usage.
        self.usage = usage
        # The usage unit. Used to interpret the value of Usage. The specific unit varies depending on the billing item.
        self.usage_unit = usage_unit
        # The zone. The specific zone within the region where the cloud resource is deployed.
        self.zone = zone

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

        if self.cost_categories is not None:
            result['CostCategories'] = self.cost_categories

        if self.cost_center is not None:
            result['CostCenter'] = self.cost_center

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

        if self.instance_spec is not None:
            result['InstanceSpec'] = self.instance_spec

        if self.internet_ip is not None:
            result['InternetIp'] = self.internet_ip

        if self.intranet_ip is not None:
            result['IntranetIp'] = self.intranet_ip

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

        if self.resource_group is not None:
            result['ResourceGroup'] = self.resource_group

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.resource_name is not None:
            result['ResourceName'] = self.resource_name

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_account_id is not None:
            result['ResourceOwnerAccountId'] = self.resource_owner_account_id

        if self.resource_purchase_account is not None:
            result['ResourcePurchaseAccount'] = self.resource_purchase_account

        if self.resource_purchase_account_id is not None:
            result['ResourcePurchaseAccountId'] = self.resource_purchase_account_id

        if self.resource_tag is not None:
            result['ResourceTag'] = self.resource_tag

        if self.service_entity is not None:
            result['ServiceEntity'] = self.service_entity

        if self.split_item_id is not None:
            result['SplitItemId'] = self.split_item_id

        if self.split_item_name is not None:
            result['SplitItemName'] = self.split_item_name

        if self.subscription_deduct_amount is not None:
            result['SubscriptionDeductAmount'] = self.subscription_deduct_amount

        if self.subscription_deduct_gross_amount is not None:
            result['SubscriptionDeductGrossAmount'] = self.subscription_deduct_gross_amount

        if self.usage is not None:
            result['Usage'] = self.usage

        if self.usage_unit is not None:
            result['UsageUnit'] = self.usage_unit

        if self.zone is not None:
            result['Zone'] = self.zone

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AmountAfterDiscount') is not None:
            self.amount_after_discount = m.get('AmountAfterDiscount')

        if m.get('AmountAfterSubscriptionDeduction') is not None:
            self.amount_after_subscription_deduction = m.get('AmountAfterSubscriptionDeduction')

        if m.get('BillingDate') is not None:
            self.billing_date = m.get('BillingDate')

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

        if m.get('CostCategories') is not None:
            self.cost_categories = m.get('CostCategories')

        if m.get('CostCenter') is not None:
            self.cost_center = m.get('CostCenter')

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

        if m.get('InstanceSpec') is not None:
            self.instance_spec = m.get('InstanceSpec')

        if m.get('InternetIp') is not None:
            self.internet_ip = m.get('InternetIp')

        if m.get('IntranetIp') is not None:
            self.intranet_ip = m.get('IntranetIp')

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

        if m.get('ResourceGroup') is not None:
            self.resource_group = m.get('ResourceGroup')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('ResourceName') is not None:
            self.resource_name = m.get('ResourceName')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerAccountId') is not None:
            self.resource_owner_account_id = m.get('ResourceOwnerAccountId')

        if m.get('ResourcePurchaseAccount') is not None:
            self.resource_purchase_account = m.get('ResourcePurchaseAccount')

        if m.get('ResourcePurchaseAccountId') is not None:
            self.resource_purchase_account_id = m.get('ResourcePurchaseAccountId')

        if m.get('ResourceTag') is not None:
            self.resource_tag = m.get('ResourceTag')

        if m.get('ServiceEntity') is not None:
            self.service_entity = m.get('ServiceEntity')

        if m.get('SplitItemId') is not None:
            self.split_item_id = m.get('SplitItemId')

        if m.get('SplitItemName') is not None:
            self.split_item_name = m.get('SplitItemName')

        if m.get('SubscriptionDeductAmount') is not None:
            self.subscription_deduct_amount = m.get('SubscriptionDeductAmount')

        if m.get('SubscriptionDeductGrossAmount') is not None:
            self.subscription_deduct_gross_amount = m.get('SubscriptionDeductGrossAmount')

        if m.get('Usage') is not None:
            self.usage = m.get('Usage')

        if m.get('UsageUnit') is not None:
            self.usage_unit = m.get('UsageUnit')

        if m.get('Zone') is not None:
            self.zone = m.get('Zone')

        return self

