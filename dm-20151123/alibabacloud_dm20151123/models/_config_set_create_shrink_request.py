# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ConfigSetCreateShrinkRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        ip_pool_id: str = None,
        is_public_channel_backoff: bool = None,
        name: str = None,
        validation_option_shrink: str = None,
    ):
        # The description of the configuration set. The description can be up to 50 characters in length.
        self.description = description
        # The ID of the associated IP pool. This parameter is optional.
        self.ip_pool_id = ip_pool_id
        # Specifies whether to fall back to the public channel when an issue occurs with the associated dedicated IP pool.
        # 
        # - true: Falls back to the public channel. During each delivery attempt, the system excludes dedicated IPs that are throttled or blacklisted by the target mailbox provider and prioritizes other available IPs in the pool. If all IPs in the pool are throttled or blacklisted by the mailbox provider, the system automatically uses the public channel to ensure the delivery success rate. The system automatically resumes using dedicated IPs after the throttling or blacklisting is lifted.
        # - false: Does not fall back to the public channel. The system uses only the associated dedicated IP pool. If IPs in the pool are throttled or blacklisted, the system continues to use them, which may cause delivery failures or delays but ensures that the sender IP is always your dedicated IP.
        self.is_public_channel_backoff = is_public_channel_backoff
        # The name of the configuration set. This parameter is required. The name can be up to 50 characters in length and must be unique.
        self.name = name
        # The options for the email address validation feature.
        self.validation_option_shrink = validation_option_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.ip_pool_id is not None:
            result['IpPoolId'] = self.ip_pool_id

        if self.is_public_channel_backoff is not None:
            result['IsPublicChannelBackoff'] = self.is_public_channel_backoff

        if self.name is not None:
            result['Name'] = self.name

        if self.validation_option_shrink is not None:
            result['ValidationOption'] = self.validation_option_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('IpPoolId') is not None:
            self.ip_pool_id = m.get('IpPoolId')

        if m.get('IsPublicChannelBackoff') is not None:
            self.is_public_channel_backoff = m.get('IsPublicChannelBackoff')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ValidationOption') is not None:
            self.validation_option_shrink = m.get('ValidationOption')

        return self

