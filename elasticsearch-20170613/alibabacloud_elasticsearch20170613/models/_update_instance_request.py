# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_elasticsearch20170613 import models as main_models
from darabonba.model import DaraModel

class UpdateInstanceRequest(DaraModel):
    def __init__(
        self,
        client_node_configuration: main_models.ClientNodeConfiguration = None,
        elastic_data_node_configuration: main_models.ElasticDataNodeConfiguration = None,
        index_node_configuration: main_models.IndexNodeConfiguration = None,
        instance_category: str = None,
        kibana_configuration: main_models.KibanaNodeConfiguration = None,
        master_configuration: main_models.MasterNodeConfiguration = None,
        node_amount: int = None,
        node_spec: main_models.NodeSpec = None,
        search_node_configuration: main_models.SearchNodeConfiguration = None,
        update_type: str = None,
        warm_node_configuration: main_models.WarmNodeConfiguration = None,
        client_token: str = None,
        force: bool = None,
        order_action_type: str = None,
    ):
        # The client node configuration.
        self.client_node_configuration = client_node_configuration
        # The elastic node configuration.
        self.elastic_data_node_configuration = elastic_data_node_configuration
        # The index node configuration. This configuration is supported only by AI engine instances.
        self.index_node_configuration = index_node_configuration
        # The edition. Valid values:
        # 
        # - x-pack: Commercial Edition.
        # - advanced: Advanced Edition.
        # - IS: Advanced Edition with Indexing Service enabled.
        # - community: Basic Edition.
        # > To create an Advanced Edition instance with OpenStore enabled, you must also enable Indexing Service.
        self.instance_category = instance_category
        # The Kibana node configuration.
        self.kibana_configuration = kibana_configuration
        # The dedicated master node configuration.
        self.master_configuration = master_configuration
        # The number of nodes.
        self.node_amount = node_amount
        # The data node configuration.
        self.node_spec = node_spec
        # The search node configuration. This configuration is supported only by AI engine instances.
        self.search_node_configuration = search_node_configuration
        # The update type. Valid values:
        # 
        # - normal: in-place update.
        # - blue_green: blue-green update.
        self.update_type = update_type
        # The warm data node configuration.
        self.warm_node_configuration = warm_node_configuration
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the value, but you must ensure that it is unique among different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # Specifies whether to forcibly restart the cluster. Valid values:
        # 
        # - true: yes.
        # - false: no. Default value.
        self.force = force
        # The configuration change type. Valid values:
        # 
        # - upgrade: upgrades the configuration. Default value.
        # - downgrade: downgrades the configuration.
        self.order_action_type = order_action_type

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
        if self.node_spec:
            self.node_spec.validate()
        if self.search_node_configuration:
            self.search_node_configuration.validate()
        if self.warm_node_configuration:
            self.warm_node_configuration.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_node_configuration is not None:
            result['clientNodeConfiguration'] = self.client_node_configuration.to_map()

        if self.elastic_data_node_configuration is not None:
            result['elasticDataNodeConfiguration'] = self.elastic_data_node_configuration.to_map()

        if self.index_node_configuration is not None:
            result['indexNodeConfiguration'] = self.index_node_configuration.to_map()

        if self.instance_category is not None:
            result['instanceCategory'] = self.instance_category

        if self.kibana_configuration is not None:
            result['kibanaConfiguration'] = self.kibana_configuration.to_map()

        if self.master_configuration is not None:
            result['masterConfiguration'] = self.master_configuration.to_map()

        if self.node_amount is not None:
            result['nodeAmount'] = self.node_amount

        if self.node_spec is not None:
            result['nodeSpec'] = self.node_spec.to_map()

        if self.search_node_configuration is not None:
            result['searchNodeConfiguration'] = self.search_node_configuration.to_map()

        if self.update_type is not None:
            result['updateType'] = self.update_type

        if self.warm_node_configuration is not None:
            result['warmNodeConfiguration'] = self.warm_node_configuration.to_map()

        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.force is not None:
            result['force'] = self.force

        if self.order_action_type is not None:
            result['orderActionType'] = self.order_action_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clientNodeConfiguration') is not None:
            temp_model = main_models.ClientNodeConfiguration()
            self.client_node_configuration = temp_model.from_map(m.get('clientNodeConfiguration'))

        if m.get('elasticDataNodeConfiguration') is not None:
            temp_model = main_models.ElasticDataNodeConfiguration()
            self.elastic_data_node_configuration = temp_model.from_map(m.get('elasticDataNodeConfiguration'))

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

        if m.get('nodeAmount') is not None:
            self.node_amount = m.get('nodeAmount')

        if m.get('nodeSpec') is not None:
            temp_model = main_models.NodeSpec()
            self.node_spec = temp_model.from_map(m.get('nodeSpec'))

        if m.get('searchNodeConfiguration') is not None:
            temp_model = main_models.SearchNodeConfiguration()
            self.search_node_configuration = temp_model.from_map(m.get('searchNodeConfiguration'))

        if m.get('updateType') is not None:
            self.update_type = m.get('updateType')

        if m.get('warmNodeConfiguration') is not None:
            temp_model = main_models.WarmNodeConfiguration()
            self.warm_node_configuration = temp_model.from_map(m.get('warmNodeConfiguration'))

        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('force') is not None:
            self.force = m.get('force')

        if m.get('orderActionType') is not None:
            self.order_action_type = m.get('orderActionType')

        return self

