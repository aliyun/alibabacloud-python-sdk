# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cloud_siem20241212 import models as main_models
from darabonba.model import DaraModel

class GetGlobalConfigResponseBody(DaraModel):
    def __init__(
        self,
        global_config: main_models.GetGlobalConfigResponseBodyGlobalConfig = None,
        request_id: str = None,
    ):
        # The queried global configuration.
        self.global_config = global_config
        # The unique identifier of the request, which can be used for troubleshooting.
        self.request_id = request_id

    def validate(self):
        if self.global_config:
            self.global_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.global_config is not None:
            result['GlobalConfig'] = self.global_config.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GlobalConfig') is not None:
            temp_model = main_models.GetGlobalConfigResponseBodyGlobalConfig()
            self.global_config = temp_model.from_map(m.get('GlobalConfig'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetGlobalConfigResponseBodyGlobalConfig(DaraModel):
    def __init__(
        self,
        global_config_name: str = None,
        global_config_value: str = None,
    ):
        # The name of the configuration item queried in this request.
        self.global_config_name = global_config_name
        # The value of the configuration item. The observability configuration is returned as a JSON object string. This value may be empty if the configuration item does not have a corresponding value.
        self.global_config_value = global_config_value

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GlobalConfigName') is not None:
            self.global_config_name = m.get('GlobalConfigName')

        if m.get('GlobalConfigValue') is not None:
            self.global_config_value = m.get('GlobalConfigValue')

        return self

