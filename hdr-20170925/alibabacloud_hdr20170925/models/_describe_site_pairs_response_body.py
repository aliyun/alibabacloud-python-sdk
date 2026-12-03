# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeSitePairsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        site_pairs: main_models.DescribeSitePairsResponseBodySitePairs = None,
        success: bool = None,
        total_count: int = None,
    ):
        # Status code.
        self.code = code
        # Error message.
        self.message = message
        # Current page number.
        self.page_number = page_number
        # Number of entries per page for paged query. Default value is 10.
        self.page_size = page_size
        # Request ID
        self.request_id = request_id
        self.site_pairs = site_pairs
        # Indicates whether the operation succeeded.
        self.success = success
        # Total quantity.
        self.total_count = total_count

    def validate(self):
        if self.site_pairs:
            self.site_pairs.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.site_pairs is not None:
            result['SitePairs'] = self.site_pairs.to_map()

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SitePairs') is not None:
            temp_model = main_models.DescribeSitePairsResponseBodySitePairs()
            self.site_pairs = temp_model.from_map(m.get('SitePairs'))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeSitePairsResponseBodySitePairs(DaraModel):
    def __init__(
        self,
        site_pair: List[main_models.DescribeSitePairsResponseBodySitePairsSitePair] = None,
    ):
        self.site_pair = site_pair

    def validate(self):
        if self.site_pair:
            for v1 in self.site_pair:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['sitePair'] = []
        if self.site_pair is not None:
            for k1 in self.site_pair:
                result['sitePair'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.site_pair = []
        if m.get('sitePair') is not None:
            for k1 in m.get('sitePair'):
                temp_model = main_models.DescribeSitePairsResponseBodySitePairsSitePair()
                self.site_pair.append(temp_model.from_map(k1))

        return self

class DescribeSitePairsResponseBodySitePairsSitePair(DaraModel):
    def __init__(
        self,
        cloud_site_name: str = None,
        created_time: int = None,
        local_site_name: str = None,
        primary_site_id: str = None,
        primary_site_name: str = None,
        replication_statistics: main_models.DescribeSitePairsResponseBodySitePairsSitePairReplicationStatistics = None,
        secondary_site_id: str = None,
        secondary_site_name: str = None,
        server_count: int = None,
        site_pair_id: str = None,
        site_pair_type: str = None,
        version: str = None,
    ):
        self.cloud_site_name = cloud_site_name
        self.created_time = created_time
        self.local_site_name = local_site_name
        self.primary_site_id = primary_site_id
        self.primary_site_name = primary_site_name
        self.replication_statistics = replication_statistics
        self.secondary_site_id = secondary_site_id
        self.secondary_site_name = secondary_site_name
        self.server_count = server_count
        self.site_pair_id = site_pair_id
        self.site_pair_type = site_pair_type
        self.version = version

    def validate(self):
        if self.replication_statistics:
            self.replication_statistics.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cloud_site_name is not None:
            result['CloudSiteName'] = self.cloud_site_name

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.local_site_name is not None:
            result['LocalSiteName'] = self.local_site_name

        if self.primary_site_id is not None:
            result['PrimarySiteId'] = self.primary_site_id

        if self.primary_site_name is not None:
            result['PrimarySiteName'] = self.primary_site_name

        if self.replication_statistics is not None:
            result['ReplicationStatistics'] = self.replication_statistics.to_map()

        if self.secondary_site_id is not None:
            result['SecondarySiteId'] = self.secondary_site_id

        if self.secondary_site_name is not None:
            result['SecondarySiteName'] = self.secondary_site_name

        if self.server_count is not None:
            result['ServerCount'] = self.server_count

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.site_pair_type is not None:
            result['SitePairType'] = self.site_pair_type

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloudSiteName') is not None:
            self.cloud_site_name = m.get('CloudSiteName')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('LocalSiteName') is not None:
            self.local_site_name = m.get('LocalSiteName')

        if m.get('PrimarySiteId') is not None:
            self.primary_site_id = m.get('PrimarySiteId')

        if m.get('PrimarySiteName') is not None:
            self.primary_site_name = m.get('PrimarySiteName')

        if m.get('ReplicationStatistics') is not None:
            temp_model = main_models.DescribeSitePairsResponseBodySitePairsSitePairReplicationStatistics()
            self.replication_statistics = temp_model.from_map(m.get('ReplicationStatistics'))

        if m.get('SecondarySiteId') is not None:
            self.secondary_site_id = m.get('SecondarySiteId')

        if m.get('SecondarySiteName') is not None:
            self.secondary_site_name = m.get('SecondarySiteName')

        if m.get('ServerCount') is not None:
            self.server_count = m.get('ServerCount')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('SitePairType') is not None:
            self.site_pair_type = m.get('SitePairType')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

class DescribeSitePairsResponseBodySitePairsSitePairReplicationStatistics(DaraModel):
    def __init__(
        self,
        critical: int = None,
        healthy: int = None,
        not_applicable: int = None,
        warning: int = None,
    ):
        self.critical = critical
        self.healthy = healthy
        self.not_applicable = not_applicable
        self.warning = warning

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.critical is not None:
            result['Critical'] = self.critical

        if self.healthy is not None:
            result['Healthy'] = self.healthy

        if self.not_applicable is not None:
            result['NotApplicable'] = self.not_applicable

        if self.warning is not None:
            result['Warning'] = self.warning

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Critical') is not None:
            self.critical = m.get('Critical')

        if m.get('Healthy') is not None:
            self.healthy = m.get('Healthy')

        if m.get('NotApplicable') is not None:
            self.not_applicable = m.get('NotApplicable')

        if m.get('Warning') is not None:
            self.warning = m.get('Warning')

        return self

