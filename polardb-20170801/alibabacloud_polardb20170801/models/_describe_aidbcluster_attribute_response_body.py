# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List, Any

from alibabacloud_polardb20170801 import models as main_models
from darabonba.model import DaraModel

class DescribeAIDBClusterAttributeResponseBody(DaraModel):
    def __init__(
        self,
        ai_node_type: str = None,
        api_key: str = None,
        base_model_name: str = None,
        command: str = None,
        container_env: Dict[str, str] = None,
        creation_time: str = None,
        current_capacity: int = None,
        custom_model_name: str = None,
        custom_oss_bucket_name: str = None,
        custom_oss_bucket_path: str = None,
        custom_oss_path: str = None,
        dbcluster_description: str = None,
        dbcluster_id: str = None,
        dbcluster_status: str = None,
        dbinstance_status_desc: str = None,
        dbnodes: List[main_models.DescribeAIDBClusterAttributeResponseBodyDBNodes] = None,
        dbversion: str = None,
        dedicated_host_model: bool = None,
        deploy_form: str = None,
        direct_command: str = None,
        display_model_name: str = None,
        ecs_security_group_id: str = None,
        endpoint_list: List[main_models.DescribeAIDBClusterAttributeResponseBodyEndpointList] = None,
        engine_metric_collect_enabled: bool = None,
        expire_time: str = None,
        expired: bool = None,
        gateway_id: str = None,
        gpu_metric_collect_enabled: bool = None,
        image_name: str = None,
        inference_engine: str = None,
        internal_ip: str = None,
        items: List[main_models.DescribeAIDBClusterAttributeResponseBodyItems] = None,
        kvcache_instance_id: str = None,
        kube_cluster_id: str = None,
        lock_mode: str = None,
        max_qpm: str = None,
        max_tpm: str = None,
        model_id: Any = None,
        model_name: str = None,
        model_params: Dict[str, Any] = None,
        model_space_name: str = None,
        model_type: str = None,
        oss_path: str = None,
        pay_type: str = None,
        pfs_instance_id: str = None,
        pfs_path: str = None,
        previous_custom_oss_path: str = None,
        public_ip: str = None,
        public_weight_id: str = None,
        region_id: str = None,
        request_id: str = None,
        run_type: str = None,
        security_ipgroups: List[main_models.DescribeAIDBClusterAttributeResponseBodySecurityIPGroups] = None,
        source: str = None,
        storage_type: str = None,
        supported_apis: List[main_models.DescribeAIDBClusterAttributeResponseBodySupportedApis] = None,
        time_slices_info: main_models.DescribeAIDBClusterAttributeResponseBodyTimeSlicesInfo = None,
        time_slices_type: str = None,
        vpcid: str = None,
        v_switch_id: str = None,
        vnode_kubernetes_config: main_models.DescribeAIDBClusterAttributeResponseBodyVnodeKubernetesConfig = None,
        volumes: List[main_models.DescribeAIDBClusterAttributeResponseBodyVolumes] = None,
        zone_id: str = None,
        zone_ids: str = None,
    ):
        # The node type. Valid values:
        # 
        # - **vnode**: ACK-managed.
        # - **container**: logon-enabled container.
        # - **maas**: model service.
        self.ai_node_type = ai_node_type
        # The API key.
        self.api_key = api_key
        # The name of the registered foundation model.
        self.base_model_name = base_model_name
        # The startup command currently used by the model service.
        self.command = command
        # The container environment variable dictionary. The case of business keys and the nested JSON value types are preserved.
        self.container_env = container_env
        # The time when the cluster was created. The time is displayed in ISO 8601 format in UTC (YYYY-MM-DDTHH:mm:ssZ).
        self.creation_time = creation_time
        # The current measured model capacity of the instance. The abstract capacity unit is 1000, which is equivalent to one L20N card.
        self.current_capacity = current_capacity
        # The registered asset name of the custom model.
        self.custom_model_name = custom_model_name
        # The name of the OSS bucket for weights.
        self.custom_oss_bucket_name = custom_oss_bucket_name
        # The path within the OSS bucket for weights.
        self.custom_oss_bucket_path = custom_oss_bucket_path
        # The custom model OSS path currently used by the instance.
        self.custom_oss_path = custom_oss_path
        # The cluster description. Fuzzy match is supported.
        self.dbcluster_description = dbcluster_description
        # The cluster ID.
        self.dbcluster_id = dbcluster_id
        # The cluster status. Valid values:
        # 
        # - **Creating**: The cluster is being created.
        # - **Running**: The cluster is running.
        # - **Deleting**: The cluster is being released.
        # - **DBNodeCreating**: Nodes are being added.
        # - **DBNodeDeleting**: Nodes are being deleted.
        # - **ClassChanging**: The node specifications are being changed. 
        # - **Deleted**: The cluster is released.
        self.dbcluster_status = dbcluster_status
        # The database instance status description. ACTIVATION indicates that the instance is running.
        self.dbinstance_status_desc = dbinstance_status_desc
        # The details of the node information.
        self.dbnodes = dbnodes
        # The cluster version. Valid values:
        # 
        # - **1.0**
        # - **2.0**
        # - **3.0**
        self.dbversion = dbversion
        # Indicates whether the dedicated host mode is used.
        self.dedicated_host_model = dedicated_host_model
        # The deployment mode. Valid values: shared or dedicated. This field is independent of the ModelType asset type.
        self.deploy_form = deploy_form
        # The direct startup command registered for the dedicated model.
        self.direct_command = direct_command
        # The current client-facing invocation name of the model instance.
        self.display_model_name = display_model_name
        # The ID of the security group.
        self.ecs_security_group_id = ecs_security_group_id
        # The list of network endpoint addresses of the instance.
        self.endpoint_list = endpoint_list
        # Indicates whether engine metric collection is enabled. This field is not returned if the status is unknown.
        self.engine_metric_collect_enabled = engine_metric_collect_enabled
        # The expiration time of the cluster.
        # 
        # > A specific value is returned only for clusters whose billing method is **Prepaid** (subscription). For **Postpaid** (pay-as-you-go) clusters, an empty value is returned.
        # 
        # The time is displayed in ISO 8601 format in UTC (YYYY-MM-DDTHH:mm:ssZ).
        self.expire_time = expire_time
        # Indicates whether the cluster has expired. Valid values:
        # 
        # - **true**
        # 
        # - **false**
        self.expired = expired
        # The AI gateway instance ID.
        self.gateway_id = gateway_id
        # Indicates whether GPU metric collection is enabled. This field is not returned if the status is unknown.
        self.gpu_metric_collect_enabled = gpu_metric_collect_enabled
        # The current running image of the single model. This field is empty if the image cannot be determined.
        self.image_name = image_name
        # The model inference engine.
        self.inference_engine = inference_engine
        # The internal IP address.
        self.internal_ip = internal_ip
        # The list of models returned in the space view, or the list of worker nodes returned in the single model view.
        self.items = items
        # The ID of the KVCache instance.
        self.kvcache_instance_id = kvcache_instance_id
        # The ACK cluster ID.
        self.kube_cluster_id = kube_cluster_id
        # The lock mode of the instance. Valid value: **lock**, which indicates that the instance has automatically expired or has an overdue payment.
        self.lock_mode = lock_mode
        # The maximum number of requests per minute.
        self.max_qpm = max_qpm
        # The maximum number of tokens allowed per minute.
        self.max_tpm = max_tpm
        # The valid registration ID of the custom model. This parameter is empty for public models or when the ID is unknown.
        self.model_id = model_id
        # The model name.
        self.model_name = model_name
        # The model parameter dictionary. The case of business keys and the nested JSON value types are preserved.
        self.model_params = model_params
        # The name of the space to which the model belongs.
        self.model_space_name = model_space_name
        # The model type.
        self.model_type = model_type
        # The OSS weight path of the model.
        self.oss_path = oss_path
        # The billing method. Valid values:
        # 
        # - **Postpaid**: pay-as-you-go.
        # - **Prepaid**: subscription.
        self.pay_type = pay_type
        # The ID of the PFS instance for the weight source.
        self.pfs_instance_id = pfs_instance_id
        # The absolute path of the weights in PFS.
        self.pfs_path = pfs_path
        # The custom model OSS path used before the last change.
        self.previous_custom_oss_path = previous_custom_oss_path
        # The public IP address.
        self.public_ip = public_ip
        # The identifier of the public weight model.
        self.public_weight_id = public_weight_id
        # The region ID.
        self.region_id = region_id
        # The request ID.
        self.request_id = request_id
        # The architecture type. Valid values:
        # 
        # - **container**: AI container.
        # - **ainode**: AI node.
        self.run_type = run_type
        # The IP address whitelist groups of the model instance.
        self.security_ipgroups = security_ipgroups
        # The weight source. Valid values: oss, pfs, or public.
        self.source = source
        # The storage type. Valid values for Enterprise Edition:
        # - **PSL5**
        # - **PSL4**
        # 
        # Valid values for Standard Edition:
        # - **ESSDPL0**
        # - **ESSDPL1**
        # - **ESSDPL2**
        # - **ESSDPL3**
        # - **ESSDAUTOPL**
        self.storage_type = storage_type
        # The list of APIs supported by the model.
        self.supported_apis = supported_apis
        # The time slice configuration for pay-as-you-go billing.
        self.time_slices_info = time_slices_info
        # The cycle type of the time slice configuration, such as daily. This field represents the name of the cycle type, not a date or timestamp, and is not subject to time zones or time formats.
        self.time_slices_type = time_slices_type
        # The ID of the virtual private cloud (VPC) specified for zone switching.
        self.vpcid = vpcid
        # The vSwitch ID.
        # 
        # > If VPCId is specified, VSwitchId is required.
        self.v_switch_id = v_switch_id
        # The Kubernetes configuration of the virtual node.
        self.vnode_kubernetes_config = vnode_kubernetes_config
        # The list of data cloud disks.
        self.volumes = volumes
        # The zone ID of the PolarDB cluster node.
        self.zone_id = zone_id
        # The zone ID.
        self.zone_ids = zone_ids

    def validate(self):
        if self.dbnodes:
            for v1 in self.dbnodes:
                 if v1:
                    v1.validate()
        if self.endpoint_list:
            for v1 in self.endpoint_list:
                 if v1:
                    v1.validate()
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()
        if self.security_ipgroups:
            for v1 in self.security_ipgroups:
                 if v1:
                    v1.validate()
        if self.supported_apis:
            for v1 in self.supported_apis:
                 if v1:
                    v1.validate()
        if self.time_slices_info:
            self.time_slices_info.validate()
        if self.vnode_kubernetes_config:
            self.vnode_kubernetes_config.validate()
        if self.volumes:
            for v1 in self.volumes:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ai_node_type is not None:
            result['AiNodeType'] = self.ai_node_type

        if self.api_key is not None:
            result['ApiKey'] = self.api_key

        if self.base_model_name is not None:
            result['BaseModelName'] = self.base_model_name

        if self.command is not None:
            result['Command'] = self.command

        if self.container_env is not None:
            result['ContainerEnv'] = self.container_env

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.current_capacity is not None:
            result['CurrentCapacity'] = self.current_capacity

        if self.custom_model_name is not None:
            result['CustomModelName'] = self.custom_model_name

        if self.custom_oss_bucket_name is not None:
            result['CustomOssBucketName'] = self.custom_oss_bucket_name

        if self.custom_oss_bucket_path is not None:
            result['CustomOssBucketPath'] = self.custom_oss_bucket_path

        if self.custom_oss_path is not None:
            result['CustomOssPath'] = self.custom_oss_path

        if self.dbcluster_description is not None:
            result['DBClusterDescription'] = self.dbcluster_description

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.dbcluster_status is not None:
            result['DBClusterStatus'] = self.dbcluster_status

        if self.dbinstance_status_desc is not None:
            result['DBInstanceStatusDesc'] = self.dbinstance_status_desc

        result['DBNodes'] = []
        if self.dbnodes is not None:
            for k1 in self.dbnodes:
                result['DBNodes'].append(k1.to_map() if k1 else None)

        if self.dbversion is not None:
            result['DBVersion'] = self.dbversion

        if self.dedicated_host_model is not None:
            result['DedicatedHostModel'] = self.dedicated_host_model

        if self.deploy_form is not None:
            result['DeployForm'] = self.deploy_form

        if self.direct_command is not None:
            result['DirectCommand'] = self.direct_command

        if self.display_model_name is not None:
            result['DisplayModelName'] = self.display_model_name

        if self.ecs_security_group_id is not None:
            result['EcsSecurityGroupId'] = self.ecs_security_group_id

        result['EndpointList'] = []
        if self.endpoint_list is not None:
            for k1 in self.endpoint_list:
                result['EndpointList'].append(k1.to_map() if k1 else None)

        if self.engine_metric_collect_enabled is not None:
            result['EngineMetricCollectEnabled'] = self.engine_metric_collect_enabled

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.expired is not None:
            result['Expired'] = self.expired

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.gpu_metric_collect_enabled is not None:
            result['GpuMetricCollectEnabled'] = self.gpu_metric_collect_enabled

        if self.image_name is not None:
            result['ImageName'] = self.image_name

        if self.inference_engine is not None:
            result['InferenceEngine'] = self.inference_engine

        if self.internal_ip is not None:
            result['InternalIp'] = self.internal_ip

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.kvcache_instance_id is not None:
            result['KVCacheInstanceId'] = self.kvcache_instance_id

        if self.kube_cluster_id is not None:
            result['KubeClusterId'] = self.kube_cluster_id

        if self.lock_mode is not None:
            result['LockMode'] = self.lock_mode

        if self.max_qpm is not None:
            result['MaxQPM'] = self.max_qpm

        if self.max_tpm is not None:
            result['MaxTPM'] = self.max_tpm

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.model_params is not None:
            result['ModelParams'] = self.model_params

        if self.model_space_name is not None:
            result['ModelSpaceName'] = self.model_space_name

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.oss_path is not None:
            result['OssPath'] = self.oss_path

        if self.pay_type is not None:
            result['PayType'] = self.pay_type

        if self.pfs_instance_id is not None:
            result['PfsInstanceId'] = self.pfs_instance_id

        if self.pfs_path is not None:
            result['PfsPath'] = self.pfs_path

        if self.previous_custom_oss_path is not None:
            result['PreviousCustomOssPath'] = self.previous_custom_oss_path

        if self.public_ip is not None:
            result['PublicIp'] = self.public_ip

        if self.public_weight_id is not None:
            result['PublicWeightId'] = self.public_weight_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.run_type is not None:
            result['RunType'] = self.run_type

        result['SecurityIPGroups'] = []
        if self.security_ipgroups is not None:
            for k1 in self.security_ipgroups:
                result['SecurityIPGroups'].append(k1.to_map() if k1 else None)

        if self.source is not None:
            result['Source'] = self.source

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        result['SupportedApis'] = []
        if self.supported_apis is not None:
            for k1 in self.supported_apis:
                result['SupportedApis'].append(k1.to_map() if k1 else None)

        if self.time_slices_info is not None:
            result['TimeSlicesInfo'] = self.time_slices_info.to_map()

        if self.time_slices_type is not None:
            result['TimeSlicesType'] = self.time_slices_type

        if self.vpcid is not None:
            result['VPCId'] = self.vpcid

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vnode_kubernetes_config is not None:
            result['VnodeKubernetesConfig'] = self.vnode_kubernetes_config.to_map()

        result['Volumes'] = []
        if self.volumes is not None:
            for k1 in self.volumes:
                result['Volumes'].append(k1.to_map() if k1 else None)

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        if self.zone_ids is not None:
            result['ZoneIds'] = self.zone_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AiNodeType') is not None:
            self.ai_node_type = m.get('AiNodeType')

        if m.get('ApiKey') is not None:
            self.api_key = m.get('ApiKey')

        if m.get('BaseModelName') is not None:
            self.base_model_name = m.get('BaseModelName')

        if m.get('Command') is not None:
            self.command = m.get('Command')

        if m.get('ContainerEnv') is not None:
            self.container_env = m.get('ContainerEnv')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('CurrentCapacity') is not None:
            self.current_capacity = m.get('CurrentCapacity')

        if m.get('CustomModelName') is not None:
            self.custom_model_name = m.get('CustomModelName')

        if m.get('CustomOssBucketName') is not None:
            self.custom_oss_bucket_name = m.get('CustomOssBucketName')

        if m.get('CustomOssBucketPath') is not None:
            self.custom_oss_bucket_path = m.get('CustomOssBucketPath')

        if m.get('CustomOssPath') is not None:
            self.custom_oss_path = m.get('CustomOssPath')

        if m.get('DBClusterDescription') is not None:
            self.dbcluster_description = m.get('DBClusterDescription')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DBClusterStatus') is not None:
            self.dbcluster_status = m.get('DBClusterStatus')

        if m.get('DBInstanceStatusDesc') is not None:
            self.dbinstance_status_desc = m.get('DBInstanceStatusDesc')

        self.dbnodes = []
        if m.get('DBNodes') is not None:
            for k1 in m.get('DBNodes'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyDBNodes()
                self.dbnodes.append(temp_model.from_map(k1))

        if m.get('DBVersion') is not None:
            self.dbversion = m.get('DBVersion')

        if m.get('DedicatedHostModel') is not None:
            self.dedicated_host_model = m.get('DedicatedHostModel')

        if m.get('DeployForm') is not None:
            self.deploy_form = m.get('DeployForm')

        if m.get('DirectCommand') is not None:
            self.direct_command = m.get('DirectCommand')

        if m.get('DisplayModelName') is not None:
            self.display_model_name = m.get('DisplayModelName')

        if m.get('EcsSecurityGroupId') is not None:
            self.ecs_security_group_id = m.get('EcsSecurityGroupId')

        self.endpoint_list = []
        if m.get('EndpointList') is not None:
            for k1 in m.get('EndpointList'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyEndpointList()
                self.endpoint_list.append(temp_model.from_map(k1))

        if m.get('EngineMetricCollectEnabled') is not None:
            self.engine_metric_collect_enabled = m.get('EngineMetricCollectEnabled')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('Expired') is not None:
            self.expired = m.get('Expired')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('GpuMetricCollectEnabled') is not None:
            self.gpu_metric_collect_enabled = m.get('GpuMetricCollectEnabled')

        if m.get('ImageName') is not None:
            self.image_name = m.get('ImageName')

        if m.get('InferenceEngine') is not None:
            self.inference_engine = m.get('InferenceEngine')

        if m.get('InternalIp') is not None:
            self.internal_ip = m.get('InternalIp')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('KVCacheInstanceId') is not None:
            self.kvcache_instance_id = m.get('KVCacheInstanceId')

        if m.get('KubeClusterId') is not None:
            self.kube_cluster_id = m.get('KubeClusterId')

        if m.get('LockMode') is not None:
            self.lock_mode = m.get('LockMode')

        if m.get('MaxQPM') is not None:
            self.max_qpm = m.get('MaxQPM')

        if m.get('MaxTPM') is not None:
            self.max_tpm = m.get('MaxTPM')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModelParams') is not None:
            self.model_params = m.get('ModelParams')

        if m.get('ModelSpaceName') is not None:
            self.model_space_name = m.get('ModelSpaceName')

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('OssPath') is not None:
            self.oss_path = m.get('OssPath')

        if m.get('PayType') is not None:
            self.pay_type = m.get('PayType')

        if m.get('PfsInstanceId') is not None:
            self.pfs_instance_id = m.get('PfsInstanceId')

        if m.get('PfsPath') is not None:
            self.pfs_path = m.get('PfsPath')

        if m.get('PreviousCustomOssPath') is not None:
            self.previous_custom_oss_path = m.get('PreviousCustomOssPath')

        if m.get('PublicIp') is not None:
            self.public_ip = m.get('PublicIp')

        if m.get('PublicWeightId') is not None:
            self.public_weight_id = m.get('PublicWeightId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RunType') is not None:
            self.run_type = m.get('RunType')

        self.security_ipgroups = []
        if m.get('SecurityIPGroups') is not None:
            for k1 in m.get('SecurityIPGroups'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodySecurityIPGroups()
                self.security_ipgroups.append(temp_model.from_map(k1))

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        self.supported_apis = []
        if m.get('SupportedApis') is not None:
            for k1 in m.get('SupportedApis'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodySupportedApis()
                self.supported_apis.append(temp_model.from_map(k1))

        if m.get('TimeSlicesInfo') is not None:
            temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyTimeSlicesInfo()
            self.time_slices_info = temp_model.from_map(m.get('TimeSlicesInfo'))

        if m.get('TimeSlicesType') is not None:
            self.time_slices_type = m.get('TimeSlicesType')

        if m.get('VPCId') is not None:
            self.vpcid = m.get('VPCId')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VnodeKubernetesConfig') is not None:
            temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyVnodeKubernetesConfig()
            self.vnode_kubernetes_config = temp_model.from_map(m.get('VnodeKubernetesConfig'))

        self.volumes = []
        if m.get('Volumes') is not None:
            for k1 in m.get('Volumes'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyVolumes()
                self.volumes.append(temp_model.from_map(k1))

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        if m.get('ZoneIds') is not None:
            self.zone_ids = m.get('ZoneIds')

        return self

class DescribeAIDBClusterAttributeResponseBodyVolumes(DaraModel):
    def __init__(
        self,
        mount_path: str = None,
        name: str = None,
        size_gb: str = None,
        storage_category: str = None,
        storage_type: str = None,
    ):
        # The mount path in the container.
        self.mount_path = mount_path
        # The name of the cloud disk.
        self.name = name
        # The storage size.
        self.size_gb = size_gb
        # The storage type.
        self.storage_category = storage_category
        # The storage class.
        self.storage_type = storage_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mount_path is not None:
            result['MountPath'] = self.mount_path

        if self.name is not None:
            result['Name'] = self.name

        if self.size_gb is not None:
            result['SizeGB'] = self.size_gb

        if self.storage_category is not None:
            result['StorageCategory'] = self.storage_category

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MountPath') is not None:
            self.mount_path = m.get('MountPath')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SizeGB') is not None:
            self.size_gb = m.get('SizeGB')

        if m.get('StorageCategory') is not None:
            self.storage_category = m.get('StorageCategory')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        return self

class DescribeAIDBClusterAttributeResponseBodyVnodeKubernetesConfig(DaraModel):
    def __init__(
        self,
        labels: List[main_models.DescribeAIDBClusterAttributeResponseBodyVnodeKubernetesConfigLabels] = None,
        taints: List[main_models.DescribeAIDBClusterAttributeResponseBodyVnodeKubernetesConfigTaints] = None,
    ):
        # The list of Kubernetes node labels.
        self.labels = labels
        # The list of Kubernetes node taints.
        self.taints = taints

    def validate(self):
        if self.labels:
            for v1 in self.labels:
                 if v1:
                    v1.validate()
        if self.taints:
            for v1 in self.taints:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Labels'] = []
        if self.labels is not None:
            for k1 in self.labels:
                result['Labels'].append(k1.to_map() if k1 else None)

        result['Taints'] = []
        if self.taints is not None:
            for k1 in self.taints:
                result['Taints'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.labels = []
        if m.get('Labels') is not None:
            for k1 in m.get('Labels'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyVnodeKubernetesConfigLabels()
                self.labels.append(temp_model.from_map(k1))

        self.taints = []
        if m.get('Taints') is not None:
            for k1 in m.get('Taints'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyVnodeKubernetesConfigTaints()
                self.taints.append(temp_model.from_map(k1))

        return self

class DescribeAIDBClusterAttributeResponseBodyVnodeKubernetesConfigTaints(DaraModel):
    def __init__(
        self,
        effect: str = None,
        key: str = None,
        value: str = None,
    ):
        # The scheduling effect of the node taint.
        self.effect = effect
        # The key of the node taint.
        self.key = key
        # The value of the node taint.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.effect is not None:
            result['Effect'] = self.effect

        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Effect') is not None:
            self.effect = m.get('Effect')

        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class DescribeAIDBClusterAttributeResponseBodyVnodeKubernetesConfigLabels(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The key of the node label.
        self.key = key
        # The value of the node label.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class DescribeAIDBClusterAttributeResponseBodyTimeSlicesInfo(DaraModel):
    def __init__(
        self,
        time_slices: List[main_models.DescribeAIDBClusterAttributeResponseBodyTimeSlicesInfoTimeSlices] = None,
    ):
        # The list of time slices for pay-as-you-go billing.
        self.time_slices = time_slices

    def validate(self):
        if self.time_slices:
            for v1 in self.time_slices:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['TimeSlices'] = []
        if self.time_slices is not None:
            for k1 in self.time_slices:
                result['TimeSlices'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.time_slices = []
        if m.get('TimeSlices') is not None:
            for k1 in m.get('TimeSlices'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyTimeSlicesInfoTimeSlices()
                self.time_slices.append(temp_model.from_map(k1))

        return self

class DescribeAIDBClusterAttributeResponseBodyTimeSlicesInfoTimeSlices(DaraModel):
    def __init__(
        self,
        begin_time: str = None,
        end_time: str = None,
    ):
        # The start time of the time slice, in HH:mm format.
        self.begin_time = begin_time
        # The end time of the time slice, in HH:mm format.
        self.end_time = end_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.begin_time is not None:
            result['BeginTime'] = self.begin_time

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BeginTime') is not None:
            self.begin_time = m.get('BeginTime')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        return self

class DescribeAIDBClusterAttributeResponseBodySupportedApis(DaraModel):
    def __init__(
        self,
        api_name: str = None,
        generation_mode: str = None,
        path: str = None,
        protocol: str = None,
    ):
        # The name of the API supported by the database node.
        self.api_name = api_name
        # The generation mode of the API.
        self.generation_mode = generation_mode
        # The path of the supported API.
        self.path = path
        # The protocol type of the supported API.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_name is not None:
            result['ApiName'] = self.api_name

        if self.generation_mode is not None:
            result['GenerationMode'] = self.generation_mode

        if self.path is not None:
            result['Path'] = self.path

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApiName') is not None:
            self.api_name = m.get('ApiName')

        if m.get('GenerationMode') is not None:
            self.generation_mode = m.get('GenerationMode')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        return self

class DescribeAIDBClusterAttributeResponseBodySecurityIPGroups(DaraModel):
    def __init__(
        self,
        dbinstance_iparray_attribute: str = None,
        dbinstance_iparray_name: str = None,
        security_ips: str = None,
    ):
        # The attribute of the whitelist group.
        self.dbinstance_iparray_attribute = dbinstance_iparray_attribute
        # The name of the whitelist group.
        self.dbinstance_iparray_name = dbinstance_iparray_name
        # The list of IP addresses in the whitelist.
        self.security_ips = security_ips

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbinstance_iparray_attribute is not None:
            result['DBInstanceIPArrayAttribute'] = self.dbinstance_iparray_attribute

        if self.dbinstance_iparray_name is not None:
            result['DBInstanceIPArrayName'] = self.dbinstance_iparray_name

        if self.security_ips is not None:
            result['SecurityIps'] = self.security_ips

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBInstanceIPArrayAttribute') is not None:
            self.dbinstance_iparray_attribute = m.get('DBInstanceIPArrayAttribute')

        if m.get('DBInstanceIPArrayName') is not None:
            self.dbinstance_iparray_name = m.get('DBInstanceIPArrayName')

        if m.get('SecurityIps') is not None:
            self.security_ips = m.get('SecurityIps')

        return self

class DescribeAIDBClusterAttributeResponseBodyItems(DaraModel):
    def __init__(
        self,
        child_volumes: List[main_models.DescribeAIDBClusterAttributeResponseBodyItemsChildVolumes] = None,
        command: str = None,
        container_env: Dict[str, str] = None,
        cpu_cores: str = None,
        creation_time: str = None,
        current_capacity: int = None,
        custom_model_name: str = None,
        dbinstance_class: str = None,
        dbinstance_status: str = None,
        dbinstance_status_desc: str = None,
        dbnode_class: str = None,
        dbnode_description: str = None,
        dbnode_id: str = None,
        dbnode_status: str = None,
        dedicated_host_model: bool = None,
        deploy_form: str = None,
        direct_command: str = None,
        display_model_name: str = None,
        gpu: str = None,
        image_name: str = None,
        link_ip: str = None,
        log_index: str = None,
        memory_size: str = None,
        model_id: Any = None,
        model_name: str = None,
        model_params: Dict[str, Any] = None,
        model_space_name: str = None,
        model_type: str = None,
        public_ip: str = None,
        supported_apis: List[main_models.DescribeAIDBClusterAttributeResponseBodyItemsSupportedApis] = None,
        vnode_id: str = None,
        vpcid: str = None,
        v_switch_id: str = None,
        zone_id: str = None,
    ):
        # The list of data cloud disks.
        self.child_volumes = child_volumes
        # The startup command currently used by the model. This field is an empty string if no record exists.
        self.command = command
        # The container environment variable dictionary. The case of business keys and the nested JSON value types are preserved.
        self.container_env = container_env
        # The number of CPU cores of the node.
        self.cpu_cores = cpu_cores
        # The creation time.
        self.creation_time = creation_time
        # The capacity of the model instance. This field is not returned if the read operation fails.
        self.current_capacity = current_capacity
        # The registered asset name of the custom model.
        self.custom_model_name = custom_model_name
        # The specification code of the model instance. This parameter is empty when the code cannot be determined.
        self.dbinstance_class = dbinstance_class
        # The instance status of the model. This field uses the same criteria as the single instance view.
        self.dbinstance_status = dbinstance_status
        # The description of the model instance status.
        self.dbinstance_status_desc = dbinstance_status_desc
        # The cluster specifications.
        self.dbnode_class = dbnode_class
        # The node description.
        self.dbnode_description = dbnode_description
        # The node ID.
        self.dbnode_id = dbnode_id
        # The node status. Valid values:
        # * **Creating**: The node is being created. 
        # * **Running**: The node is running. 
        # * **Deleting**: The node is being deleted.  
        # * **Rebooting**: The node is being restarted.  
        # * **DBNodeCreating**: Nodes are being added.  
        # * **DBNodeDeleting**: Nodes are being deleted. 
        # * **ClassChanging**: The node specifications are being modified.  
        # * **MinorVersionUpgrading**: The minor version is being upgraded.
        # * **Maintaining**: The instance is being maintained.  
        # * **Switching**: The node is being switched.
        self.dbnode_status = dbnode_status
        # The collection gating identifier of the dedicated model. For the deployment form, see DeployForm. This parameter is not returned when the identifier is unknown.
        self.dedicated_host_model = dedicated_host_model
        # The deployment form. Valid values: shared and dedicated. This value is not inferred from DedicatedHostModel.
        self.deploy_form = deploy_form
        # The direct startup command registered for the dedicated model.
        self.direct_command = direct_command
        # The current client-facing invocation name of the model instance.
        self.display_model_name = display_model_name
        # The number of GPUs.
        self.gpu = gpu
        # The current running image of the single model. This parameter is empty when the image is unknown, and no fallback image is registered.
        self.image_name = image_name
        # The private IP address.
        self.link_ip = link_ip
        # The worker node log indexing.
        self.log_index = log_index
        # The memory size of the node. Unit: MB.
        self.memory_size = memory_size
        # The valid registration ID of the custom model. This parameter is empty for public models or when the ID is unknown.
        self.model_id = model_id
        # The original name of the model asset. For the invocation name, refer to DisplayModelName.
        self.model_name = model_name
        # The model parameter dictionary. The case of business keys and the nested JSON value types are preserved.
        self.model_params = model_params
        # The name of the space to which the model belongs.
        self.model_space_name = model_space_name
        # The model type.
        self.model_type = model_type
        # The public IP address.
        self.public_ip = public_ip
        # The supported APIs.
        self.supported_apis = supported_apis
        # The ID of the Kubernetes virtual node.
        self.vnode_id = vnode_id
        # The VPC ID.
        self.vpcid = vpcid
        # The vSwitch ID.
        self.v_switch_id = v_switch_id
        # The zone.
        self.zone_id = zone_id

    def validate(self):
        if self.child_volumes:
            for v1 in self.child_volumes:
                 if v1:
                    v1.validate()
        if self.supported_apis:
            for v1 in self.supported_apis:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ChildVolumes'] = []
        if self.child_volumes is not None:
            for k1 in self.child_volumes:
                result['ChildVolumes'].append(k1.to_map() if k1 else None)

        if self.command is not None:
            result['Command'] = self.command

        if self.container_env is not None:
            result['ContainerEnv'] = self.container_env

        if self.cpu_cores is not None:
            result['CpuCores'] = self.cpu_cores

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.current_capacity is not None:
            result['CurrentCapacity'] = self.current_capacity

        if self.custom_model_name is not None:
            result['CustomModelName'] = self.custom_model_name

        if self.dbinstance_class is not None:
            result['DBInstanceClass'] = self.dbinstance_class

        if self.dbinstance_status is not None:
            result['DBInstanceStatus'] = self.dbinstance_status

        if self.dbinstance_status_desc is not None:
            result['DBInstanceStatusDesc'] = self.dbinstance_status_desc

        if self.dbnode_class is not None:
            result['DBNodeClass'] = self.dbnode_class

        if self.dbnode_description is not None:
            result['DBNodeDescription'] = self.dbnode_description

        if self.dbnode_id is not None:
            result['DBNodeId'] = self.dbnode_id

        if self.dbnode_status is not None:
            result['DBNodeStatus'] = self.dbnode_status

        if self.dedicated_host_model is not None:
            result['DedicatedHostModel'] = self.dedicated_host_model

        if self.deploy_form is not None:
            result['DeployForm'] = self.deploy_form

        if self.direct_command is not None:
            result['DirectCommand'] = self.direct_command

        if self.display_model_name is not None:
            result['DisplayModelName'] = self.display_model_name

        if self.gpu is not None:
            result['GPU'] = self.gpu

        if self.image_name is not None:
            result['ImageName'] = self.image_name

        if self.link_ip is not None:
            result['LinkIP'] = self.link_ip

        if self.log_index is not None:
            result['LogIndex'] = self.log_index

        if self.memory_size is not None:
            result['MemorySize'] = self.memory_size

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.model_params is not None:
            result['ModelParams'] = self.model_params

        if self.model_space_name is not None:
            result['ModelSpaceName'] = self.model_space_name

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.public_ip is not None:
            result['PublicIp'] = self.public_ip

        result['SupportedApis'] = []
        if self.supported_apis is not None:
            for k1 in self.supported_apis:
                result['SupportedApis'].append(k1.to_map() if k1 else None)

        if self.vnode_id is not None:
            result['VNodeId'] = self.vnode_id

        if self.vpcid is not None:
            result['VPCId'] = self.vpcid

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.child_volumes = []
        if m.get('ChildVolumes') is not None:
            for k1 in m.get('ChildVolumes'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyItemsChildVolumes()
                self.child_volumes.append(temp_model.from_map(k1))

        if m.get('Command') is not None:
            self.command = m.get('Command')

        if m.get('ContainerEnv') is not None:
            self.container_env = m.get('ContainerEnv')

        if m.get('CpuCores') is not None:
            self.cpu_cores = m.get('CpuCores')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('CurrentCapacity') is not None:
            self.current_capacity = m.get('CurrentCapacity')

        if m.get('CustomModelName') is not None:
            self.custom_model_name = m.get('CustomModelName')

        if m.get('DBInstanceClass') is not None:
            self.dbinstance_class = m.get('DBInstanceClass')

        if m.get('DBInstanceStatus') is not None:
            self.dbinstance_status = m.get('DBInstanceStatus')

        if m.get('DBInstanceStatusDesc') is not None:
            self.dbinstance_status_desc = m.get('DBInstanceStatusDesc')

        if m.get('DBNodeClass') is not None:
            self.dbnode_class = m.get('DBNodeClass')

        if m.get('DBNodeDescription') is not None:
            self.dbnode_description = m.get('DBNodeDescription')

        if m.get('DBNodeId') is not None:
            self.dbnode_id = m.get('DBNodeId')

        if m.get('DBNodeStatus') is not None:
            self.dbnode_status = m.get('DBNodeStatus')

        if m.get('DedicatedHostModel') is not None:
            self.dedicated_host_model = m.get('DedicatedHostModel')

        if m.get('DeployForm') is not None:
            self.deploy_form = m.get('DeployForm')

        if m.get('DirectCommand') is not None:
            self.direct_command = m.get('DirectCommand')

        if m.get('DisplayModelName') is not None:
            self.display_model_name = m.get('DisplayModelName')

        if m.get('GPU') is not None:
            self.gpu = m.get('GPU')

        if m.get('ImageName') is not None:
            self.image_name = m.get('ImageName')

        if m.get('LinkIP') is not None:
            self.link_ip = m.get('LinkIP')

        if m.get('LogIndex') is not None:
            self.log_index = m.get('LogIndex')

        if m.get('MemorySize') is not None:
            self.memory_size = m.get('MemorySize')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModelParams') is not None:
            self.model_params = m.get('ModelParams')

        if m.get('ModelSpaceName') is not None:
            self.model_space_name = m.get('ModelSpaceName')

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('PublicIp') is not None:
            self.public_ip = m.get('PublicIp')

        self.supported_apis = []
        if m.get('SupportedApis') is not None:
            for k1 in m.get('SupportedApis'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyItemsSupportedApis()
                self.supported_apis.append(temp_model.from_map(k1))

        if m.get('VNodeId') is not None:
            self.vnode_id = m.get('VNodeId')

        if m.get('VPCId') is not None:
            self.vpcid = m.get('VPCId')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class DescribeAIDBClusterAttributeResponseBodyItemsSupportedApis(DaraModel):
    def __init__(
        self,
        api_name: str = None,
        generation_mode: str = None,
        path: str = None,
        protocol: str = None,
    ):
        # The name of the API supported by the database node.
        self.api_name = api_name
        # The generation mode of the API.
        self.generation_mode = generation_mode
        # The path of the supported API.
        self.path = path
        # The protocol type of the supported API.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_name is not None:
            result['ApiName'] = self.api_name

        if self.generation_mode is not None:
            result['GenerationMode'] = self.generation_mode

        if self.path is not None:
            result['Path'] = self.path

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApiName') is not None:
            self.api_name = m.get('ApiName')

        if m.get('GenerationMode') is not None:
            self.generation_mode = m.get('GenerationMode')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        return self

class DescribeAIDBClusterAttributeResponseBodyItemsChildVolumes(DaraModel):
    def __init__(
        self,
        mount_path: str = None,
        name: str = None,
        size_gb: str = None,
        storage_category: str = None,
        storage_type: str = None,
    ):
        # The actual mount path.
        self.mount_path = mount_path
        # The name of the cloud disk.
        self.name = name
        # The size of the cloud disk.
        self.size_gb = size_gb
        # The storage type.
        self.storage_category = storage_category
        # The storage class.
        self.storage_type = storage_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mount_path is not None:
            result['MountPath'] = self.mount_path

        if self.name is not None:
            result['Name'] = self.name

        if self.size_gb is not None:
            result['SizeGB'] = self.size_gb

        if self.storage_category is not None:
            result['StorageCategory'] = self.storage_category

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MountPath') is not None:
            self.mount_path = m.get('MountPath')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SizeGB') is not None:
            self.size_gb = m.get('SizeGB')

        if m.get('StorageCategory') is not None:
            self.storage_category = m.get('StorageCategory')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        return self

class DescribeAIDBClusterAttributeResponseBodyEndpointList(DaraModel):
    def __init__(
        self,
        net_info_items: List[main_models.DescribeAIDBClusterAttributeResponseBodyEndpointListNetInfoItems] = None,
    ):
        # The list of network information of the instance.
        self.net_info_items = net_info_items

    def validate(self):
        if self.net_info_items:
            for v1 in self.net_info_items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['NetInfoItems'] = []
        if self.net_info_items is not None:
            for k1 in self.net_info_items:
                result['NetInfoItems'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.net_info_items = []
        if m.get('NetInfoItems') is not None:
            for k1 in m.get('NetInfoItems'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyEndpointListNetInfoItems()
                self.net_info_items.append(temp_model.from_map(k1))

        return self

class DescribeAIDBClusterAttributeResponseBodyEndpointListNetInfoItems(DaraModel):
    def __init__(
        self,
        connection_string: str = None,
        net_type: str = None,
        port: str = None,
    ):
        # The database endpoint.
        self.connection_string = connection_string
        # The network type of the connection string. Valid values:
        # 
        # - **Public**: public endpoint.
        # - **Private**: private endpoint.
        # - **Inner**: private endpoint (classic network).
        self.net_type = net_type
        # The port number.
        self.port = port

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connection_string is not None:
            result['ConnectionString'] = self.connection_string

        if self.net_type is not None:
            result['NetType'] = self.net_type

        if self.port is not None:
            result['Port'] = self.port

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectionString') is not None:
            self.connection_string = m.get('ConnectionString')

        if m.get('NetType') is not None:
            self.net_type = m.get('NetType')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        return self

class DescribeAIDBClusterAttributeResponseBodyDBNodes(DaraModel):
    def __init__(
        self,
        child_volumes: List[main_models.DescribeAIDBClusterAttributeResponseBodyDBNodesChildVolumes] = None,
        command: str = None,
        container_env: Dict[str, str] = None,
        cpu_cores: str = None,
        creation_time: str = None,
        current_capacity: int = None,
        custom_model_name: str = None,
        dbinstance_class: str = None,
        dbinstance_status: str = None,
        dbinstance_status_desc: str = None,
        dbnode_class: str = None,
        dbnode_description: str = None,
        dbnode_id: str = None,
        dbnode_status: str = None,
        dedicated_host_model: bool = None,
        deploy_form: str = None,
        direct_command: str = None,
        display_model_name: str = None,
        gpu: str = None,
        image_name: str = None,
        link_ip: str = None,
        log_index: str = None,
        memory_size: str = None,
        model_id: Any = None,
        model_name: str = None,
        model_params: Dict[str, Any] = None,
        model_space_name: str = None,
        model_type: str = None,
        public_ip: str = None,
        supported_apis: List[main_models.DescribeAIDBClusterAttributeResponseBodyDBNodesSupportedApis] = None,
        vnode_id: str = None,
        vpcid: str = None,
        v_switch_id: str = None,
        zone_id: str = None,
    ):
        # The list of data cloud disks.
        self.child_volumes = child_volumes
        # The startup command currently used by the model. This field is an empty string if no record exists.
        self.command = command
        # The container environment variable dictionary. The case of business keys and the nested JSON value types are preserved.
        self.container_env = container_env
        # The number of CPU cores of the node.
        self.cpu_cores = cpu_cores
        # The creation time.
        # 
        # The time follows the ISO 8601 standard in the yyyy-MM-ddTHH:mm:ssZ format. The time is displayed in UTC.
        self.creation_time = creation_time
        # The capacity of the model instance. This field is not returned if the read operation fails.
        self.current_capacity = current_capacity
        # The registered asset name of the custom model.
        self.custom_model_name = custom_model_name
        # The specification code of the model instance. This parameter is empty when the code cannot be determined.
        self.dbinstance_class = dbinstance_class
        # The model instance status. This uses the same criteria as the single-instance view.
        self.dbinstance_status = dbinstance_status
        # The description of the model instance status.
        self.dbinstance_status_desc = dbinstance_status_desc
        # The cluster specifications.
        self.dbnode_class = dbnode_class
        # The node description.
        self.dbnode_description = dbnode_description
        # The node ID.
        self.dbnode_id = dbnode_id
        # The node status. Valid values:
        # * **Creating**: The node is being created. 
        # * **Running**: The node is running. 
        # * **Deleting**: The node is being deleted.  
        # * **Rebooting**: The node is being restarted.  
        # * **DBNodeCreating**: Nodes are being added.  
        # * **DBNodeDeleting**: Nodes are being deleted. 
        # * **ClassChanging**: The node specifications are being modified.  
        # * **MinorVersionUpgrading**: The minor version is being upgraded.
        # * **Maintaining**: The instance is being maintained.  
        # * **Switching**: The node is being switched.
        self.dbnode_status = dbnode_status
        # The collection gating identifier of the dedicated model. For the deployment form, see DeployForm. This parameter is not returned when the identifier is unknown.
        self.dedicated_host_model = dedicated_host_model
        # The deployment form. Valid values: shared and dedicated. This value is not inferred from DedicatedHostModel.
        self.deploy_form = deploy_form
        # The direct startup command registered for the dedicated model.
        self.direct_command = direct_command
        # The current client-facing invocation name of the model instance.
        self.display_model_name = display_model_name
        # The number of GPUs.
        self.gpu = gpu
        # The current running image of the single model. This parameter is empty when the image is unknown, and no fallback image is registered.
        self.image_name = image_name
        # The private IP address.
        self.link_ip = link_ip
        # The log indexing of the worker node.
        self.log_index = log_index
        # The memory size of the node. Unit: MB.
        self.memory_size = memory_size
        # The valid registration ID of the custom model. This parameter is empty for public models or when the ID is unknown.
        self.model_id = model_id
        # The model name.
        self.model_name = model_name
        # The model parameter dictionary. The case of business keys and the nested JSON value types are preserved.
        self.model_params = model_params
        # The name of the space to which the model belongs.
        self.model_space_name = model_space_name
        # The model type.
        self.model_type = model_type
        # The public IP address.
        self.public_ip = public_ip
        # The supported APIs.
        self.supported_apis = supported_apis
        # The ID of the Kubernetes virtual node.
        self.vnode_id = vnode_id
        # The VPC ID.
        self.vpcid = vpcid
        # The vSwitch ID.
        self.v_switch_id = v_switch_id
        # The zone.
        self.zone_id = zone_id

    def validate(self):
        if self.child_volumes:
            for v1 in self.child_volumes:
                 if v1:
                    v1.validate()
        if self.supported_apis:
            for v1 in self.supported_apis:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ChildVolumes'] = []
        if self.child_volumes is not None:
            for k1 in self.child_volumes:
                result['ChildVolumes'].append(k1.to_map() if k1 else None)

        if self.command is not None:
            result['Command'] = self.command

        if self.container_env is not None:
            result['ContainerEnv'] = self.container_env

        if self.cpu_cores is not None:
            result['CpuCores'] = self.cpu_cores

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.current_capacity is not None:
            result['CurrentCapacity'] = self.current_capacity

        if self.custom_model_name is not None:
            result['CustomModelName'] = self.custom_model_name

        if self.dbinstance_class is not None:
            result['DBInstanceClass'] = self.dbinstance_class

        if self.dbinstance_status is not None:
            result['DBInstanceStatus'] = self.dbinstance_status

        if self.dbinstance_status_desc is not None:
            result['DBInstanceStatusDesc'] = self.dbinstance_status_desc

        if self.dbnode_class is not None:
            result['DBNodeClass'] = self.dbnode_class

        if self.dbnode_description is not None:
            result['DBNodeDescription'] = self.dbnode_description

        if self.dbnode_id is not None:
            result['DBNodeId'] = self.dbnode_id

        if self.dbnode_status is not None:
            result['DBNodeStatus'] = self.dbnode_status

        if self.dedicated_host_model is not None:
            result['DedicatedHostModel'] = self.dedicated_host_model

        if self.deploy_form is not None:
            result['DeployForm'] = self.deploy_form

        if self.direct_command is not None:
            result['DirectCommand'] = self.direct_command

        if self.display_model_name is not None:
            result['DisplayModelName'] = self.display_model_name

        if self.gpu is not None:
            result['GPU'] = self.gpu

        if self.image_name is not None:
            result['ImageName'] = self.image_name

        if self.link_ip is not None:
            result['LinkIP'] = self.link_ip

        if self.log_index is not None:
            result['LogIndex'] = self.log_index

        if self.memory_size is not None:
            result['MemorySize'] = self.memory_size

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.model_params is not None:
            result['ModelParams'] = self.model_params

        if self.model_space_name is not None:
            result['ModelSpaceName'] = self.model_space_name

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.public_ip is not None:
            result['PublicIp'] = self.public_ip

        result['SupportedApis'] = []
        if self.supported_apis is not None:
            for k1 in self.supported_apis:
                result['SupportedApis'].append(k1.to_map() if k1 else None)

        if self.vnode_id is not None:
            result['VNodeId'] = self.vnode_id

        if self.vpcid is not None:
            result['VPCId'] = self.vpcid

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.child_volumes = []
        if m.get('ChildVolumes') is not None:
            for k1 in m.get('ChildVolumes'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyDBNodesChildVolumes()
                self.child_volumes.append(temp_model.from_map(k1))

        if m.get('Command') is not None:
            self.command = m.get('Command')

        if m.get('ContainerEnv') is not None:
            self.container_env = m.get('ContainerEnv')

        if m.get('CpuCores') is not None:
            self.cpu_cores = m.get('CpuCores')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('CurrentCapacity') is not None:
            self.current_capacity = m.get('CurrentCapacity')

        if m.get('CustomModelName') is not None:
            self.custom_model_name = m.get('CustomModelName')

        if m.get('DBInstanceClass') is not None:
            self.dbinstance_class = m.get('DBInstanceClass')

        if m.get('DBInstanceStatus') is not None:
            self.dbinstance_status = m.get('DBInstanceStatus')

        if m.get('DBInstanceStatusDesc') is not None:
            self.dbinstance_status_desc = m.get('DBInstanceStatusDesc')

        if m.get('DBNodeClass') is not None:
            self.dbnode_class = m.get('DBNodeClass')

        if m.get('DBNodeDescription') is not None:
            self.dbnode_description = m.get('DBNodeDescription')

        if m.get('DBNodeId') is not None:
            self.dbnode_id = m.get('DBNodeId')

        if m.get('DBNodeStatus') is not None:
            self.dbnode_status = m.get('DBNodeStatus')

        if m.get('DedicatedHostModel') is not None:
            self.dedicated_host_model = m.get('DedicatedHostModel')

        if m.get('DeployForm') is not None:
            self.deploy_form = m.get('DeployForm')

        if m.get('DirectCommand') is not None:
            self.direct_command = m.get('DirectCommand')

        if m.get('DisplayModelName') is not None:
            self.display_model_name = m.get('DisplayModelName')

        if m.get('GPU') is not None:
            self.gpu = m.get('GPU')

        if m.get('ImageName') is not None:
            self.image_name = m.get('ImageName')

        if m.get('LinkIP') is not None:
            self.link_ip = m.get('LinkIP')

        if m.get('LogIndex') is not None:
            self.log_index = m.get('LogIndex')

        if m.get('MemorySize') is not None:
            self.memory_size = m.get('MemorySize')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModelParams') is not None:
            self.model_params = m.get('ModelParams')

        if m.get('ModelSpaceName') is not None:
            self.model_space_name = m.get('ModelSpaceName')

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('PublicIp') is not None:
            self.public_ip = m.get('PublicIp')

        self.supported_apis = []
        if m.get('SupportedApis') is not None:
            for k1 in m.get('SupportedApis'):
                temp_model = main_models.DescribeAIDBClusterAttributeResponseBodyDBNodesSupportedApis()
                self.supported_apis.append(temp_model.from_map(k1))

        if m.get('VNodeId') is not None:
            self.vnode_id = m.get('VNodeId')

        if m.get('VPCId') is not None:
            self.vpcid = m.get('VPCId')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class DescribeAIDBClusterAttributeResponseBodyDBNodesSupportedApis(DaraModel):
    def __init__(
        self,
        api_name: str = None,
        generation_mode: str = None,
        path: str = None,
        protocol: str = None,
    ):
        # The name of the API supported by the database node.
        self.api_name = api_name
        # The generation mode of the API.
        self.generation_mode = generation_mode
        # The path of the supported API.
        self.path = path
        # The protocol type of the supported API.
        self.protocol = protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.api_name is not None:
            result['ApiName'] = self.api_name

        if self.generation_mode is not None:
            result['GenerationMode'] = self.generation_mode

        if self.path is not None:
            result['Path'] = self.path

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApiName') is not None:
            self.api_name = m.get('ApiName')

        if m.get('GenerationMode') is not None:
            self.generation_mode = m.get('GenerationMode')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        return self

class DescribeAIDBClusterAttributeResponseBodyDBNodesChildVolumes(DaraModel):
    def __init__(
        self,
        mount_path: str = None,
        name: str = None,
        size_gb: str = None,
        storage_category: str = None,
        storage_type: str = None,
    ):
        # The actual mount path.
        self.mount_path = mount_path
        # The name of the cloud disk.
        self.name = name
        # The size of the cloud disk.
        self.size_gb = size_gb
        # The storage type.
        self.storage_category = storage_category
        # The storage class.
        self.storage_type = storage_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mount_path is not None:
            result['MountPath'] = self.mount_path

        if self.name is not None:
            result['Name'] = self.name

        if self.size_gb is not None:
            result['SizeGB'] = self.size_gb

        if self.storage_category is not None:
            result['StorageCategory'] = self.storage_category

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MountPath') is not None:
            self.mount_path = m.get('MountPath')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SizeGB') is not None:
            self.size_gb = m.get('SizeGB')

        if m.get('StorageCategory') is not None:
            self.storage_category = m.get('StorageCategory')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        return self

