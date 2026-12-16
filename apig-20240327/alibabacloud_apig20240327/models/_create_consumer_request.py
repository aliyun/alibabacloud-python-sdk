# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class CreateConsumerRequest(DaraModel):
    def __init__(
        self,
        ak_sk_identity_configs: List[main_models.AkSkIdentityConfig] = None,
        apikey_identity_config: main_models.ApiKeyIdentityConfig = None,
        description: str = None,
        enable: bool = None,
        expire_at: int = None,
        ext_info: str = None,
        gateway_type: str = None,
        jwt_identity_config: main_models.JwtIdentityConfig = None,
        name: str = None,
        client_token: str = None,
        dry_run: bool = None,
    ):
        # The list of AK/SK identity configurations.
        self.ak_sk_identity_configs = ak_sk_identity_configs
        # The API key authentication identity configuration.
        self.apikey_identity_config = apikey_identity_config
        # The description of the consumer.
        self.description = description
        # Specifies whether to enable the consumer.
        self.enable = enable
        # The expiration time of the consumer, in UTC UNIX seconds. The value must be a positive integer and later than the current time. If this parameter is not specified, the consumer is permanently valid. The API key, JWT, and HMAC of the same consumer share this expiration time. Milliseconds are not automatically converted.
        self.expire_at = expire_at
        # The extended information of the consumer. The value is saved as a raw string and can be up to 65,535 UTF-8 bytes in length. If this parameter is omitted, no extended information is configured.
        self.ext_info = ext_info
        # The gateway type. Valid values:
        # - API: consumer of a cloud-native API gateway
        # - AI: consumer of an AI gateway
        self.gateway_type = gateway_type
        # The JWT identity configuration.
        self.jwt_identity_config = jwt_identity_config
        # The name of the consumer.
        self.name = name
        # The idempotency token. The caller generates a globally unique value, such as a UUID, with a maximum length of 64 characters. Within approximately 24 hours after the first request succeeds, a repeated request with the same ClientToken and identical request parameters directly returns the consumer ID created in the first request without creating a new consumer. If the request parameters are different, an IdempotentParameterMismatch error is returned. If the first request is still being processed, an IdempotentProcessing error is returned. If this parameter is not specified, idempotency control is disabled, and the behavior is the same as that of the existing version.
        self.client_token = client_token
        # Specifies whether to perform a dry run. If you set this parameter to true, the system performs the same parameter, permission, IAM, resource policy, resource existence, and business rule checks as a real creation request. However, the system does not create the consumer, write data to the database, create or delete a SecretRef, or cause side effects such as generating audit logs. If this parameter is not specified or is set to false, the behavior is the same as that of the existing version.
        self.dry_run = dry_run

    def validate(self):
        if self.ak_sk_identity_configs:
            for v1 in self.ak_sk_identity_configs:
                 if v1:
                    v1.validate()
        if self.apikey_identity_config:
            self.apikey_identity_config.validate()
        if self.jwt_identity_config:
            self.jwt_identity_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['akSkIdentityConfigs'] = []
        if self.ak_sk_identity_configs is not None:
            for k1 in self.ak_sk_identity_configs:
                result['akSkIdentityConfigs'].append(k1.to_map() if k1 else None)

        if self.apikey_identity_config is not None:
            result['apikeyIdentityConfig'] = self.apikey_identity_config.to_map()

        if self.description is not None:
            result['description'] = self.description

        if self.enable is not None:
            result['enable'] = self.enable

        if self.expire_at is not None:
            result['expireAt'] = self.expire_at

        if self.ext_info is not None:
            result['extInfo'] = self.ext_info

        if self.gateway_type is not None:
            result['gatewayType'] = self.gateway_type

        if self.jwt_identity_config is not None:
            result['jwtIdentityConfig'] = self.jwt_identity_config.to_map()

        if self.name is not None:
            result['name'] = self.name

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.dry_run is not None:
            result['dryRun'] = self.dry_run

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.ak_sk_identity_configs = []
        if m.get('akSkIdentityConfigs') is not None:
            for k1 in m.get('akSkIdentityConfigs'):
                temp_model = main_models.AkSkIdentityConfig()
                self.ak_sk_identity_configs.append(temp_model.from_map(k1))

        if m.get('apikeyIdentityConfig') is not None:
            temp_model = main_models.ApiKeyIdentityConfig()
            self.apikey_identity_config = temp_model.from_map(m.get('apikeyIdentityConfig'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('expireAt') is not None:
            self.expire_at = m.get('expireAt')

        if m.get('extInfo') is not None:
            self.ext_info = m.get('extInfo')

        if m.get('gatewayType') is not None:
            self.gateway_type = m.get('gatewayType')

        if m.get('jwtIdentityConfig') is not None:
            temp_model = main_models.JwtIdentityConfig()
            self.jwt_identity_config = temp_model.from_map(m.get('jwtIdentityConfig'))

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('dryRun') is not None:
            self.dry_run = m.get('dryRun')

        return self

