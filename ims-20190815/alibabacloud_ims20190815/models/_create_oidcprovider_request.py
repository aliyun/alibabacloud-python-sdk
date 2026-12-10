# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateOIDCProviderRequest(DaraModel):
    def __init__(
        self,
        client_ids: str = None,
        custom_condition_claims: str = None,
        description: str = None,
        fingerprints: str = None,
        issuance_limit_time: int = None,
        issuer_url: str = None,
        oidcprovider_name: str = None,
    ):
        # The client IDs. The IDs are provided by the external IdP. Separate multiple client IDs with commas (,).
        # 
        # Format: A client ID can contain letters, digits, and special characters such as periods (.), hyphens (-), underscores (_), colons (:), and forward slashes (/). It cannot start with a special character.
        # 
        # Length: A single client ID can be up to 128 characters in length.
        self.client_ids = client_ids
        # The custom claims that are used as conditions for the Resource Access Management (RAM) access policy during subsequent role assumption. The value is a JSON array. Each element contains the Name (claim name) and Format (claim format) fields. You can specify up to 10 claims, and the claim names must be unique.
        # 
        # Claim name: The name can contain letters, digits, and special characters such as periods (.), underscores (_), and hyphens (-). The name can be up to 128 characters in length. The following reserved names are not supported: iss, aud, sub, exp, iat, nbf, and nonce.
        # 
        # Claim format: Valid values: string and array.
        self.custom_condition_claims = custom_condition_claims
        # The description of the OIDC IdP.
        # 
        # Length: The description can be up to 256 characters in length.
        self.description = description
        # The verification fingerprints of the HTTPS CA certificate. The fingerprints are provided by the external IdP. Separate multiple fingerprints with commas (,).
        # 
        # 
        # Format: A fingerprint can contain only letters and digits.
        # 
        # Length: A single fingerprint can be up to 128 characters in length.
        self.fingerprints = fingerprints
        # The earliest allowed issuance time for the external IdP to issue an ID token. If the difference between the current time and the `iat` field in the ID token exceeds this value, the request is rejected.
        # Unit: hours. Valid values: 1 to 168.
        self.issuance_limit_time = issuance_limit_time
        # The issuer URL. The URL is provided by the external IdP and must be unique within the same Alibaba Cloud account.
        # 
        # Format: The URL must start with `https` and conform to the standard URL format. It cannot contain query parameters (identified by `?`), fragments (identified by `#`), or logon information (identified by `@`).
        # 
        # Length: The URL can be up to 255 characters in length.
        self.issuer_url = issuer_url
        # The name of the OIDC IdP.
        # 
        # Format: The name can contain letters, digits, and special characters such as periods (.), hyphens (-), and underscores (_). It cannot start or end with a special character.
        # 
        # Length: The name can be up to 128 characters in length.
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

        if self.description is not None:
            result['Description'] = self.description

        if self.fingerprints is not None:
            result['Fingerprints'] = self.fingerprints

        if self.issuance_limit_time is not None:
            result['IssuanceLimitTime'] = self.issuance_limit_time

        if self.issuer_url is not None:
            result['IssuerUrl'] = self.issuer_url

        if self.oidcprovider_name is not None:
            result['OIDCProviderName'] = self.oidcprovider_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientIds') is not None:
            self.client_ids = m.get('ClientIds')

        if m.get('CustomConditionClaims') is not None:
            self.custom_condition_claims = m.get('CustomConditionClaims')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Fingerprints') is not None:
            self.fingerprints = m.get('Fingerprints')

        if m.get('IssuanceLimitTime') is not None:
            self.issuance_limit_time = m.get('IssuanceLimitTime')

        if m.get('IssuerUrl') is not None:
            self.issuer_url = m.get('IssuerUrl')

        if m.get('OIDCProviderName') is not None:
            self.oidcprovider_name = m.get('OIDCProviderName')

        return self

