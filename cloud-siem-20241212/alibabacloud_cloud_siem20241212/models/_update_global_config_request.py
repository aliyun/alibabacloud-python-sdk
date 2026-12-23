# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateGlobalConfigRequest(DaraModel):
    def __init__(
        self,
        global_config_name: str = None,
        global_config_value: str = None,
        lang: str = None,
        region_id: str = None,
        role_for: str = None,
    ):
        # The name of the global configuration item. For example, observability_config indicates the observability configuration.
        # 
        # This parameter is required.
        self.global_config_name = global_config_name
        # The configuration value corresponding to the configuration item. When you update observability_config, pass a complete JSON object string that includes the global switch observabilityEnabled, the health observability switch healthObservabilityEnabled, the metering observability switch meteringObservabilityEnabled, the retention period observabilityTtl, and the storage region observabilityRegionId. The retention period must be at least 7 days. You can use observabilityLang to specify the data language.
        self.global_config_value = global_config_value
        # The language of the returned messages. Set the value to zh for Chinese or en for English. Explicitly specifying this parameter is recommended.
        self.lang = lang
        # The region where the data management center of Cloud Threat Detection and Response is located. Set the value to cn-hangzhou for the Chinese mainland or ap-southeast-1 for regions outside the Chinese mainland.
        self.region_id = region_id
        # The UID of the member accounts specified when the administrator switches to the member accounts view.
        self.role_for = role_for

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.global_config_name is not None:
            result['GlobalConfigName'] = self.global_config_name

        if self.global_config_value is not None:
            result['GlobalConfigValue'] = self.global_config_value

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GlobalConfigName') is not None:
            self.global_config_name = m.get('GlobalConfigName')

        if m.get('GlobalConfigValue') is not None:
            self.global_config_value = m.get('GlobalConfigValue')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        return self

