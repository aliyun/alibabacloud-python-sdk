# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eds_user20210308 import models as main_models
from darabonba.model import DaraModel

class ListAdOfficeSitesResponseBody(DaraModel):
    def __init__(
        self,
        ad_office_sites: List[main_models.ListAdOfficeSitesResponseBodyAdOfficeSites] = None,
        request_id: str = None,
    ):
        # The list of AD workspaces for the tenant.
        self.ad_office_sites = ad_office_sites
        # Id of the request
        self.request_id = request_id

    def validate(self):
        if self.ad_office_sites:
            for v1 in self.ad_office_sites:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AdOfficeSites'] = []
        if self.ad_office_sites is not None:
            for k1 in self.ad_office_sites:
                result['AdOfficeSites'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.ad_office_sites = []
        if m.get('AdOfficeSites') is not None:
            for k1 in m.get('AdOfficeSites'):
                temp_model = main_models.ListAdOfficeSitesResponseBodyAdOfficeSites()
                self.ad_office_sites.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListAdOfficeSitesResponseBodyAdOfficeSites(DaraModel):
    def __init__(
        self,
        ad_domain: str = None,
        ad_name: str = None,
        ad_region_id: str = None,
        is_support_advanced_features: bool = None,
        workspace_name: str = None,
    ):
        # The enterprise AD domain name associated with the workspace.
        self.ad_domain = ad_domain
        # The name of the AD workspace.
        self.ad_name = ad_name
        # The region ID of the AD workspace.
        self.ad_region_id = ad_region_id
        # Indicates whether the AD workspace supports advanced features.
        self.is_support_advanced_features = is_support_advanced_features
        # The ID of the AD workspace.
        self.workspace_name = workspace_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ad_domain is not None:
            result['AdDomain'] = self.ad_domain

        if self.ad_name is not None:
            result['AdName'] = self.ad_name

        if self.ad_region_id is not None:
            result['AdRegionId'] = self.ad_region_id

        if self.is_support_advanced_features is not None:
            result['IsSupportAdvancedFeatures'] = self.is_support_advanced_features

        if self.workspace_name is not None:
            result['WorkspaceName'] = self.workspace_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdDomain') is not None:
            self.ad_domain = m.get('AdDomain')

        if m.get('AdName') is not None:
            self.ad_name = m.get('AdName')

        if m.get('AdRegionId') is not None:
            self.ad_region_id = m.get('AdRegionId')

        if m.get('IsSupportAdvancedFeatures') is not None:
            self.is_support_advanced_features = m.get('IsSupportAdvancedFeatures')

        if m.get('WorkspaceName') is not None:
            self.workspace_name = m.get('WorkspaceName')

        return self

