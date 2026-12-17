# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeVodDomainCertificateInfoRequest(DaraModel):
    def __init__(
        self,
        domain_name: str = None,
        hera_api_auto_version: str = None,
        owner_id: int = None,
    ):
        # The accelerated domain name for ApsaraVideo VOD.
        # 
        # This parameter is required.
        self.domain_name = domain_name
        # The internal version control parameter.
        self.hera_api_auto_version = hera_api_auto_version
        self.owner_id = owner_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.hera_api_auto_version is not None:
            result['HeraApiAutoVersion'] = self.hera_api_auto_version

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('HeraApiAutoVersion') is not None:
            self.hera_api_auto_version = m.get('HeraApiAutoVersion')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        return self

