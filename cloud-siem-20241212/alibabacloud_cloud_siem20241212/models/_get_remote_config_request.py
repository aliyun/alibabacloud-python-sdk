# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetRemoteConfigRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
        region_id: str = None,
        remote_config_parameter: str = None,
        remote_config_type: str = None,
        role_for: int = None,
    ):
        # The language of the response message. Set the value to zh for Chinese or en for English. Explicitly specifying this parameter is recommended.
        self.lang = lang
        # The region where the data management center of Cloud Threat Detection and Response (CTDR) is located. Use cn-hangzhou for the Chinese mainland and ap-southeast-1 for regions outside the Chinese mainland.
        self.region_id = region_id
        # The resource query conditions in the format of a JSON object string. When querying oss_buckets, use regionId to specify the OSS region. This parameter can be omitted when querying oss_regions. When querying kafka_topics or s3_buckets, use secretId to specify the ID of the configured credential.
        self.remote_config_parameter = remote_config_parameter
        # The type of resource to query. For example, set the value to oss_regions to query OSS regions, oss_buckets to query OSS buckets, kafka_topics to query Kafka topics, or s3_buckets to query Amazon S3 buckets.
        # 
        # This parameter is required.
        self.remote_config_type = remote_config_type
        # The UID of the member account specified when the administrator switches to the member account view.
        self.role_for = role_for

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lang is not None:
            result['Lang'] = self.lang

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.remote_config_parameter is not None:
            result['RemoteConfigParameter'] = self.remote_config_parameter

        if self.remote_config_type is not None:
            result['RemoteConfigType'] = self.remote_config_type

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RemoteConfigParameter') is not None:
            self.remote_config_parameter = m.get('RemoteConfigParameter')

        if m.get('RemoteConfigType') is not None:
            self.remote_config_type = m.get('RemoteConfigType')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        return self

