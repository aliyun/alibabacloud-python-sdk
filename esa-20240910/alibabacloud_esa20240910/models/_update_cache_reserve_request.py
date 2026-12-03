# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateCacheReserveRequest(DaraModel):
    def __init__(
        self,
        cache_reserve_instance_id: str = None,
        enable: str = None,
        site_id: int = None,
    ):
        # The ID of the cache reserve instance. The value is the instance identity returned after you purchase the cache reserve feature.
        # 
        # > You must specify this parameter when Enable is set to on. If this parameter is not specified, the operation returns the InvalidParameter.Configs fault, which indicates a configuration parameter fault.
        self.cache_reserve_instance_id = cache_reserve_instance_id
        # Specifies whether to enable the feature. Valid values:
        # 
        # - **on**: Enables the feature.
        # - **off**: shutdown.
        # 
        # > You must explicitly specify the Enable parameter when you invoke this operation. If this parameter is not specified, the operation returns the InvalidParameter.Configs fault, which indicates a configuration parameter fault. shutdown (off) also requires the site plan to support the cache reserve feature. If the plan does not support this feature, the operation returns the FunctionQuotaCheckFailed fault, which indicates that the current plan does not support the restricted function.
        self.enable = enable
        # The ID of the site. You can call the [ListSites](https://help.aliyun.com/document_detail/2850189.html) operation to obtain the site ID.
        # 
        # This parameter is required.
        self.site_id = site_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cache_reserve_instance_id is not None:
            result['CacheReserveInstanceId'] = self.cache_reserve_instance_id

        if self.enable is not None:
            result['Enable'] = self.enable

        if self.site_id is not None:
            result['SiteId'] = self.site_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CacheReserveInstanceId') is not None:
            self.cache_reserve_instance_id = m.get('CacheReserveInstanceId')

        if m.get('Enable') is not None:
            self.enable = m.get('Enable')

        if m.get('SiteId') is not None:
            self.site_id = m.get('SiteId')

        return self

