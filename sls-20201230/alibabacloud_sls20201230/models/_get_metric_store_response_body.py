# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class GetMetricStoreResponseBody(DaraModel):
    def __init__(
        self,
        append_meta: bool = None,
        auto_split: bool = None,
        create_time: int = None,
        encrypt_conf: main_models.GetMetricStoreResponseBodyEncryptConf = None,
        hot_ttl: int = None,
        infrequent_access_ttl: int = None,
        last_modify_time: int = None,
        max_split_shard: int = None,
        metric_type: str = None,
        mode: str = None,
        name: str = None,
        processor_id: str = None,
        shard_count: int = None,
        sharding_policy: main_models.ShardingPolicy = None,
        ttl: int = None,
    ):
        # Specifies whether to record the public IP addresses and the time when logs are received.
        self.append_meta = append_meta
        # Specifies whether automatic sharding is enabled.
        self.auto_split = auto_split
        # The time when the Metricstore was created. The value is a UNIX timestamp.
        self.create_time = create_time
        # The data encryption configuration.
        self.encrypt_conf = encrypt_conf
        # The retention period of data in the hot tier. Unit: days.
        self.hot_ttl = hot_ttl
        # The retention period of data in the infrequent access (IA) tier. Unit: days.
        self.infrequent_access_ttl = infrequent_access_ttl
        # The time when the Metricstore was last updated. The value is a UNIX timestamp.
        self.last_modify_time = last_modify_time
        # The maximum number of shards for automatic sharding.
        self.max_split_shard = max_split_shard
        # The type of the Metricstore. Example: prometheus.
        self.metric_type = metric_type
        # The specification type of the Metricstore. Example: standard.
        self.mode = mode
        # The name of the Metricstore.
        self.name = name
        # The ID of the write processor associated with the Metricstore.
        self.processor_id = processor_id
        # The number of shards.
        self.shard_count = shard_count
        # The hash-based write configuration.
        self.sharding_policy = sharding_policy
        # The data retention period. Unit: days.
        self.ttl = ttl

    def validate(self):
        if self.encrypt_conf:
            self.encrypt_conf.validate()
        if self.sharding_policy:
            self.sharding_policy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.append_meta is not None:
            result['appendMeta'] = self.append_meta

        if self.auto_split is not None:
            result['autoSplit'] = self.auto_split

        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.encrypt_conf is not None:
            result['encryptConf'] = self.encrypt_conf.to_map()

        if self.hot_ttl is not None:
            result['hot_ttl'] = self.hot_ttl

        if self.infrequent_access_ttl is not None:
            result['infrequentAccessTTL'] = self.infrequent_access_ttl

        if self.last_modify_time is not None:
            result['lastModifyTime'] = self.last_modify_time

        if self.max_split_shard is not None:
            result['maxSplitShard'] = self.max_split_shard

        if self.metric_type is not None:
            result['metricType'] = self.metric_type

        if self.mode is not None:
            result['mode'] = self.mode

        if self.name is not None:
            result['name'] = self.name

        if self.processor_id is not None:
            result['processorId'] = self.processor_id

        if self.shard_count is not None:
            result['shardCount'] = self.shard_count

        if self.sharding_policy is not None:
            result['shardingPolicy'] = self.sharding_policy.to_map()

        if self.ttl is not None:
            result['ttl'] = self.ttl

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appendMeta') is not None:
            self.append_meta = m.get('appendMeta')

        if m.get('autoSplit') is not None:
            self.auto_split = m.get('autoSplit')

        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('encryptConf') is not None:
            temp_model = main_models.GetMetricStoreResponseBodyEncryptConf()
            self.encrypt_conf = temp_model.from_map(m.get('encryptConf'))

        if m.get('hot_ttl') is not None:
            self.hot_ttl = m.get('hot_ttl')

        if m.get('infrequentAccessTTL') is not None:
            self.infrequent_access_ttl = m.get('infrequentAccessTTL')

        if m.get('lastModifyTime') is not None:
            self.last_modify_time = m.get('lastModifyTime')

        if m.get('maxSplitShard') is not None:
            self.max_split_shard = m.get('maxSplitShard')

        if m.get('metricType') is not None:
            self.metric_type = m.get('metricType')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('processorId') is not None:
            self.processor_id = m.get('processorId')

        if m.get('shardCount') is not None:
            self.shard_count = m.get('shardCount')

        if m.get('shardingPolicy') is not None:
            temp_model = main_models.ShardingPolicy()
            self.sharding_policy = temp_model.from_map(m.get('shardingPolicy'))

        if m.get('ttl') is not None:
            self.ttl = m.get('ttl')

        return self

class GetMetricStoreResponseBodyEncryptConf(DaraModel):
    def __init__(
        self,
        enable: bool = None,
        encrypt_type: str = None,
        user_cmk_info: main_models.GetMetricStoreResponseBodyEncryptConfUserCmkInfo = None,
    ):
        # Specifies whether data encryption is enabled.
        # 
        # This parameter is required.
        self.enable = enable
        # The encryption algorithm.
        self.encrypt_type = encrypt_type
        # The Bring Your Own Key (BYOK) configuration. If this parameter is not configured, the service key of Simple Log Service is used.
        self.user_cmk_info = user_cmk_info

    def validate(self):
        if self.user_cmk_info:
            self.user_cmk_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable is not None:
            result['enable'] = self.enable

        if self.encrypt_type is not None:
            result['encryptType'] = self.encrypt_type

        if self.user_cmk_info is not None:
            result['userCmkInfo'] = self.user_cmk_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('encryptType') is not None:
            self.encrypt_type = m.get('encryptType')

        if m.get('userCmkInfo') is not None:
            temp_model = main_models.GetMetricStoreResponseBodyEncryptConfUserCmkInfo()
            self.user_cmk_info = temp_model.from_map(m.get('userCmkInfo'))

        return self

class GetMetricStoreResponseBodyEncryptConfUserCmkInfo(DaraModel):
    def __init__(
        self,
        arn: str = None,
        cmk_key_id: str = None,
        region_id: str = None,
    ):
        # The ARN of the RAM role.
        # 
        # This parameter is required.
        self.arn = arn
        # The key ID of the customer master key (CMK).
        # 
        # This parameter is required.
        self.cmk_key_id = cmk_key_id
        # The region where the customer master key (CMK) resides. This master key is used for encryption.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.arn is not None:
            result['arn'] = self.arn

        if self.cmk_key_id is not None:
            result['cmkKeyId'] = self.cmk_key_id

        if self.region_id is not None:
            result['regionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('arn') is not None:
            self.arn = m.get('arn')

        if m.get('cmkKeyId') is not None:
            self.cmk_key_id = m.get('cmkKeyId')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        return self

