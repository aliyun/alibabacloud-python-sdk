# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dm20151123 import models as main_models
from darabonba.model import DaraModel

class ConfigSetUpdateRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        id: str = None,
        ip_pool_id: str = None,
        is_public_channel_backoff: bool = None,
        name: str = None,
        validation_option: main_models.ConfigSetUpdateRequestValidationOption = None,
    ):
        # The description of the configuration set. The description can be up to 50 characters in length.
        self.description = description
        # The ID of the configuration set. This parameter is required.
        self.id = id
        # The ID of the associated IP pool. This parameter is optional.
        self.ip_pool_id = ip_pool_id
        # Specifies whether to fall back to the public channel for sending when an issue occurs with the associated dedicated IP pool.
        # 
        # - true: Falls back. The system excludes dedicated IPs that are throttled or blacklisted by the destination mailbox provider during each delivery attempt, and prioritizes other available IPs in the pool. If all IPs in the pool are throttled or blacklisted by the provider, the system automatically switches to the public channel to ensure delivery success. The system automatically resumes using dedicated IPs after the throttling or blacklisting is lifted.
        # - false: Does not fall back. The system uses only the associated dedicated IP pool for sending. If IPs in the pool are throttled or blacklisted, the system continues to use them, which may cause delivery failures or delays, but ensures that the sending IPs are always your dedicated IPs.
        self.is_public_channel_backoff = is_public_channel_backoff
        # The name of the configuration set. This parameter is required. The name can be up to 50 characters in length and must be unique.
        self.name = name
        # The options for the email address validation feature.
        self.validation_option = validation_option

    def validate(self):
        if self.validation_option:
            self.validation_option.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.id is not None:
            result['Id'] = self.id

        if self.ip_pool_id is not None:
            result['IpPoolId'] = self.ip_pool_id

        if self.is_public_channel_backoff is not None:
            result['IsPublicChannelBackoff'] = self.is_public_channel_backoff

        if self.name is not None:
            result['Name'] = self.name

        if self.validation_option is not None:
            result['ValidationOption'] = self.validation_option.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IpPoolId') is not None:
            self.ip_pool_id = m.get('IpPoolId')

        if m.get('IsPublicChannelBackoff') is not None:
            self.is_public_channel_backoff = m.get('IsPublicChannelBackoff')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ValidationOption') is not None:
            temp_model = main_models.ConfigSetUpdateRequestValidationOption()
            self.validation_option = temp_model.from_map(m.get('ValidationOption'))

        return self

class ConfigSetUpdateRequestValidationOption(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        forbidden_status_list: List[str] = None,
        forbidden_sub_status_list: List[str] = None,
    ):
        # Specifies whether to enable the email address validation feature.
        # 
        # - true: Enabled. This corresponds to the BASIC_ONLY mode of the ValidateEmail operation.
        # - false: Disabled.
        self.enabled = enabled
        # The list of primary validation statuses for recipient addresses that need to be blocked. The system pre-validates recipient addresses before sending. Emails whose primary validation status matches any status in this list will be rejected.
        self.forbidden_status_list = forbidden_status_list
        # The list of sub-statuses for recipient address validation that need to be blocked. This provides more fine-grained blocking control than primary statuses and takes effect as a union with ForbiddenStatusList. An email is blocked if it matches any status in either list.
        self.forbidden_sub_status_list = forbidden_sub_status_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.forbidden_status_list is not None:
            result['ForbiddenStatusList'] = self.forbidden_status_list

        if self.forbidden_sub_status_list is not None:
            result['ForbiddenSubStatusList'] = self.forbidden_sub_status_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('ForbiddenStatusList') is not None:
            self.forbidden_status_list = m.get('ForbiddenStatusList')

        if m.get('ForbiddenSubStatusList') is not None:
            self.forbidden_sub_status_list = m.get('ForbiddenSubStatusList')

        return self

