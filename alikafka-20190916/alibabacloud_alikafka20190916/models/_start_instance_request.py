# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class StartInstanceRequest(DaraModel):
    def __init__(
        self,
        config: str = None,
        cross_zone: bool = None,
        deploy_module: str = None,
        instance_id: str = None,
        is_eip_inner: bool = None,
        is_force_selected_zones: bool = None,
        is_set_user_and_password: bool = None,
        kmskey_id: str = None,
        name: str = None,
        notifier: str = None,
        password: str = None,
        region_id: str = None,
        security_group: str = None,
        selected_zones: str = None,
        service_version: str = None,
        user_phone_num: str = None,
        username: str = None,
        v_switch_id: str = None,
        v_switch_ids: List[str] = None,
        vpc_id: str = None,
        zone_id: str = None,
    ):
        # The initial configuration of the ApsaraMQ for Kafka MSMQ instance for the deployment. The configuration information must be a valid JSON character string. If you do not specify this parameter, it is left empty by default.
        # > 
        # >- Confluent instances do not support specifying the Config parameter during deployment.
        # > - The enable.acl configuration is not supported for instance versions earlier than 2.2.0. Only Professional Edition and Serverless instances support enabling access control lists (ACLs).
        # 
        # The **Config** parameter currently supports the following parameter settings for reserved instances:
        # - **enable.vpc_sasl_ssl**
        # - **enable.acl**
        # - **kafka.log.retention.hours**
        # - **kafka.message.max.bytes**
        # - **kafka.offsets.retention.minutes**
        # 
        # The **Config** parameter currently supports the following parameter settings for serverless instances:
        # - **enable.vpc_sasl_ssl**
        # - **enable.acl**
        # - **log.retention.hours**
        # - **offsets.retention.minutes**
        # - **message.max.bytes**
        # - **auto.create.topics.enable**
        # - **num.partitions**
        # 
        # <props="china">[For the metric description, see](https://www.alibabacloud.com/help/en/apsaramq-for-kafka/cloud-message-queue-for-kafka/developer-reference/api-alikafka-2019-09-16-updateinstanceconfig)
        # 
        # 
        # 
        # 
        # <props="intl">[For the metric description, see](https://www.alibabacloud.com/help/zh/apsaramq-for-kafka/cloud-message-queue-for-kafka/developer-reference/api-alikafka-2019-09-16-updateinstanceconfig?spm=a2c63.p38356.0.i1)
        self.config = config
        # Specifies whether to deploy the instance across active zones. Valid values:
        # 
        # - **true**: Deployment across active zones is required.
        # 
        # - **false**: Deployment across active zones is not required.
        # 
        # Default value: true.
        self.cross_zone = cross_zone
        # The deployment mode. This parameter is required for reserved instances and optional for serverless instances and Confluent instances. Valid values:
        # 
        # - **vpc**: VPC-connected instance
        # 
        # - **eip**: Internet- and VPC-connected instance
        # 
        # The deployment mode of the instance must match its type. For a VPC-connected instance, set this parameter to **vpc**. For an Internet- and VPC-connected instance, set this parameter to **eip**.
        self.deploy_module = deploy_module
        # The ID of the instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # Specifies whether the instance supports elastic IP addresses (EIPs). Valid values:
        # 
        # - **true**: The instance is an Internet- and VPC-connected instance.
        # 
        # - **false**: The instance is a VPC-connected instance.
        # 
        # The value of this parameter must match the instance type. For example, if the instance is a VPC-connected instance, you must set this parameter to **false**.
        self.is_eip_inner = is_eip_inner
        # Specifies whether to forcibly deploy the instance in the selected zones.
        self.is_force_selected_zones = is_force_selected_zones
        # Specifies whether to set a new username and password. Valid values:
        # 
        # - **true**: Sets a new username and password.
        # 
        # - **false**: Does not set a new username and password.
        # 
        # This parameter is supported only for Internet- and VPC-connected instances.
        self.is_set_user_and_password = is_set_user_and_password
        # The ID of the key used for cloud disk encryption in the same region. You can view the key ID in the [Key Management Service (KMS) console](https://kms.console.aliyun.com/?spm=a2c4g.11186623.2.5.336745b8hfiU21) or create a new key. For more information, see [Manage keys](https://help.aliyun.com/document_detail/181610.html).
        # 
        # Specifying this parameter enables instance encryption, which cannot be shutdown after it is enabled. When you invoke this operation, the system checks whether the service-linked associate role AliyunServiceRoleForAlikafkaInstanceEncryption is created. If not, the system performs automatic creation of the service-linked associate role. For more information, see [Service-linked roles](https://help.aliyun.com/document_detail/190460.html).
        # 
        # > 
        # >- Serverless instances do not support specifying the KMSKeyId parameter during deployment.
        self.kmskey_id = kmskey_id
        # The name of the instance.
        # 
        # This parameter is not supported for serverless instances and Confluent instances.
        # 
        # > If you specify this parameter, make sure that the name is unique within the region.
        self.name = name
        # The alert contact.
        self.notifier = notifier
        # The password.
        # 
        # - For reserved instances and serverless instances, this parameter is supported only for Internet- and VPC-connected instances.
        # 
        # - For Confluent instances, this parameter is required. The password must be 8 to 32 characters in length and contain at least three of the following character types: uppercase letters, lowercase letters, digits, and special characters. The supported special characters are !@#$%^&*()_+-=.
        self.password = password
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The security group of the instance.
        # 
        # If you do not specify this parameter, the ApsaraMQ for Kafka message queue (MSMQ) automatically configures a security group for your instance. If you want to specify this parameter, you must first create a security group for the instance. For more information, see [Create a security group](https://help.aliyun.com/document_detail/25468.html).
        self.security_group = security_group
        # The two-dimensional array of candidate primary zones and secondary zones for deployment. Custom codes (`zone{zone}`) and standard codes (`cn-RegionID-{zone}`) are supported.
        # 
        # - If you want cross-zone deployment (isCrossZone=true) and the candidate primary zones are active zone H or active zone F, and the candidate secondary zone is active zone K, you can pass `[[\"zoneh\",\"zonef\"],[\"zonek\"]]` as the parameter by using custom codes in the Settings.
        #   > If you specify multiple active zones for the primary or secondary zone, the system randomly selects one zone from the specified zones without priority. For example, if you pass `[[\"zoneh\",\"zonef\"],[\"zonek\"]]`, the final primary zone is active zone H or active zone F, and the secondary zone is active zone K.
        # 
        # - If you do not want cross-zone deployment (isCrossZone=false) and want to deploy the instance in active zone K, you can pass `[[\"zonek\"],[]]` as the parameter by using custom codes. Note that you must still pass two arrays, and the second array for the candidate secondary zones is left empty as `[]`.
        # 
        # 
        # > Relationship between the SelectedZones and VSwitchIds parameters for reserved instances
        # >- If you only configure Settings for VSwitchIds and do not specify SelectedZones, the system preferentially selects the zones corresponding to the vSwitches specified by VSwitchIds.
        self.selected_zones = selected_zones
        # The version of the ApsaraMQ for Kafka MSMQ message service to be deployed.
        # 
        # - For reserved instances, valid values are 2.2.0 and 2.6.2.
        # 
        # - For serverless instances, the valid value is 3.3.1.
        # 
        # - For Confluent instances, the valid value is 7.4.0.
        # 
        # Default value:
        # 
        # - Reserved instance edition: 2.2.0
        # 
        # - Serverless instance edition: 3.3.1
        # 
        # - Confluent instance edition: 7.4.0
        self.service_version = service_version
        # The mobile phone number of the alert contact.
        self.user_phone_num = user_phone_num
        # The username.
        # 
        # - For reserved instances and serverless instances, this parameter is supported only for Internet- and VPC-connected instances.
        # 
        # - For Confluent instances, you can only specify root or leave this parameter empty.
        # 
        # Default value: username for reserved instances and serverless instances, and root for Confluent instances.
        self.username = username
        # The ID of the vSwitch in which the instance is deployed.
        # 
        # This parameter is required.
        self.v_switch_id = v_switch_id
        # The list of vSwitch IDs for the instance deployment. This parameter is required for reserved instances and serverless instances. Confluent instances support this parameter. You must specify at least one of VSwitchIds and VSwitchId. If both are specified, VSwitchIds takes precedence.
        self.v_switch_ids = v_switch_ids
        # The ID of the VPC in which the instance is deployed.
        # 
        # This parameter is required.
        self.vpc_id = vpc_id
        # The ID of the zone in which the instance is deployed.
        # 
        # - The value must be the zone ID of the vSwitch.
        # 
        # - The format can be zoneX or RegionId-X. For example, you can set this parameter to zonea or cn-hangzhou-k.
        # 
        # > If the specified zone does not have sufficient resources, the instance may be deployed in another zone.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['Config'] = self.config

        if self.cross_zone is not None:
            result['CrossZone'] = self.cross_zone

        if self.deploy_module is not None:
            result['DeployModule'] = self.deploy_module

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.is_eip_inner is not None:
            result['IsEipInner'] = self.is_eip_inner

        if self.is_force_selected_zones is not None:
            result['IsForceSelectedZones'] = self.is_force_selected_zones

        if self.is_set_user_and_password is not None:
            result['IsSetUserAndPassword'] = self.is_set_user_and_password

        if self.kmskey_id is not None:
            result['KMSKeyId'] = self.kmskey_id

        if self.name is not None:
            result['Name'] = self.name

        if self.notifier is not None:
            result['Notifier'] = self.notifier

        if self.password is not None:
            result['Password'] = self.password

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.security_group is not None:
            result['SecurityGroup'] = self.security_group

        if self.selected_zones is not None:
            result['SelectedZones'] = self.selected_zones

        if self.service_version is not None:
            result['ServiceVersion'] = self.service_version

        if self.user_phone_num is not None:
            result['UserPhoneNum'] = self.user_phone_num

        if self.username is not None:
            result['Username'] = self.username

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('CrossZone') is not None:
            self.cross_zone = m.get('CrossZone')

        if m.get('DeployModule') is not None:
            self.deploy_module = m.get('DeployModule')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('IsEipInner') is not None:
            self.is_eip_inner = m.get('IsEipInner')

        if m.get('IsForceSelectedZones') is not None:
            self.is_force_selected_zones = m.get('IsForceSelectedZones')

        if m.get('IsSetUserAndPassword') is not None:
            self.is_set_user_and_password = m.get('IsSetUserAndPassword')

        if m.get('KMSKeyId') is not None:
            self.kmskey_id = m.get('KMSKeyId')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Notifier') is not None:
            self.notifier = m.get('Notifier')

        if m.get('Password') is not None:
            self.password = m.get('Password')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SecurityGroup') is not None:
            self.security_group = m.get('SecurityGroup')

        if m.get('SelectedZones') is not None:
            self.selected_zones = m.get('SelectedZones')

        if m.get('ServiceVersion') is not None:
            self.service_version = m.get('ServiceVersion')

        if m.get('UserPhoneNum') is not None:
            self.user_phone_num = m.get('UserPhoneNum')

        if m.get('Username') is not None:
            self.username = m.get('Username')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

