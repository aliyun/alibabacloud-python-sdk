# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_elasticsearch20170613 import models as main_models
from darabonba.model import DaraModel

class CreateInstanceRequest(DaraModel):
    def __init__(
        self,
        client_node_configuration: main_models.ClientNodeConfiguration = None,
        description: str = None,
        elastic_data_node_configuration: main_models.ElasticDataNodeConfiguration = None,
        es_admin_password: str = None,
        es_version: str = None,
        index_node_configuration: main_models.IndexNodeConfiguration = None,
        instance_category: str = None,
        kibana_configuration: main_models.KibanaNodeConfiguration = None,
        master_configuration: main_models.MasterNodeConfiguration = None,
        network_config: main_models.NetworkConfig = None,
        node_amount: int = None,
        node_spec: main_models.NodeSpec = None,
        payment_info: main_models.PaymentInfo = None,
        payment_type: str = None,
        resource_group_id: str = None,
        search_node_configuration: main_models.SearchNodeConfiguration = None,
        tags: List[main_models.CreateInstanceRequestTags] = None,
        warm_node_configuration: main_models.WarmNodeConfiguration = None,
        zone_count: int = None,
        client_token: str = None,
    ):
        # The configuration of the client node.
        self.client_node_configuration = client_node_configuration
        # The name of the instance.
        self.description = description
        # The configuration of the elastic node.
        self.elastic_data_node_configuration = elastic_data_node_configuration
        # The access password of the instance. The password must be 8 to 32 characters in length and contain at least three of the following character types: uppercase letters, lowercase letters, digits, and special characters. Special characters include !@#$%^&*()_+-=.
        # 
        # This parameter is required.
        self.es_admin_password = es_admin_password
        # The version of the instance. Valid values:
        # - 8.5.1_with_X-Pack
        # - 7.10_with_X-Pack
        # - 6.7_with_X-Pack
        # - 7.7_with_X-Pack
        # - 6.8_with_X-Pack
        # - 6.3_with_X-Pack
        # - 5.6_with_X-Pack
        # - 5.5.3_with_X-Pack
        # 
        # > The preceding versions may not include all versions supported by Elasticsearch instances. To view the actually supported versions, call the [GetRegionConfiguration](https://help.aliyun.com/document_detail/254099.html) operation.
        # 
        # This parameter is required.
        self.es_version = es_version
        # The configuration of the index node. This parameter is supported only for instances that use the AI engine.
        self.index_node_configuration = index_node_configuration
        # The edition type. Valid values:
        # - x-pack: creates a Commercial Edition instance or an Advanced Edition instance with Indexing Service and OpenStore disabled.
        # - IS: creates an Advanced Edition instance with Indexing Service or OpenStore enabled.
        self.instance_category = instance_category
        # The configuration of the Kibana node.
        # 
        # > We strongly recommend that you enable the Kibana node.
        self.kibana_configuration = kibana_configuration
        # The configuration of the dedicated master node.
        # > In the China (Beijing), China (Shanghai), China (Hangzhou), and China (Shenzhen) regions, when you call the createInstance operation to create an instance with a next-generation cloud disk-based dedicated master node, you must specify the instance family with the `.new` suffix, such as elasticsearch.sn1ne.large.new.
        self.master_configuration = master_configuration
        # The network configuration.
        # 
        # > You cannot specify an IP address whitelist when creating an instance.
        # 
        # This parameter is required.
        self.network_config = network_config
        # The number of data nodes. Valid values: 2 to 50.
        # 
        # This parameter is required.
        self.node_amount = node_amount
        # The configuration of the data node.
        # 
        # > In the China (Beijing), China (Shanghai), China (Hangzhou), and China (Shenzhen) regions, when you call the createInstance operation to create an instance with a next-generation cloud disk-based data node, you must specify the instance family with the `.new` suffix, such as elasticsearch.sn1ne.large.new.
        self.node_spec = node_spec
        # The billing details of the subscription instance. This parameter is required when you create a subscription instance.
        self.payment_info = payment_info
        # The billing method. Valid values:
        # 
        # - postpaid: pay-as-you-go billing method
        # - prepaid: subscription
        self.payment_type = payment_type
        # The ID of the resource group to which the instance belongs.
        self.resource_group_id = resource_group_id
        # The configuration of the search node. This parameter is supported only for instances that use the AI engine.
        self.search_node_configuration = search_node_configuration
        # The instance label group.
        self.tags = tags
        # The configuration of the warm data node.
        self.warm_node_configuration = warm_node_configuration
        # The number of zones for the instance. Valid values: 1, 2, and 3. Default value: 1.
        self.zone_count = zone_count
        # Ensures the idempotence of the request. The value is generated by the client and must be unique across different requests. The value can be up to 64 ASCII characters in length.
        self.client_token = client_token

    def validate(self):
        if self.client_node_configuration:
            self.client_node_configuration.validate()
        if self.elastic_data_node_configuration:
            self.elastic_data_node_configuration.validate()
        if self.index_node_configuration:
            self.index_node_configuration.validate()
        if self.kibana_configuration:
            self.kibana_configuration.validate()
        if self.master_configuration:
            self.master_configuration.validate()
        if self.network_config:
            self.network_config.validate()
        if self.node_spec:
            self.node_spec.validate()
        if self.payment_info:
            self.payment_info.validate()
        if self.search_node_configuration:
            self.search_node_configuration.validate()
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()
        if self.warm_node_configuration:
            self.warm_node_configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_node_configuration is not None:
            result['clientNodeConfiguration'] = self.client_node_configuration.to_map()

        if self.description is not None:
            result['description'] = self.description

        if self.elastic_data_node_configuration is not None:
            result['elasticDataNodeConfiguration'] = self.elastic_data_node_configuration.to_map()

        if self.es_admin_password is not None:
            result['esAdminPassword'] = self.es_admin_password

        if self.es_version is not None:
            result['esVersion'] = self.es_version

        if self.index_node_configuration is not None:
            result['indexNodeConfiguration'] = self.index_node_configuration.to_map()

        if self.instance_category is not None:
            result['instanceCategory'] = self.instance_category

        if self.kibana_configuration is not None:
            result['kibanaConfiguration'] = self.kibana_configuration.to_map()

        if self.master_configuration is not None:
            result['masterConfiguration'] = self.master_configuration.to_map()

        if self.network_config is not None:
            result['networkConfig'] = self.network_config.to_map()

        if self.node_amount is not None:
            result['nodeAmount'] = self.node_amount

        if self.node_spec is not None:
            result['nodeSpec'] = self.node_spec.to_map()

        if self.payment_info is not None:
            result['paymentInfo'] = self.payment_info.to_map()

        if self.payment_type is not None:
            result['paymentType'] = self.payment_type

        if self.resource_group_id is not None:
            result['resourceGroupId'] = self.resource_group_id

        if self.search_node_configuration is not None:
            result['searchNodeConfiguration'] = self.search_node_configuration.to_map()

        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        if self.warm_node_configuration is not None:
            result['warmNodeConfiguration'] = self.warm_node_configuration.to_map()

        if self.zone_count is not None:
            result['zoneCount'] = self.zone_count

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clientNodeConfiguration') is not None:
            temp_model = main_models.ClientNodeConfiguration()
            self.client_node_configuration = temp_model.from_map(m.get('clientNodeConfiguration'))

        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('elasticDataNodeConfiguration') is not None:
            temp_model = main_models.ElasticDataNodeConfiguration()
            self.elastic_data_node_configuration = temp_model.from_map(m.get('elasticDataNodeConfiguration'))

        if m.get('esAdminPassword') is not None:
            self.es_admin_password = m.get('esAdminPassword')

        if m.get('esVersion') is not None:
            self.es_version = m.get('esVersion')

        if m.get('indexNodeConfiguration') is not None:
            temp_model = main_models.IndexNodeConfiguration()
            self.index_node_configuration = temp_model.from_map(m.get('indexNodeConfiguration'))

        if m.get('instanceCategory') is not None:
            self.instance_category = m.get('instanceCategory')

        if m.get('kibanaConfiguration') is not None:
            temp_model = main_models.KibanaNodeConfiguration()
            self.kibana_configuration = temp_model.from_map(m.get('kibanaConfiguration'))

        if m.get('masterConfiguration') is not None:
            temp_model = main_models.MasterNodeConfiguration()
            self.master_configuration = temp_model.from_map(m.get('masterConfiguration'))

        if m.get('networkConfig') is not None:
            temp_model = main_models.NetworkConfig()
            self.network_config = temp_model.from_map(m.get('networkConfig'))

        if m.get('nodeAmount') is not None:
            self.node_amount = m.get('nodeAmount')

        if m.get('nodeSpec') is not None:
            temp_model = main_models.NodeSpec()
            self.node_spec = temp_model.from_map(m.get('nodeSpec'))

        if m.get('paymentInfo') is not None:
            temp_model = main_models.PaymentInfo()
            self.payment_info = temp_model.from_map(m.get('paymentInfo'))

        if m.get('paymentType') is not None:
            self.payment_type = m.get('paymentType')

        if m.get('resourceGroupId') is not None:
            self.resource_group_id = m.get('resourceGroupId')

        if m.get('searchNodeConfiguration') is not None:
            temp_model = main_models.SearchNodeConfiguration()
            self.search_node_configuration = temp_model.from_map(m.get('searchNodeConfiguration'))

        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.CreateInstanceRequestTags()
                self.tags.append(temp_model.from_map(k1))

        if m.get('warmNodeConfiguration') is not None:
            temp_model = main_models.WarmNodeConfiguration()
            self.warm_node_configuration = temp_model.from_map(m.get('warmNodeConfiguration'))

        if m.get('zoneCount') is not None:
            self.zone_count = m.get('zoneCount')

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        return self

class CreateInstanceRequestTags(DaraModel):
    def __init__(
        self,
        tag_key: str = None,
        tag_value: str = None,
    ):
        # The key of the tag.
        self.tag_key = tag_key
        # The value of the tag.
        self.tag_value = tag_value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tag_key is not None:
            result['tagKey'] = self.tag_key

        if self.tag_value is not None:
            result['tagValue'] = self.tag_value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('tagKey') is not None:
            self.tag_key = m.get('tagKey')

        if m.get('tagValue') is not None:
            self.tag_value = m.get('tagValue')

        return self

