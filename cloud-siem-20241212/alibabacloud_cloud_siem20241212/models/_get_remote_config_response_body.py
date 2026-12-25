# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cloud_siem20241212 import models as main_models
from darabonba.model import DaraModel

class GetRemoteConfigResponseBody(DaraModel):
    def __init__(
        self,
        remote_config: main_models.GetRemoteConfigResponseBodyRemoteConfig = None,
        request_id: str = None,
    ):
        # The resource type, query conditions, and query results.
        self.remote_config = remote_config
        # The unique identifier of the request, which can be used for troubleshooting.
        self.request_id = request_id

    def validate(self):
        if self.remote_config:
            self.remote_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.remote_config is not None:
            result['RemoteConfig'] = self.remote_config.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RemoteConfig') is not None:
            temp_model = main_models.GetRemoteConfigResponseBodyRemoteConfig()
            self.remote_config = temp_model.from_map(m.get('RemoteConfig'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetRemoteConfigResponseBodyRemoteConfig(DaraModel):
    def __init__(
        self,
        remote_config_parameter: str = None,
        remote_config_result: str = None,
        remote_config_type: str = None,
    ):
        # The resource query conditions specified in the request, in the format of a JSON object string.
        self.remote_config_parameter = remote_config_parameter
        # The JSON string of the query result. The content depends on the resource type. For example, when you query oss_buckets, an array of bucket names is returned.
        self.remote_config_result = remote_config_result
        # The type of resource queried in this request.
        self.remote_config_type = remote_config_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.remote_config_parameter is not None:
            result['RemoteConfigParameter'] = self.remote_config_parameter

        if self.remote_config_result is not None:
            result['RemoteConfigResult'] = self.remote_config_result

        if self.remote_config_type is not None:
            result['RemoteConfigType'] = self.remote_config_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RemoteConfigParameter') is not None:
            self.remote_config_parameter = m.get('RemoteConfigParameter')

        if m.get('RemoteConfigResult') is not None:
            self.remote_config_result = m.get('RemoteConfigResult')

        if m.get('RemoteConfigType') is not None:
            self.remote_config_type = m.get('RemoteConfigType')

        return self

