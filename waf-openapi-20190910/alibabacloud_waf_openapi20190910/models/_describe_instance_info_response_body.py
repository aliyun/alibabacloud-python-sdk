# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_waf_openapi20190910 import models as main_models
from darabonba.model import DaraModel

class DescribeInstanceInfoResponseBody(DaraModel):
    def __init__(
        self,
        instance_info: main_models.DescribeInstanceInfoResponseBodyInstanceInfo = None,
        request_id: str = None,
    ):
        # The details of the WAF instance.
        self.instance_info = instance_info
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.instance_info:
            self.instance_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_info is not None:
            result['InstanceInfo'] = self.instance_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceInfo') is not None:
            temp_model = main_models.DescribeInstanceInfoResponseBodyInstanceInfo()
            self.instance_info = temp_model.from_map(m.get('InstanceInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeInstanceInfoResponseBodyInstanceInfo(DaraModel):
    def __init__(
        self,
        end_date: int = None,
        in_debt: int = None,
        instance_id: str = None,
        pay_type: int = None,
        region: str = None,
        remain_day: int = None,
        status: int = None,
        subscription_type: str = None,
        trial: int = None,
        version: str = None,
    ):
        # The expiration time of the WAF instance. The value is a UNIX timestamp. Unit: seconds.
        # 
        # > This parameter is not returned when **PayType** is set to **0**, which indicates that no WAF instance is activated.
        self.end_date = end_date
        # Indicates whether the WAF instance has an overdue payment. Valid values:
        # 
        # - **0**: The instance has an overdue payment.
        # - **1**: The instance does not have an overdue payment.
        # 
        # > This parameter is not returned when **PayType** is set to **0**, which indicates that no WAF instance is activated.
        self.in_debt = in_debt
        # The ID of the WAF instance.
        # 
        # > This parameter is not returned when **PayType** is set to **0**, which indicates that no WAF instance is activated.
        self.instance_id = instance_id
        # The activation status of the WAF instance. Valid values:
        # 
        # - **0**: No WAF instance is activated within the current Alibaba Cloud account.
        # - **1**: A WAF subscription instance is active within the current Alibaba Cloud account.
        # <props="china">- **2**: A WAF instance that uses the pay-as-you-go billing method is active within the current Alibaba Cloud account.
        self.pay_type = pay_type
        # The region of the WAF instance. Valid values:
        # 
        # - **cn**: the Chinese mainland.
        # - **cn-hongkong**: outside the Chinese mainland.
        # 
        # > This parameter is not returned when **PayType** is set to **0**, which indicates that no WAF instance is activated.
        self.region = region
        # The available days of the trial WAF instance.
        # 
        # > This parameter is returned only when **Trial** is set to **1**, which indicates that a trial WAF instance is active.
        self.remain_day = remain_day
        # Indicates whether the WAF instance has expired. Valid values:
        # - **0**: The instance has expired.
        # - **1**: The instance has not expired.
        # 
        # > This parameter is not returned when **PayType** is set to **0**, which indicates that no WAF instance is activated.
        self.status = status
        # <props="china">The billing method of the WAF instance. Valid values:
        # <props="china">- **Subscription**: subscription.
        # <props="china">- **PayAsYouGo**: pay-as-you-go billing method.
        # 
        # <props="intl">The billing method of the WAF instance. The value is fixed to **Subscription**, which indicates the subscription billing method.
        # 
        # > This parameter is not returned when **PayType** is set to **0**, which indicates that no WAF instance is activated.
        self.subscription_type = subscription_type
        # Indicates whether a trial WAF instance is activated within the current Alibaba Cloud account. Valid values:
        # 
        # - **0**: No.
        # - **1**: Yes.
        # 
        # > This parameter is returned only when a trial WAF instance is activated within the current Alibaba Cloud account.
        self.trial = trial
        # The edition of the WAF instance. Valid values:
        # 
        # <props="china">- **version_3**: Premium Edition in the Chinese mainland.
        # <props="china">- **version_4**: Business Edition in the Chinese mainland.
        # <props="china">- **version_5**: Ultimate Edition in the Chinese mainland.
        # <props="china">- **version_exclusive_cluster**: Virtual Exclusive Cluster Edition in the Chinese mainland.
        # <props="china">- **version_hybrid_cloud_standard**: Hybrid Cloud WAF in the Chinese mainland.
        # <props="china">- **version_pro_asia**: Premium Edition outside the Chinese mainland.
        # <props="china">- **version_business_asia**: Business Edition outside the Chinese mainland.
        # <props="china">- **version_enterprise_asia**: Ultimate Edition outside the Chinese mainland.
        # <props="china">- **version_exclusive_cluster_asia**: Virtual Exclusive Cluster Edition outside the Chinese mainland.
        # <props="china">- **version_hybrid_cloud_standard_asia**: Hybrid Cloud WAF outside the Chinese mainland.
        # <props="china">- **version_elastic_bill**: pay-as-you-go billing method edition.
        # <props="china">- **version_elastic_bill_new**: pay-as-you-go billing method 2.0 edition.
        # 
        # <props="china">If the returned value of the version parameter is not in the preceding list, confirm that you are using an Alibaba Cloud account on the Alibaba Cloud China site. 
        # 
        # <props="intl">- **version_pro_china**: Premium Edition in the Chinese mainland.
        # <props="intl">- **version_business_china**: Business Edition in the Chinese mainland.
        # <props="intl">- **version_enterprise_china**: Ultimate Edition in the Chinese mainland.
        # <props="intl">- **version_exclusive_china**: Virtual Exclusive Cluster Edition in the Chinese mainland.
        # <props="intl">- **version_hybrid_cloud_standard_china**: Hybrid Cloud WAF in the Chinese mainland.
        # <props="intl">- **version_pro**: Premium Edition outside the Chinese mainland.
        # <props="intl">- **version_business**: Business Edition outside the Chinese mainland.
        # <props="intl">- **version_enterprise**: Ultimate Edition outside the Chinese mainland.
        # <props="intl">- **version_exclusive**: Virtual Exclusive Cluster Edition outside the Chinese mainland.
        # <props="intl">- **version_hybrid_cloud_standard**: Hybrid Cloud WAF outside the Chinese mainland.
        # 
        # <props="intl">If the returned value of the version parameter is not in the preceding list, confirm that you are using an Alibaba Cloud account on the Alibaba Cloud International site.
        # 
        # > This parameter is not returned when **PayType** is set to **0**, which indicates that no WAF instance is activated.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_date is not None:
            result['EndDate'] = self.end_date

        if self.in_debt is not None:
            result['InDebt'] = self.in_debt

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.pay_type is not None:
            result['PayType'] = self.pay_type

        if self.region is not None:
            result['Region'] = self.region

        if self.remain_day is not None:
            result['RemainDay'] = self.remain_day

        if self.status is not None:
            result['Status'] = self.status

        if self.subscription_type is not None:
            result['SubscriptionType'] = self.subscription_type

        if self.trial is not None:
            result['Trial'] = self.trial

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndDate') is not None:
            self.end_date = m.get('EndDate')

        if m.get('InDebt') is not None:
            self.in_debt = m.get('InDebt')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('PayType') is not None:
            self.pay_type = m.get('PayType')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('RemainDay') is not None:
            self.remain_day = m.get('RemainDay')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubscriptionType') is not None:
            self.subscription_type = m.get('SubscriptionType')

        if m.get('Trial') is not None:
            self.trial = m.get('Trial')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

