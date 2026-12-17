# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeBinarySecurityPolicyRequest(DaraModel):
    def __init__(
        self,
        name: str = None,
        resource_owner_id: int = None,
        source_ip: str = None,
    ):
        # The policy name.
        # > Note: This parameter is actually required. If it is not provided, the API returns an InvalidParam (HTTP 400) error with the error message "The parameter Name should not be empty".
        self.name = name
        self.resource_owner_id = resource_owner_id
        # The source IP address of the request. You do not need to specify this parameter because the system automatically retrieves the value.
        self.source_ip = source_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        return self

