# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateOIDCProviderRequest(DaraModel):
    def __init__(
        self,
        client_ids: str = None,
        custom_condition_claims: str = None,
        issuance_limit_time: int = None,
        new_description: str = None,
        oidcprovider_name: str = None,
    ):
        # The client IDs. Separate multiple client IDs with commas (,).
        # 
        # Format: The client ID can contain letters, digits, and the following special characters: `.-_:/`. It cannot start with a special character.
        # 
        # Length: A single client ID can be up to 128 characters in length.
        # 
        # > If you specify this parameter, all existing client IDs of the OIDC IdP are replaced. To add or delete a single client ID, use AddClientIdToOIDCProvider or RemoveClientIdFromOIDCProvider. For more information, see [AddClientIdToOIDCProvider](https://help.aliyun.com/document_detail/332057.html) or [RemoveClientIdFromOIDCProvider](https://help.aliyun.com/document_detail/332058.html).
        self.client_ids = client_ids
        # The custom claims used as conditions for the RAM access policy during subsequent role assumption. The value is a JSON array. Each element contains the Name (claim name) and Format (claim format) fields. Valid values for Format: string and array. You can specify up to 10 claims, and the claim names must be unique.
        # 
        # Claim name: The name can contain letters, digits, and the special characters `.`, `_`, and `-`. The name can be up to 128 characters in length. The following reserved names are not supported: iss, aud, sub, exp, iat, nbf, and nonce.
        # 
        # Claim format: Valid values are string and array.
        self.custom_condition_claims = custom_condition_claims
        # The earliest allowed issuance time for ID tokens issued by the external IdP. If the time elapsed since the value of the `iat` field in the ID token exceeds this value, the request is rejected.
        # Unit: hours. Valid values: 1 to 168.
        self.issuance_limit_time = issuance_limit_time
        # The description of the OIDC IdP.
        # 
        # Length: The description can be up to 256 characters in length.
        self.new_description = new_description
        # The name of the OIDC IdP.
        self.oidcprovider_name = oidcprovider_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_ids is not None:
            result['ClientIds'] = self.client_ids

        if self.custom_condition_claims is not None:
            result['CustomConditionClaims'] = self.custom_condition_claims

        if self.issuance_limit_time is not None:
            result['IssuanceLimitTime'] = self.issuance_limit_time

        if self.new_description is not None:
            result['NewDescription'] = self.new_description

        if self.oidcprovider_name is not None:
            result['OIDCProviderName'] = self.oidcprovider_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientIds') is not None:
            self.client_ids = m.get('ClientIds')

        if m.get('CustomConditionClaims') is not None:
            self.custom_condition_claims = m.get('CustomConditionClaims')

        if m.get('IssuanceLimitTime') is not None:
            self.issuance_limit_time = m.get('IssuanceLimitTime')

        if m.get('NewDescription') is not None:
            self.new_description = m.get('NewDescription')

        if m.get('OIDCProviderName') is not None:
            self.oidcprovider_name = m.get('OIDCProviderName')

        return self

