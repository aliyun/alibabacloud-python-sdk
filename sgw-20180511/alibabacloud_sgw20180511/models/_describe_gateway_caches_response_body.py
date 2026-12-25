# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sgw20180511 import models as main_models
from darabonba.model import DaraModel

class DescribeGatewayCachesResponseBody(DaraModel):
    def __init__(
        self,
        caches: main_models.DescribeGatewayCachesResponseBodyCaches = None,
        code: str = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.caches = caches
        # The status code. A status code of 200 indicates that the request is successful.
        self.code = code
        # The message that is returned.
        self.message = message
        # The ID of the request.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.caches:
            self.caches.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.caches is not None:
            result['Caches'] = self.caches.to_map()

        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Caches') is not None:
            temp_model = main_models.DescribeGatewayCachesResponseBodyCaches()
            self.caches = temp_model.from_map(m.get('Caches'))

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DescribeGatewayCachesResponseBodyCaches(DaraModel):
    def __init__(
        self,
        cache: List[main_models.DescribeGatewayCachesResponseBodyCachesCache] = None,
    ):
        self.cache = cache

    def validate(self):
        if self.cache:
            for v1 in self.cache:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Cache'] = []
        if self.cache is not None:
            for k1 in self.cache:
                result['Cache'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.cache = []
        if m.get('Cache') is not None:
            for k1 in m.get('Cache'):
                temp_model = main_models.DescribeGatewayCachesResponseBodyCachesCache()
                self.cache.append(temp_model.from_map(k1))

        return self

class DescribeGatewayCachesResponseBodyCachesCache(DaraModel):
    def __init__(
        self,
        buy_url: str = None,
        cache_id: str = None,
        cache_type: str = None,
        expire_status: int = None,
        expired_time: int = None,
        iops: int = None,
        is_direct_expand: str = None,
        is_no_partition: bool = None,
        is_used: bool = None,
        local_file_path: str = None,
        performance_level: str = None,
        renew_url: str = None,
        size_in_gb: int = None,
        subscription_instance_id: str = None,
    ):
        self.buy_url = buy_url
        self.cache_id = cache_id
        self.cache_type = cache_type
        self.expire_status = expire_status
        self.expired_time = expired_time
        self.iops = iops
        self.is_direct_expand = is_direct_expand
        self.is_no_partition = is_no_partition
        self.is_used = is_used
        self.local_file_path = local_file_path
        self.performance_level = performance_level
        self.renew_url = renew_url
        self.size_in_gb = size_in_gb
        self.subscription_instance_id = subscription_instance_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.buy_url is not None:
            result['BuyURL'] = self.buy_url

        if self.cache_id is not None:
            result['CacheId'] = self.cache_id

        if self.cache_type is not None:
            result['CacheType'] = self.cache_type

        if self.expire_status is not None:
            result['ExpireStatus'] = self.expire_status

        if self.expired_time is not None:
            result['ExpiredTime'] = self.expired_time

        if self.iops is not None:
            result['Iops'] = self.iops

        if self.is_direct_expand is not None:
            result['IsDirectExpand'] = self.is_direct_expand

        if self.is_no_partition is not None:
            result['IsNoPartition'] = self.is_no_partition

        if self.is_used is not None:
            result['IsUsed'] = self.is_used

        if self.local_file_path is not None:
            result['LocalFilePath'] = self.local_file_path

        if self.performance_level is not None:
            result['PerformanceLevel'] = self.performance_level

        if self.renew_url is not None:
            result['RenewURL'] = self.renew_url

        if self.size_in_gb is not None:
            result['SizeInGB'] = self.size_in_gb

        if self.subscription_instance_id is not None:
            result['SubscriptionInstanceId'] = self.subscription_instance_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BuyURL') is not None:
            self.buy_url = m.get('BuyURL')

        if m.get('CacheId') is not None:
            self.cache_id = m.get('CacheId')

        if m.get('CacheType') is not None:
            self.cache_type = m.get('CacheType')

        if m.get('ExpireStatus') is not None:
            self.expire_status = m.get('ExpireStatus')

        if m.get('ExpiredTime') is not None:
            self.expired_time = m.get('ExpiredTime')

        if m.get('Iops') is not None:
            self.iops = m.get('Iops')

        if m.get('IsDirectExpand') is not None:
            self.is_direct_expand = m.get('IsDirectExpand')

        if m.get('IsNoPartition') is not None:
            self.is_no_partition = m.get('IsNoPartition')

        if m.get('IsUsed') is not None:
            self.is_used = m.get('IsUsed')

        if m.get('LocalFilePath') is not None:
            self.local_file_path = m.get('LocalFilePath')

        if m.get('PerformanceLevel') is not None:
            self.performance_level = m.get('PerformanceLevel')

        if m.get('RenewURL') is not None:
            self.renew_url = m.get('RenewURL')

        if m.get('SizeInGB') is not None:
            self.size_in_gb = m.get('SizeInGB')

        if m.get('SubscriptionInstanceId') is not None:
            self.subscription_instance_id = m.get('SubscriptionInstanceId')

        return self

