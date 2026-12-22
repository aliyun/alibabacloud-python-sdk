# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_waf_openapi20190910 import models as main_models
from darabonba.model import DaraModel

class DescribeLogServiceStatusResponseBody(DaraModel):
    def __init__(
        self,
        domain_status: List[main_models.DescribeLogServiceStatusResponseBodyDomainStatus] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The log collection status of the domain names, indicating whether log collection is enabled.
        self.domain_status = domain_status
        # The ID of the request.
        self.request_id = request_id
        # The total number of returned entries.
        self.total_count = total_count

    def validate(self):
        if self.domain_status:
            for v1 in self.domain_status:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DomainStatus'] = []
        if self.domain_status is not None:
            for k1 in self.domain_status:
                result['DomainStatus'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.domain_status = []
        if m.get('DomainStatus') is not None:
            for k1 in m.get('DomainStatus'):
                temp_model = main_models.DescribeLogServiceStatusResponseBodyDomainStatus()
                self.domain_status.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeLogServiceStatusResponseBodyDomainStatus(DaraModel):
    def __init__(
        self,
        domain: str = None,
        sls_log_active: int = None,
    ):
        # The domain name.
        self.domain = domain
        # Indicates whether log collection is enabled for the domain name. Valid values:
        # 
        # - **1**: enabled.
        # - **0**: disabled.
        self.sls_log_active = sls_log_active

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain is not None:
            result['Domain'] = self.domain

        if self.sls_log_active is not None:
            result['SlsLogActive'] = self.sls_log_active

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('SlsLogActive') is not None:
            self.sls_log_active = m.get('SlsLogActive')

        return self

