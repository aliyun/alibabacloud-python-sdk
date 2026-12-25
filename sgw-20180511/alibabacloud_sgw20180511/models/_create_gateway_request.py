# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateGatewayRequest(DaraModel):
    def __init__(
        self,
        category: str = None,
        description: str = None,
        gateway_class: str = None,
        location: str = None,
        name: str = None,
        post_paid: bool = None,
        public_network_bandwidth: int = None,
        release_after_expiration: bool = None,
        resource_region_id: str = None,
        secondary_vswitch_id: str = None,
        security_token: str = None,
        storage_bundle_id: str = None,
        type: str = None,
        untrusted_env_id: str = None,
        untrusted_env_instance_type: str = None,
        v_switch_id: str = None,
    ):
        # The category of the gateway. Default value: `Aliyun`.
        self.category = category
        # The description of the gateway. The description must be 0 to 255 characters in length.
        self.description = description
        # <props="china">The specifications of the gateway. **This parameter affects billing**. **For more information**, see [Billable items and billing methods](https://help.aliyun.com/document_detail/126872.html?spm=a2c4g.11186623.2.18.2d7376e8ZmSIJp#concept-126872-zh).
        # <props="intl">The specifications of the gateway. **This parameter affects billing**. **For more information**, see [Billable items and billing methods](https://www.alibabacloud.com/help/zh/csg/billable-items-and-billing-methods).
        # 
        # 
        # If your gateway is deployed in an on-premises data center, you can ignore this parameter.
        # 
        # If your gateway is deployed on Alibaba Cloud, valid values are:
        # 
        # - Basic: Basic
        # 
        # - Standard: Standard
        # 
        # - Enhanced: Enhanced
        # 
        # - Advanced: Advanced
        self.gateway_class = gateway_class
        # The location of the gateway. Valid values:
        # 
        # - Cloud: cloud gateway.
        # 
        # - On_Premise: on-premises gateway.
        # 
        # This parameter is required.
        self.location = location
        # The name of the gateway. The name must be 1 to 60 characters in length, start with a letter or a Chinese character, and can contain letters, Chinese characters, digits, underscores (_), hyphens (-), and periods (.).
        # 
        # This parameter is required.
        self.name = name
        # <props="china">The billing method of the gateway. **This parameter affects billing**. **For more information**, see [Billable items and billing methods](https://help.aliyun.com/document_detail/126872.html?spm=a2c4g.11186623.2.18.2d7376e8ZmSIJp#concept-126872-zh).
        # <props="intl">The billing method of the gateway. **This parameter affects billing**. **For more information**, see [Billable items and billing methods](https://www.alibabacloud.com/help/zh/csg/billable-items-and-billing-methods).
        # Valid values:
        # 
        # - true: pay-as-you-go.
        # 
        # - false: subscription.
        # 
        # Default value: false (subscription).
        self.post_paid = post_paid
        # <props="china">The Internet bandwidth for data transmission. Unit: Mbit/s. Valid values: 5 to 200. **This parameter affects billing**. **For more information**, see [Billable items and billing methods](https://help.aliyun.com/document_detail/126872.html?spm=a2c4g.11186623.2.18.2d7376e8ZmSIJp#concept-126872-zh).
        # <props="intl">The Internet bandwidth for data transmission. Unit: Mbit/s. Valid values: 5 to 200. **This parameter affects billing**. **For more information**, see [Billable items and billing methods](https://www.alibabacloud.com/help/zh/csg/billable-items-and-billing-methods).
        # > - This parameter is supported only by cloud gateways. Ignore this parameter for on-premises gateways.
        # > - Configure this parameter only when you need to mount OSS buckets across regions.
        # > - If you set this parameter to 0 or leave it empty, the default value 5 is used.
        self.public_network_bandwidth = public_network_bandwidth
        # Specifies whether to release the gateway upon expiration when the billing method is upfront. Valid values:
        # 
        # - true: The gateway undergoes automatic release and is directly accepted back upon expiration.
        # 
        # - false: The billing method of the gateway is automatically changed to the pay-as-you-go pattern after the upfront billing expires.
        self.release_after_expiration = release_after_expiration
        # The ID of the resource region.
        self.resource_region_id = resource_region_id
        # The ID of the vSwitch for the secondary node of the high-availability gateway.
        self.secondary_vswitch_id = secondary_vswitch_id
        self.security_token = security_token
        # The ID of the gateway cluster. This parameter is required if you do not specify the ResourceRegionId parameter.
        self.storage_bundle_id = storage_bundle_id
        # The type of the gateway. Valid values:
        # 
        # - File: file gateway.
        # 
        # - Iscsi: block gateway.
        # 
        # This parameter is required.
        self.type = type
        # <props="china">Instance ID of the untrusted ([CloudBox](https://www.alibabacloud.com/help/en/csg/user-guide/whatis-csg-on-cloud-box)) instance.
        # 
        # <props="intl">Instance ID of the untrusted ([CloudBox](https://www.alibabacloud.com/help/zh/csg/product-overview/whatis-csg-on-cloud-box)) instance.
        self.untrusted_env_id = untrusted_env_id
        # <props="china">The actual specifications of the gateway in an untrusted ([CloudBox](https://www.alibabacloud.com/help/en/csg/user-guide/whatis-csg-on-cloud-box)) scenario.
        # 
        # <props="intl">The actual specifications of the gateway in an untrusted ([CloudBox](https://www.alibabacloud.com/help/zh/csg/product-overview/whatis-csg-on-cloud-box)) scenario.
        self.untrusted_env_instance_type = untrusted_env_instance_type
        # The ID of the vSwitch. If your gateway is deployed in an on-premises data center, you can ignore this parameter.
        # 
        # - The vSwitch must be in the same VPC as the Elastic Computing Service server that you want to mount.
        # 
        # - If no gateway resources can be allocated in the active zone where the current vSwitch is deployed, create a vSwitch in another zone.
        self.v_switch_id = v_switch_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.description is not None:
            result['Description'] = self.description

        if self.gateway_class is not None:
            result['GatewayClass'] = self.gateway_class

        if self.location is not None:
            result['Location'] = self.location

        if self.name is not None:
            result['Name'] = self.name

        if self.post_paid is not None:
            result['PostPaid'] = self.post_paid

        if self.public_network_bandwidth is not None:
            result['PublicNetworkBandwidth'] = self.public_network_bandwidth

        if self.release_after_expiration is not None:
            result['ReleaseAfterExpiration'] = self.release_after_expiration

        if self.resource_region_id is not None:
            result['ResourceRegionId'] = self.resource_region_id

        if self.secondary_vswitch_id is not None:
            result['SecondaryVSwitchId'] = self.secondary_vswitch_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.storage_bundle_id is not None:
            result['StorageBundleId'] = self.storage_bundle_id

        if self.type is not None:
            result['Type'] = self.type

        if self.untrusted_env_id is not None:
            result['UntrustedEnvId'] = self.untrusted_env_id

        if self.untrusted_env_instance_type is not None:
            result['UntrustedEnvInstanceType'] = self.untrusted_env_instance_type

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('GatewayClass') is not None:
            self.gateway_class = m.get('GatewayClass')

        if m.get('Location') is not None:
            self.location = m.get('Location')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PostPaid') is not None:
            self.post_paid = m.get('PostPaid')

        if m.get('PublicNetworkBandwidth') is not None:
            self.public_network_bandwidth = m.get('PublicNetworkBandwidth')

        if m.get('ReleaseAfterExpiration') is not None:
            self.release_after_expiration = m.get('ReleaseAfterExpiration')

        if m.get('ResourceRegionId') is not None:
            self.resource_region_id = m.get('ResourceRegionId')

        if m.get('SecondaryVSwitchId') is not None:
            self.secondary_vswitch_id = m.get('SecondaryVSwitchId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('StorageBundleId') is not None:
            self.storage_bundle_id = m.get('StorageBundleId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UntrustedEnvId') is not None:
            self.untrusted_env_id = m.get('UntrustedEnvId')

        if m.get('UntrustedEnvInstanceType') is not None:
            self.untrusted_env_instance_type = m.get('UntrustedEnvInstanceType')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        return self

