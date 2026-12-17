# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListApplicationsRequest(DaraModel):
    def __init__(
        self,
        app_versions: str = None,
        cluster_names: str = None,
        level: str = None,
        max_date: str = None,
        min_date: str = None,
        out_app_info_params: str = None,
        page_number: int = None,
        page_size: int = None,
    ):
        # The business service version numbers of the applications. You can specify multiple version numbers separated by commas (,). Enter All to return data for all versions. By default, only data associated with stable versions is returned.
        self.app_versions = app_versions
        # The names of the application clusters. You can specify multiple names separated by commas (,). Enter All to query applications in all clusters under your account. By default, all clusters are queried.
        self.cluster_names = cluster_names
        # The regional statistical level of application edge resources. Valid values:
        # 
        # - National: nationwide
        # - Big: major region
        # - Middle: province
        # - Small: city
        # - RegionId: edge node
        # 
        # Default value: National.
        self.level = level
        # The end time of the query. Format: yyyy-MM-dd. By default, no time limit is applied.
        self.max_date = max_date
        # The start time of the query. Format: yyyy-MM-dd. By default, no time limit is applied.
        self.min_date = min_date
        # Specifies whether to return information in dimensions such as statistical resource instances and container pods. The value is a JSON string. By default, all information is returned.
        self.out_app_info_params = out_app_info_params
        # The page number. The minimum value is 1. This parameter is not required when you export all information.
        self.page_number = page_number
        # The number of entries per page in the paging Settings for a paged query. This parameter is not required when you export all entries.
        self.page_size = page_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_versions is not None:
            result['AppVersions'] = self.app_versions

        if self.cluster_names is not None:
            result['ClusterNames'] = self.cluster_names

        if self.level is not None:
            result['Level'] = self.level

        if self.max_date is not None:
            result['MaxDate'] = self.max_date

        if self.min_date is not None:
            result['MinDate'] = self.min_date

        if self.out_app_info_params is not None:
            result['OutAppInfoParams'] = self.out_app_info_params

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppVersions') is not None:
            self.app_versions = m.get('AppVersions')

        if m.get('ClusterNames') is not None:
            self.cluster_names = m.get('ClusterNames')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('MaxDate') is not None:
            self.max_date = m.get('MaxDate')

        if m.get('MinDate') is not None:
            self.min_date = m.get('MinDate')

        if m.get('OutAppInfoParams') is not None:
            self.out_app_info_params = m.get('OutAppInfoParams')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        return self

