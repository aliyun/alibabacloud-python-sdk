# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_waf_openapi20211001 import models as main_models
from darabonba.model import DaraModel

class CreatePostpaidInstanceRequest(DaraModel):
    def __init__(
        self,
        region_id: str = None,
        resource_manager_resource_group_id: str = None,
        sale_spec: main_models.CreatePostpaidInstanceRequestSaleSpec = None,
    ):
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the Alibaba Cloud resource group.
        self.resource_manager_resource_group_id = resource_manager_resource_group_id
        # The sale features of the instance.
        self.sale_spec = sale_spec

    def validate(self):
        if self.sale_spec:
            self.sale_spec.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_manager_resource_group_id is not None:
            result['ResourceManagerResourceGroupId'] = self.resource_manager_resource_group_id

        if self.sale_spec is not None:
            result['SaleSpec'] = self.sale_spec.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceManagerResourceGroupId') is not None:
            self.resource_manager_resource_group_id = m.get('ResourceManagerResourceGroupId')

        if m.get('SaleSpec') is not None:
            temp_model = main_models.CreatePostpaidInstanceRequestSaleSpec()
            self.sale_spec = temp_model.from_map(m.get('SaleSpec'))

        return self

class CreatePostpaidInstanceRequestSaleSpec(DaraModel):
    def __init__(
        self,
        log_service: bool = None,
        log_storage: float = None,
    ):
        # Specifies whether to enable Log Service.
        self.log_service = log_service
        # The storage capacity of Log Service.
        self.log_storage = log_storage

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.log_service is not None:
            result['LogService'] = self.log_service

        if self.log_storage is not None:
            result['LogStorage'] = self.log_storage

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LogService') is not None:
            self.log_service = m.get('LogService')

        if m.get('LogStorage') is not None:
            self.log_storage = m.get('LogStorage')

        return self

