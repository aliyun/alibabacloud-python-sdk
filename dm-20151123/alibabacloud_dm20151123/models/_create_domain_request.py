# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDomainRequest(DaraModel):
    def __init__(
        self,
        domain_name: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        dkim_selector: str = None,
    ):
        # The domain name. The value must be 1 to 50 characters in length and can contain digits, uppercase letters, lowercase letters, periods (.), and hyphens (-).
        # 
        # This parameter is required.
        self.domain_name = domain_name
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The selector field in the DomainKeys Identified Mail (DKIM) protocol, which is used to identify a specific public key.
        # Leave this parameter empty. The system automatically generates a value based on the cluster information.
        # If you manually specify a value, for example, if the sending domain name is sub.example.com and the dkimSelector is set to default, the host record is default._domainkey.sub.
        # 
        # Constraints:
        # 1. The value can be up to 60 characters in length.
        # 2. The value must consist of visible characters.
        # 3. The value cannot start with a hyphen (-).
        # 4. The value cannot end with a hyphen (-).
        # 5. The value cannot contain the following characters: _ :;/!*~.@#$%^&()+=[{]}|?<>,"\"\
        self.dkim_selector = dkim_selector

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.dkim_selector is not None:
            result['dkimSelector'] = self.dkim_selector

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('dkimSelector') is not None:
            self.dkim_selector = m.get('dkimSelector')

        return self

