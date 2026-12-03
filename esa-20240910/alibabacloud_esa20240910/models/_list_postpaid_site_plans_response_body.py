# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_esa20240910 import models as main_models
from darabonba.model import DaraModel

class ListPostpaidSitePlansResponseBody(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        plan_info: List[main_models.ListPostpaidSitePlansResponseBodyPlanInfo] = None,
        request_id: str = None,
        total_count: int = None,
        total_page: int = None,
    ):
        # The page number. Default value: 1.
        self.page_number = page_number
        # The number of entries per page. Default value: 20. Maximum value: 500. Valid values: any integer from 1 to 500.
        self.page_size = page_size
        # The details of the pay-as-you-go plan.
        self.plan_info = plan_info
        # The request ID.
        self.request_id = request_id
        # The total number of entries.
        self.total_count = total_count
        # The total number of pages.
        self.total_page = total_page

    def validate(self):
        if self.plan_info:
            for v1 in self.plan_info:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        result['PlanInfo'] = []
        if self.plan_info is not None:
            for k1 in self.plan_info:
                result['PlanInfo'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        if self.total_page is not None:
            result['TotalPage'] = self.total_page

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        self.plan_info = []
        if m.get('PlanInfo') is not None:
            for k1 in m.get('PlanInfo'):
                temp_model = main_models.ListPostpaidSitePlansResponseBodyPlanInfo()
                self.plan_info.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        if m.get('TotalPage') is not None:
            self.total_page = m.get('TotalPage')

        return self

class ListPostpaidSitePlansResponseBodyPlanInfo(DaraModel):
    def __init__(
        self,
        billing_method: str = None,
        billing_mode: str = None,
        coverages: str = None,
        plan_name: str = None,
        plan_name_cn: str = None,
        plan_type: str = None,
        sale_status: str = None,
        site_quota: str = None,
    ):
        # The billable methods of the plan. Valid values:
        # - dps_month95: Monthly 95th percentile billing.
        self.billing_method = billing_method
        # The payment type. Valid values:
        # 
        # - PREPAY: Subscription.
        # - POSTPAY: Pay-as-you-go.
        self.billing_mode = billing_mode
        # The acceleration regions for sites that can be added to the plan. Separate multiple values with commas (,). Valid values:
        # 
        # - domestic: The Chinese mainland.
        # - overseas: Global (excluding the Chinese mainland).
        # - global: Global (including the Chinese mainland).
        self.coverages = coverages
        # The name of the plan, which is uniquely identified in English.
        self.plan_name = plan_name
        # The description of the plan.
        self.plan_name_cn = plan_name_cn
        # The plan type of the plan instance. Valid values:
        # - normal: Fixed plan.
        # - enterprise: Enterprise plan.
        self.plan_type = plan_type
        # The sales status of the plan. For Enterprise plans, valid values are:
        # 
        # - saled: Sold.
        # - upgrading: Upgrading or downgrading.
        self.sale_status = sale_status
        # The quota for the number of sites.
        self.site_quota = site_quota

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.billing_method is not None:
            result['BillingMethod'] = self.billing_method

        if self.billing_mode is not None:
            result['BillingMode'] = self.billing_mode

        if self.coverages is not None:
            result['Coverages'] = self.coverages

        if self.plan_name is not None:
            result['PlanName'] = self.plan_name

        if self.plan_name_cn is not None:
            result['PlanNameCn'] = self.plan_name_cn

        if self.plan_type is not None:
            result['PlanType'] = self.plan_type

        if self.sale_status is not None:
            result['SaleStatus'] = self.sale_status

        if self.site_quota is not None:
            result['SiteQuota'] = self.site_quota

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BillingMethod') is not None:
            self.billing_method = m.get('BillingMethod')

        if m.get('BillingMode') is not None:
            self.billing_mode = m.get('BillingMode')

        if m.get('Coverages') is not None:
            self.coverages = m.get('Coverages')

        if m.get('PlanName') is not None:
            self.plan_name = m.get('PlanName')

        if m.get('PlanNameCn') is not None:
            self.plan_name_cn = m.get('PlanNameCn')

        if m.get('PlanType') is not None:
            self.plan_type = m.get('PlanType')

        if m.get('SaleStatus') is not None:
            self.sale_status = m.get('SaleStatus')

        if m.get('SiteQuota') is not None:
            self.site_quota = m.get('SiteQuota')

        return self

