# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class UpdateMetricStoreRequest(DaraModel):
    def __init__(
        self,
        append_meta: bool = None,
        auto_split: bool = None,
        encrypt_conf: main_models.UpdateMetricStoreRequestEncryptConf = None,
        hot_ttl: int = None,
        infrequent_access_ttl: int = None,
        max_split_shard: int = None,
        mode: str = None,
        sharding_policy: main_models.ShardingPolicy = None,
        ttl: int = None,
    ):
        # Specifies whether to record public IP addresses. Default value: false.
        # 
        # - true: Records public IP addresses.
        # - false: Does not record public IP addresses.
        self.append_meta = append_meta
        # Specifies whether to enable automatic sharding.
        self.auto_split = auto_split
        # The data encryption configuration.
        self.encrypt_conf = encrypt_conf
        # Data retention period of data in the hot tier of the Logstore. Unit: days. Valid values: 7 to 3000. The minimum retention period is 7 days. After data retention period of data in the hot tier expires, the data is moved to the infrequent access (IA) tier. For more information, see [Intelligent tiering](https://help.aliyun.com/document_detail/308645.html).
        self.hot_ttl = hot_ttl
        # The retention period of data in the infrequent access (IA) tier. Unit: days. No minimum retention period is required. Data is moved to the archive tier after it is stored in the IA tier for at least 30 days.
        self.infrequent_access_ttl = infrequent_access_ttl
        # The maximum number of shards for automatic sharding. This parameter takes effect only when autoSplit is set to true.
        self.max_split_shard = max_split_shard
        # The type of the Metricstore.
        self.mode = mode
        # The hash write configuration.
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

        if self.encrypt_conf is not None:
            result['encryptConf'] = self.encrypt_conf.to_map()

        if self.hot_ttl is not None:
            result['hot_ttl'] = self.hot_ttl

        if self.infrequent_access_ttl is not None:
            result['infrequentAccessTTL'] = self.infrequent_access_ttl

        if self.max_split_shard is not None:
            result['maxSplitShard'] = self.max_split_shard

        if self.mode is not None:
            result['mode'] = self.mode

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

        if m.get('encryptConf') is not None:
            temp_model = main_models.UpdateMetricStoreRequestEncryptConf()
            self.encrypt_conf = temp_model.from_map(m.get('encryptConf'))

        if m.get('hot_ttl') is not None:
            self.hot_ttl = m.get('hot_ttl')

        if m.get('infrequentAccessTTL') is not None:
            self.infrequent_access_ttl = m.get('infrequentAccessTTL')

        if m.get('maxSplitShard') is not None:
            self.max_split_shard = m.get('maxSplitShard')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('shardingPolicy') is not None:
            temp_model = main_models.ShardingPolicy()
            self.sharding_policy = temp_model.from_map(m.get('shardingPolicy'))

        if m.get('ttl') is not None:
            self.ttl = m.get('ttl')

        return self

class UpdateMetricStoreRequestEncryptConf(DaraModel):
    def __init__(
        self,
        enable: bool = None,
        encrypt_type: str = None,
        user_cmk_info: main_models.UpdateMetricStoreRequestEncryptConfUserCmkInfo = None,
    ):
        # Specifies whether to enable data encryption.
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
            temp_model = main_models.UpdateMetricStoreRequestEncryptConfUserCmkInfo()
            self.user_cmk_info = temp_model.from_map(m.get('userCmkInfo'))

        return self

class UpdateMetricStoreRequestEncryptConfUserCmkInfo(DaraModel):
    def __init__(
        self,
        arn: str = None,
        cmk_key_id: str = None,
        region_id: str = None,
    ):
        # The ARN of the RAM role.
        self.arn = arn
        # The key ID of the customer master key (CMK).
        self.cmk_key_id = cmk_key_id
        # The region where the customer master key (CMK) resides.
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

