# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class CreateLivePackageOriginEndpointRequest(DaraModel):
    def __init__(
        self,
        authorization_code: str = None,
        channel_name: str = None,
        client_token: str = None,
        description: str = None,
        endpoint_name: str = None,
        group_name: str = None,
        ip_blacklist: str = None,
        ip_whitelist: str = None,
        live_packaging_config: main_models.LivePackagingConfig = None,
        manifest_name: str = None,
        protocol: str = None,
        timeshift_vision: int = None,
    ):
        # The authorization code. You must specify at least one of AuthorizationCode and IpWhitelist. The code can be up to 200 characters in length. Format: [A-Za-z0-9-_.]+.
        self.authorization_code = authorization_code
        # The name of the channel.
        # 
        # This parameter is required.
        self.channel_name = channel_name
        # The idempotency parameter.
        self.client_token = client_token
        # The description of the endpoint.
        self.description = description
        # The name of the origin endpoint. The name must be 1 to 200 characters in length and can contain only uppercase and lowercase letters, digits, hyphens (-), and underscores (_). Format: [A-Za-z0-9_-]+.
        # 
        # This parameter is required.
        self.endpoint_name = endpoint_name
        # The name of the channel group.
        # 
        # This parameter is required.
        self.group_name = group_name
        # The IP blacklist. Subnet masks are supported. You cannot configure 0.0.0.0/0. Separate multiple IP addresses with commas (,). The blacklist can be up to 1,000 characters in length.
        self.ip_blacklist = ip_blacklist
        # The IP address whitelist. Subnet masks are supported. You cannot configure 0.0.0.0/0. Separate multiple IP addresses with commas (,). You must specify at least one of IpWhitelist and AuthorizationCode. The whitelist can be up to 1,000 characters in length.
        self.ip_whitelist = ip_whitelist
        # The live packaging configuration.
        self.live_packaging_config = live_packaging_config
        # The name of the manifest. Default value: manifest.
        self.manifest_name = manifest_name
        # The distribution protocol.
        # 
        # This parameter is required.
        self.protocol = protocol
        # The time-shift duration in days. Maximum value: 30. Default value: 0, which indicates that time-shift is not supported.
        self.timeshift_vision = timeshift_vision

    def validate(self):
        if self.live_packaging_config:
            self.live_packaging_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorization_code is not None:
            result['AuthorizationCode'] = self.authorization_code

        if self.channel_name is not None:
            result['ChannelName'] = self.channel_name

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.description is not None:
            result['Description'] = self.description

        if self.endpoint_name is not None:
            result['EndpointName'] = self.endpoint_name

        if self.group_name is not None:
            result['GroupName'] = self.group_name

        if self.ip_blacklist is not None:
            result['IpBlacklist'] = self.ip_blacklist

        if self.ip_whitelist is not None:
            result['IpWhitelist'] = self.ip_whitelist

        if self.live_packaging_config is not None:
            result['LivePackagingConfig'] = self.live_packaging_config.to_map()

        if self.manifest_name is not None:
            result['ManifestName'] = self.manifest_name

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.timeshift_vision is not None:
            result['TimeshiftVision'] = self.timeshift_vision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthorizationCode') is not None:
            self.authorization_code = m.get('AuthorizationCode')

        if m.get('ChannelName') is not None:
            self.channel_name = m.get('ChannelName')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EndpointName') is not None:
            self.endpoint_name = m.get('EndpointName')

        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')

        if m.get('IpBlacklist') is not None:
            self.ip_blacklist = m.get('IpBlacklist')

        if m.get('IpWhitelist') is not None:
            self.ip_whitelist = m.get('IpWhitelist')

        if m.get('LivePackagingConfig') is not None:
            temp_model = main_models.LivePackagingConfig()
            self.live_packaging_config = temp_model.from_map(m.get('LivePackagingConfig'))

        if m.get('ManifestName') is not None:
            self.manifest_name = m.get('ManifestName')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('TimeshiftVision') is not None:
            self.timeshift_vision = m.get('TimeshiftVision')

        return self

