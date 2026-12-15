# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class CreateLogStoreRequest(DaraModel):
    def __init__(
        self,
        append_meta: bool = None,
        auto_split: bool = None,
        enable_modify: bool = None,
        enable_tracking: bool = None,
        encrypt_conf: main_models.EncryptConf = None,
        hot_ttl: int = None,
        infrequent_access_ttl: int = None,
        logstore_name: str = None,
        max_split_shard: int = None,
        mode: str = None,
        processor_id: str = None,
        resource_group_id: str = None,
        shard_count: int = None,
        sharding_policy: main_models.ShardingPolicy = None,
        telemetry_type: str = None,
        ttl: int = None,
    ):
        # Specifies whether to record the **public IP address** and **log receiving time**. Default value: false.
        # 
        # - true: enables the feature to record the public IP address and log receiving time. After this feature is enabled, Simple Log Service automatically adds the public IP address of the device from which the logs originate and the time when the logs arrive at the server to the tag field of the logs.
        # - false: disables the feature to record the public IP address and log receiving time.
        self.append_meta = append_meta
        # Specifies whether to enable automatic sharding. After this feature is enabled, if the log write traffic continuously exceeds the limit, automatic sharding is triggered to improve the write capacity. When you enable automatic sharding, you must configure the maxSplitShard parameter.
        self.auto_split = auto_split
        # Specifies whether to enable log modification and deletion.
        self.enable_modify = enable_modify
        # Specifies whether to enable the WebTracking feature. Default value: false. You can use the WebTracking feature to collect and analyze user behavior data in browsers or mini programs, such as page views, purchase records, and time on site.
        self.enable_tracking = enable_tracking
        # The encryption configuration structure, which includes the enable, encrypt_type, and user_cmk_info parameters. For more information, see [EncryptConf](https://help.aliyun.com/document_detail/409461.html).
        # 
        # Example 1 (Enable default encryption configuration):
        # ```
        # {
        #     "enable": true,
        #     "encrypt_conf": "default"
        # }
        # ```
        # Example 2 (Enable BYOK encryption):
        # ```
        # {
        #     "enable": true,
        #     "encrypt_conf": "default",
        #     "user_cmk_info": {
        #         "cmk_key_id": "xxxxx",
        #         "arn": "acs:ram::112340000000:role/rolename",
        #         "region": "cn-hangzhou"
        #     }
        # }
        # ```
        self.encrypt_conf = encrypt_conf
        # The retention period of data in the hot tier of the Logstore. Unit: days. Minimum value: 7. The maximum value cannot exceed the value of the ttl parameter. By default, all data is stored in the hot tier within the ttl period.
        # 
        # When the storage time of data exceeds the configured hot data retention period, the data is transitioned to the infrequent access (IA) tier. When you enable the IA tier, the hot data retention period must be at least 7 days. For more information, see [Intelligent tiering](https://help.aliyun.com/document_detail/308645.html).
        # 
        # Examples:
        # - Scenario 1 (Enable only the hot tier for 30 days): `{"ttl": 30}` or `{"ttl": 30, "hot_ttl": 30}`
        # - Scenario 2 (Enable the hot tier for 7 days and the IA tier for 23 days): `{"ttl": 30, "hot_ttl": 7}`
        self.hot_ttl = hot_ttl
        # The IA tier. No minimum retention period is required, but data must be retained for at least 30 days before being transitioned to the archive tier.
        # 
        # When the log retention period is greater than the sum of the hot tier retention period and the IA tier retention period, the remaining retention period is applied to the archive tier.
        # 
        # Examples:
        # - Scenario 1 (Enable the hot tier for 7 days and the IA tier for 23 days): `{"ttl": 30, "hot_ttl": 7}`
        # - Scenario 2 (Enable the hot tier for 7 days, the IA tier for 30 days, and the archive tier for 60 days): `{"ttl": 97, "hot_ttl": 7, "infrequentAccessTTL": 30}`
        # - Scenario 3 (Enable the hot tier for 60 days, the IA tier for 0 days, and the archive tier for 60 days): `{"ttl": 120, "hot_ttl": 60, "infrequentAccessTTL": 0}`
        self.infrequent_access_ttl = infrequent_access_ttl
        # The name of the Logstore. The name must meet the following rules:
        # 
        # - The Logstore name must be unique within the same project.
        # - The name can contain only lowercase letters, digits, hyphens (-), and underscores (_).
        # - The name must start and end with a lowercase letter or a digit.
        # - The name must be 2 to 63 characters in length.
        # 
        # This parameter is required.
        self.logstore_name = logstore_name
        # The maximum number of shards for automatic sharding. Minimum value: 1. Maximum value: 256.
        # 
        # > This parameter is required when the autoSplit parameter is set to true.
        self.max_split_shard = max_split_shard
        # Simple Log Service provides two types of Logstores: Standard and Query.
        # 
        # - **standard**: supports the all-in-one data analytics feature of Simple Log Service. It is suitable for scenarios such as real-time monitoring, interactive analysis, and building a complete observability system.
        # - **query**: supports high-performance queries. The index traffic fee is about half of that of the Standard type, but SQL analysis is not supported. It is suitable for scenarios with large data volumes, long storage periods (weeks or months), and no log analysis requirements.
        self.mode = mode
        # The ID of the write processor.
        self.processor_id = processor_id
        # The ID of the resource group. After you specify this parameter, the Logstore is associated with the resource group.
        self.resource_group_id = resource_group_id
        # The number of shards.
        # 
        # > This operation does not support updating the number of shards. You can modify the number of shards only by calling the SplitShard or MergeShards operation.
        # 
        # This parameter is required.
        self.shard_count = shard_count
        # The hash write configuration. When data is written, logs are routed to shards based on the configured hash policy. Before configuration, ensure that the hash ranges of the shards are even. This may affect the write capacity, so configure it with caution.
        self.sharding_policy = sharding_policy
        # The observable data type. Default value: log data. Valid values:
        # 
        # - **None**: log data. This is the default value.
        # - **Metrics**: time series data.
        self.telemetry_type = telemetry_type
        # The data retention period. Unit: days. Valid values: 1 to 3650. A value of 3650 indicates permanent retention.
        # 
        # This parameter is required.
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

        if self.enable_modify is not None:
            result['enableModify'] = self.enable_modify

        if self.enable_tracking is not None:
            result['enable_tracking'] = self.enable_tracking

        if self.encrypt_conf is not None:
            result['encrypt_conf'] = self.encrypt_conf.to_map()

        if self.hot_ttl is not None:
            result['hot_ttl'] = self.hot_ttl

        if self.infrequent_access_ttl is not None:
            result['infrequentAccessTTL'] = self.infrequent_access_ttl

        if self.logstore_name is not None:
            result['logstoreName'] = self.logstore_name

        if self.max_split_shard is not None:
            result['maxSplitShard'] = self.max_split_shard

        if self.mode is not None:
            result['mode'] = self.mode

        if self.processor_id is not None:
            result['processorId'] = self.processor_id

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        if self.shard_count is not None:
            result['shardCount'] = self.shard_count

        if self.sharding_policy is not None:
            result['shardingPolicy'] = self.sharding_policy.to_map()

        if self.telemetry_type is not None:
            result['telemetryType'] = self.telemetry_type

        if self.ttl is not None:
            result['ttl'] = self.ttl

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appendMeta') is not None:
            self.append_meta = m.get('appendMeta')

        if m.get('autoSplit') is not None:
            self.auto_split = m.get('autoSplit')

        if m.get('enableModify') is not None:
            self.enable_modify = m.get('enableModify')

        if m.get('enable_tracking') is not None:
            self.enable_tracking = m.get('enable_tracking')

        if m.get('encrypt_conf') is not None:
            temp_model = main_models.EncryptConf()
            self.encrypt_conf = temp_model.from_map(m.get('encrypt_conf'))

        if m.get('hot_ttl') is not None:
            self.hot_ttl = m.get('hot_ttl')

        if m.get('infrequentAccessTTL') is not None:
            self.infrequent_access_ttl = m.get('infrequentAccessTTL')

        if m.get('logstoreName') is not None:
            self.logstore_name = m.get('logstoreName')

        if m.get('maxSplitShard') is not None:
            self.max_split_shard = m.get('maxSplitShard')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        if m.get('processorId') is not None:
            self.processor_id = m.get('processorId')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        if m.get('shardCount') is not None:
            self.shard_count = m.get('shardCount')

        if m.get('shardingPolicy') is not None:
            temp_model = main_models.ShardingPolicy()
            self.sharding_policy = temp_model.from_map(m.get('shardingPolicy'))

        if m.get('telemetryType') is not None:
            self.telemetry_type = m.get('telemetryType')

        if m.get('ttl') is not None:
            self.ttl = m.get('ttl')

        return self

