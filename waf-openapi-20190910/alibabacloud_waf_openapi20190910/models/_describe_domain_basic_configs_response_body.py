# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_waf_openapi20190910 import models as main_models
from darabonba.model import DaraModel

class DescribeDomainBasicConfigsResponseBody(DaraModel):
    def __init__(
        self,
        domain_configs: List[main_models.DescribeDomainBasicConfigsResponseBodyDomainConfigs] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of domain configuration details.
        self.domain_configs = domain_configs
        # The ID of the request.
        self.request_id = request_id
        # The total number of queried domain configurations.
        self.total_count = total_count

    def validate(self):
        if self.domain_configs:
            for v1 in self.domain_configs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DomainConfigs'] = []
        if self.domain_configs is not None:
            for k1 in self.domain_configs:
                result['DomainConfigs'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.domain_configs = []
        if m.get('DomainConfigs') is not None:
            for k1 in m.get('DomainConfigs'):
                temp_model = main_models.DescribeDomainBasicConfigsResponseBodyDomainConfigs()
                self.domain_configs.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeDomainBasicConfigsResponseBodyDomainConfigs(DaraModel):
    def __init__(
        self,
        access_type: str = None,
        acl_status: int = None,
        cc_mode: int = None,
        cc_status: int = None,
        domain: str = None,
        owner: str = None,
        status: int = None,
        version: int = None,
        waf_mode: int = None,
        waf_status: int = None,
    ):
        # The access mode of the domain name. Valid values:
        # 
        # - **waf-cloud-dns**: CNAME access.
        # - **waf-cloud-native**: transparent access.
        self.access_type = access_type
        # The status of the custom mitigation policy feature. Valid values:
        # 
        # - **0**: disabled.
        # - **1**: enabled.
        self.acl_status = acl_status
        # The mode of the HTTP flood protection feature. Valid values:
        # 
        # - **0**: **Protection** mode.
        # - **1**: **Protection-Emergency** mode.
        self.cc_mode = cc_mode
        # The status of the HTTP flood protection feature. Valid values:
        # 
        # - **0**: disabled.
        # - **1**: enabled.
        self.cc_status = cc_status
        # The domain name.
        self.domain = domain
        # The source of the domain configuration. The value is fixed as **WAF**, which indicates that the domain is added through the Web Application Firewall (WAF) service.
        self.owner = owner
        # The status of the domain configuration. Valid values:
        # 
        # - **0**: invalid (deleted).
        # - **1**: valid (created).
        # - **10**: creating.
        # - **11**: creation failed.
        # - **20**: deleting.
        self.status = status
        # The version number of the current configuration.
        self.version = version
        # The mode of the rule protection engine feature. Valid values:
        # 
        # - **0**: **Block** mode.
        # - **1**: **Alert** mode.
        self.waf_mode = waf_mode
        # The status of the rule protection engine feature. Valid values:
        # 
        # - **0**: disabled.
        # - **1**: enabled.
        self.waf_status = waf_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_type is not None:
            result['AccessType'] = self.access_type

        if self.acl_status is not None:
            result['AclStatus'] = self.acl_status

        if self.cc_mode is not None:
            result['CcMode'] = self.cc_mode

        if self.cc_status is not None:
            result['CcStatus'] = self.cc_status

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.owner is not None:
            result['Owner'] = self.owner

        if self.status is not None:
            result['Status'] = self.status

        if self.version is not None:
            result['Version'] = self.version

        if self.waf_mode is not None:
            result['WafMode'] = self.waf_mode

        if self.waf_status is not None:
            result['WafStatus'] = self.waf_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessType') is not None:
            self.access_type = m.get('AccessType')

        if m.get('AclStatus') is not None:
            self.acl_status = m.get('AclStatus')

        if m.get('CcMode') is not None:
            self.cc_mode = m.get('CcMode')

        if m.get('CcStatus') is not None:
            self.cc_status = m.get('CcStatus')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('Owner') is not None:
            self.owner = m.get('Owner')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        if m.get('WafMode') is not None:
            self.waf_mode = m.get('WafMode')

        if m.get('WafStatus') is not None:
            self.waf_status = m.get('WafStatus')

        return self

