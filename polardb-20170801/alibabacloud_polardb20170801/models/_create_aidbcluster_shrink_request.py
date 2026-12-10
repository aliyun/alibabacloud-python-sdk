# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_polardb20170801 import models as main_models
from darabonba.model import DaraModel

class CreateAIDBClusterShrinkRequest(DaraModel):
    def __init__(
        self,
        ack_admin: str = None,
        auto_renew: str = None,
        auto_use_coupon: bool = None,
        capacity: int = None,
        client_token: str = None,
        container_env_shrink: str = None,
        create_public_endpoint: str = None,
        dbcluster_description: str = None,
        dbcluster_id: str = None,
        dbnode_class: str = None,
        deploy_form: str = None,
        direct_command: str = None,
        display_model_name: str = None,
        extension: str = None,
        inference_engine: str = None,
        kube_cluster_id: str = None,
        kube_config: str = None,
        kube_management: str = None,
        kube_type: str = None,
        kubernetes_config: str = None,
        management_mode: str = None,
        model_name: str = None,
        model_space: str = None,
        owner_account: str = None,
        owner_id: int = None,
        password: str = None,
        pay_type: str = None,
        period: str = None,
        promotion_code: str = None,
        region_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        security_group_id: str = None,
        storage_space: int = None,
        storage_type: str = None,
        time_slices: List[main_models.CreateAIDBClusterShrinkRequestTimeSlices] = None,
        used_time: str = None,
        vpcid: str = None,
        v_switch_id: str = None,
        zone_id: str = None,
    ):
        # Specifies whether the cluster is managed by an ACK cluster.
        self.ack_admin = ack_admin
        # Specifies whether to enable auto-renewal. Valid values:
        # 
        # - **true**: enables auto-renewal.
        # - **false**: disables auto-renewal.
        # 
        # Default value: **false**.
        # 
        # > This parameter takes effect only when the **PayType** parameter is set to **Prepaid**.
        self.auto_renew = auto_renew
        # Specifies whether to automatically use a coupon. Valid values:
        # * true (default): uses a coupon.
        # * false: does not use a coupon.
        self.auto_use_coupon = auto_use_coupon
        # The initial model capacity of the instance. It must be a positive integer. A capacity unit of 1000 is equivalent to one L20N GPU.
        self.capacity = capacity
        # The client token that is used to ensure the idempotence of the request and prevent duplicate submissions. You can generate the token on the client side. Ensure that the token is unique across different requests. The token is case-sensitive and can be up to 64 ASCII characters in length.
        self.client_token = client_token
        # The container environment variables for the dedicated model, configured based on the desired state.
        self.container_env_shrink = container_env_shrink
        # Specifies whether to create a public endpoint.
        self.create_public_endpoint = create_public_endpoint
        # The description of the cluster. Fuzzy match is supported.
        self.dbcluster_description = dbcluster_description
        # The PolarDB instance ID on which the application depends.
        self.dbcluster_id = dbcluster_id
        # The node specifications. It must be active and available for sale in the target region, and compatible with the selected model (ModelName) and GPU type. Example: polar.pg.g8.8xlarge.gu30 (the actual specification used by AI clusters of the same product, and you must still confirm its availability in the target region and compatibility with the ModelName and GPU type before invoking the API). If the specification is not active, the P_ILLEGAL_CUSTOM_SPEC error is returned. For custom models, you can invoke DescribeAvailableModels to query the model list. The DBInstanceClass field in Items indicates the deployment specification registered for the custom model. For built-in models, this field may currently return a null value and cannot be used as the sole basis for specification discovery.
        self.dbnode_class = dbnode_class
        # The deployment mode. Valid values: shared and dedicated. If this parameter is not specified, the existing configuration is used.
        self.deploy_form = deploy_form
        # The complete startup command for the dedicated model.
        self.direct_command = direct_command
        # The model invocation name for clients.
        self.display_model_name = display_model_name
        # The extension.
        self.extension = extension
        # The inference engine.
        self.inference_engine = inference_engine
        # The ACK cluster ID.
        self.kube_cluster_id = kube_cluster_id
        # The Kubernetes configuration.
        self.kube_config = kube_config
        # The Kubernetes cluster management mode.
        self.kube_management = kube_management
        # The deployment type.
        self.kube_type = kube_type
        # The Kubernetes configuration.
        self.kubernetes_config = kubernetes_config
        # The management mode.
        self.management_mode = management_mode
        # The model name.
        self.model_name = model_name
        # The model operator space.
        self.model_space = model_space
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The password.
        self.password = password
        # The billing method. Valid values: 
        # 
        # - **Postpaid**: pay-as-you-go.
        # - **Prepaid**: subscription.
        # 
        # This parameter is required.
        self.pay_type = pay_type
        # The subscription period. This parameter is required when the billing method is **Prepaid**. Specifies whether the subscription cluster is billed on a yearly or monthly basis. 
        # 
        # - **Year**: yearly.
        # - **Month**: monthly.
        self.period = period
        # The coupon code. If this parameter is not specified, the default coupon is used.
        self.promotion_code = promotion_code
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The security group ID. This parameter is actually required. If it is not provided, the server may return errors such as InternalError (500). Make sure to specify this parameter. You can call the ECS DescribeSecurityGroups operation to obtain the security group ID.
        self.security_group_id = security_group_id
        # The storage space.
        self.storage_space = storage_space
        # The storage type.
        self.storage_type = storage_type
        # The pay-as-you-go time ranges.
        self.time_slices = time_slices
        # The subscription duration. This parameter is required when the billing method is **Prepaid**.
        # - When **Period** is set to **Month**, **UsedTime** must be an integer in the range of `[1-9]`.
        # - When **Period** is set to **Year**, **UsedTime** must be an integer in the range of `[1-3]`.
        self.used_time = used_time
        # The VPC ID.
        # 
        # This parameter is required.
        self.vpcid = vpcid
        # The vSwitch ID.
        # 
        # This parameter is required.
        self.v_switch_id = v_switch_id
        # The zone ID.
        self.zone_id = zone_id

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
        if self.ack_admin is not None:
            result['AckAdmin'] = self.ack_admin

        if self.auto_renew is not None:
            result['AutoRenew'] = self.auto_renew

        if self.auto_use_coupon is not None:
            result['AutoUseCoupon'] = self.auto_use_coupon

        if self.capacity is not None:
            result['Capacity'] = self.capacity

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.container_env_shrink is not None:
            result['ContainerEnv'] = self.container_env_shrink

        if self.create_public_endpoint is not None:
            result['CreatePublicEndpoint'] = self.create_public_endpoint

        if self.dbcluster_description is not None:
            result['DBClusterDescription'] = self.dbcluster_description

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.dbnode_class is not None:
            result['DBNodeClass'] = self.dbnode_class

        if self.deploy_form is not None:
            result['DeployForm'] = self.deploy_form

        if self.direct_command is not None:
            result['DirectCommand'] = self.direct_command

        if self.display_model_name is not None:
            result['DisplayModelName'] = self.display_model_name

        if self.extension is not None:
            result['Extension'] = self.extension

        if self.inference_engine is not None:
            result['InferenceEngine'] = self.inference_engine

        if self.kube_cluster_id is not None:
            result['KubeClusterId'] = self.kube_cluster_id

        if self.kube_config is not None:
            result['KubeConfig'] = self.kube_config

        if self.kube_management is not None:
            result['KubeManagement'] = self.kube_management

        if self.kube_type is not None:
            result['KubeType'] = self.kube_type

        if self.kubernetes_config is not None:
            result['KubernetesConfig'] = self.kubernetes_config

        if self.management_mode is not None:
            result['ManagementMode'] = self.management_mode

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.model_space is not None:
            result['ModelSpace'] = self.model_space

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.password is not None:
            result['Password'] = self.password

        if self.pay_type is not None:
            result['PayType'] = self.pay_type

        if self.period is not None:
            result['Period'] = self.period

        if self.promotion_code is not None:
            result['PromotionCode'] = self.promotion_code

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.security_group_id is not None:
            result['SecurityGroupId'] = self.security_group_id

        if self.storage_space is not None:
            result['StorageSpace'] = self.storage_space

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        result['TimeSlices'] = []
        if self.time_slices is not None:
            for k1 in self.time_slices:
                result['TimeSlices'].append(k1.to_map() if k1 else None)

        if self.used_time is not None:
            result['UsedTime'] = self.used_time

        if self.vpcid is not None:
            result['VPCId'] = self.vpcid

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AckAdmin') is not None:
            self.ack_admin = m.get('AckAdmin')

        if m.get('AutoRenew') is not None:
            self.auto_renew = m.get('AutoRenew')

        if m.get('AutoUseCoupon') is not None:
            self.auto_use_coupon = m.get('AutoUseCoupon')

        if m.get('Capacity') is not None:
            self.capacity = m.get('Capacity')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ContainerEnv') is not None:
            self.container_env_shrink = m.get('ContainerEnv')

        if m.get('CreatePublicEndpoint') is not None:
            self.create_public_endpoint = m.get('CreatePublicEndpoint')

        if m.get('DBClusterDescription') is not None:
            self.dbcluster_description = m.get('DBClusterDescription')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DBNodeClass') is not None:
            self.dbnode_class = m.get('DBNodeClass')

        if m.get('DeployForm') is not None:
            self.deploy_form = m.get('DeployForm')

        if m.get('DirectCommand') is not None:
            self.direct_command = m.get('DirectCommand')

        if m.get('DisplayModelName') is not None:
            self.display_model_name = m.get('DisplayModelName')

        if m.get('Extension') is not None:
            self.extension = m.get('Extension')

        if m.get('InferenceEngine') is not None:
            self.inference_engine = m.get('InferenceEngine')

        if m.get('KubeClusterId') is not None:
            self.kube_cluster_id = m.get('KubeClusterId')

        if m.get('KubeConfig') is not None:
            self.kube_config = m.get('KubeConfig')

        if m.get('KubeManagement') is not None:
            self.kube_management = m.get('KubeManagement')

        if m.get('KubeType') is not None:
            self.kube_type = m.get('KubeType')

        if m.get('KubernetesConfig') is not None:
            self.kubernetes_config = m.get('KubernetesConfig')

        if m.get('ManagementMode') is not None:
            self.management_mode = m.get('ManagementMode')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModelSpace') is not None:
            self.model_space = m.get('ModelSpace')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('Password') is not None:
            self.password = m.get('Password')

        if m.get('PayType') is not None:
            self.pay_type = m.get('PayType')

        if m.get('Period') is not None:
            self.period = m.get('Period')

        if m.get('PromotionCode') is not None:
            self.promotion_code = m.get('PromotionCode')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SecurityGroupId') is not None:
            self.security_group_id = m.get('SecurityGroupId')

        if m.get('StorageSpace') is not None:
            self.storage_space = m.get('StorageSpace')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        self.time_slices = []
        if m.get('TimeSlices') is not None:
            for k1 in m.get('TimeSlices'):
                temp_model = main_models.CreateAIDBClusterShrinkRequestTimeSlices()
                self.time_slices.append(temp_model.from_map(k1))

        if m.get('UsedTime') is not None:
            self.used_time = m.get('UsedTime')

        if m.get('VPCId') is not None:
            self.vpcid = m.get('VPCId')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class CreateAIDBClusterShrinkRequestTimeSlices(DaraModel):
    def __init__(
        self,
        begin_time: int = None,
        end_time: int = None,
    ):
        # The start time of the task. Specify the time in the `YYYY-MM-DDThh:mm:ssZ` format. The time must be in UTC.
        self.begin_time = begin_time
        # The end time of the query. The end time must be later than the start time. Specify the time in the `YYYY-MM-DDThh:mmZ` format. The time must be in UTC.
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

