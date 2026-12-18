# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ConfigureSubscriptionRequest(DaraModel):
    def __init__(
        self,
        checkpoint: str = None,
        db_list: str = None,
        dedicated_cluster_id: str = None,
        delay_notice: bool = None,
        delay_phone: str = None,
        delay_rule_time: int = None,
        dts_bis_label: str = None,
        dts_instance_id: str = None,
        dts_job_id: str = None,
        dts_job_name: str = None,
        error_notice: bool = None,
        error_phone: str = None,
        max_du: float = None,
        min_du: float = None,
        region_id: str = None,
        reserve: str = None,
        resource_group_id: str = None,
        source_endpoint_database_name: str = None,
        source_endpoint_engine_name: str = None,
        source_endpoint_ip: str = None,
        source_endpoint_instance_id: str = None,
        source_endpoint_instance_type: str = None,
        source_endpoint_oracle_sid: str = None,
        source_endpoint_owner_id: str = None,
        source_endpoint_password: str = None,
        source_endpoint_port: str = None,
        source_endpoint_region: str = None,
        source_endpoint_role: str = None,
        source_endpoint_user_name: str = None,
        src_ca_certificate_oss_url: str = None,
        src_ca_certificate_password: str = None,
        src_client_cert_oss_url: str = None,
        src_client_key_oss_url: str = None,
        src_client_password: str = None,
        subscription_data_type_ddl: bool = None,
        subscription_data_type_dml: bool = None,
        subscription_instance_network_type: str = None,
        subscription_instance_vpcid: str = None,
        subscription_instance_vswitch_id: str = None,
    ):
        # The start time of the change tracking task. The value is a UNIX timestamp in seconds.
        # > You can use a search engine to obtain a UNIX timestamp converter.
        self.checkpoint = checkpoint
        # The objects to track, in JSON format. For more information, see [Objects for data migration, synchronization, and change tracking](https://help.aliyun.com/document_detail/209545.html).
        # 
        # This parameter is required.
        self.db_list = db_list
        # The ID of the DTS dedicated cluster. This parameter is used to schedule the change tracking task to a specified DTS dedicated cluster.
        self.dedicated_cluster_id = dedicated_cluster_id
        # Specifies whether to monitor the latency status. Valid values:
        # 
        # - **true**: Yes.
        # - **false**: No.
        self.delay_notice = delay_notice
        # The mobile phone numbers of the contacts to receive latency alerts. Separate multiple mobile phone numbers with commas (,).
        # > - This parameter is supported only on the Alibaba Cloud China site. Only mobile phone numbers in the Chinese mainland are supported, and you can specify up to 10 mobile phone numbers.
        # - The Alibaba Cloud International site does not support SMS alerts. You can only [configure alert rules for DTS tasks by using CloudMonitor](https://help.aliyun.com/document_detail/175876.html).
        self.delay_phone = delay_phone
        # The threshold that triggers latency alerts. The value must be an integer in seconds. Set the threshold based on your business requirements. Set the threshold to 10 seconds or more to prevent false alerts caused by latency fluctuations due to network or database loads.
        # > This parameter is required if the **DelayNotice** parameter is set to **true**.
        self.delay_rule_time = delay_rule_time
        # The environment tag of the DTS instance. Valid values:
        # 
        # - **normal**: Normal
        # - **online**: Online
        self.dts_bis_label = dts_bis_label
        # The ID of the change tracking instance. You can call the [DescribeDtsJobs](https://help.aliyun.com/document_detail/209702.html) operation to query the instance ID.
        self.dts_instance_id = dts_instance_id
        # The ID of the change tracking task. You can call the [DescribeDtsJobs](https://help.aliyun.com/document_detail/209702.html) operation to query the task ID.
        self.dts_job_id = dts_job_id
        # The name of the change tracking task.
        # > Specify a descriptive name that reflects the business purpose for easier identification. The name does not need to be unique.
        # 
        # This parameter is required.
        self.dts_job_name = dts_job_name
        # Specifies whether to monitor the exception status. Valid values:
        # 
        # - **true**: Yes.
        # - **false**: No.
        self.error_notice = error_notice
        # The mobile phone numbers of the contacts to receive exception alerts. Separate multiple mobile phone numbers with commas (,).
        # > - This parameter is supported only on the Alibaba Cloud China site. Only mobile phone numbers in the Chinese mainland are supported, and you can specify up to 10 mobile phone numbers.
        # - The Alibaba Cloud International site does not support SMS alerts. You can only [configure alert rules for DTS tasks by using CloudMonitor](https://help.aliyun.com/document_detail/175876.html).
        self.error_phone = error_phone
        # The maximum number of DUs for the serverless instance. Valid values: 2, 4, 8, and 16.
        # <props="intl">
        # > This feature is not supported. Do not specify this parameter.
        self.max_du = max_du
        # The minimum number of DUs for the serverless instance. Valid values: 1, 2, 4, 8, and 16.
        # <props="intl">
        # > This feature is not supported. Do not specify this parameter.
        self.min_du = min_du
        # The region where the change tracking instance resides. For more information, see [Supported regions](https://help.aliyun.com/document_detail/141033.html).
        # 
        # This parameter is required.
        self.region_id = region_id
        # The reserved parameters of DTS, in JSON format. You can specify this parameter to supplement the information about the source and destination databases, such as the data storage format of the destination Kafka database and the CEN instance ID. For more information, see the [Reserve metric description](https://help.aliyun.com/document_detail/176470.html) metric description.
        self.reserve = reserve
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The name of the database to track.
        self.source_endpoint_database_name = source_endpoint_database_name
        # The engine type of the source database. Valid values: **MySQL**, **PostgreSQL**, and **Oracle**.
        # 
        # > This parameter is required if the source database is a self-managed database.
        self.source_endpoint_engine_name = source_endpoint_engine_name
        # The endpoint of the source database.
        # > This parameter is available and required only if the source database is a self-managed database.
        self.source_endpoint_ip = source_endpoint_ip
        # The source instance ID.
        # > This parameter is active and required only if the instance type of the source database is ApsaraDB RDS for MySQL, PolarDB-X 1.0, or PolarDB for MySQL.
        self.source_endpoint_instance_id = source_endpoint_instance_id
        # The instance type of the source database. Valid values:
        # 
        # - **RDS**: ApsaraDB RDS.
        # - **PolarDB**: PolarDB for MySQL.
        # - **DRDS**: PolarDB-X 1.0.
        # - **LocalInstance**: A self-managed database with a public IP address.
        # - **ECS**: A self-managed database hosted on an ECS instance.
        # - **Express**: A self-managed database connected over an Express Connect circuit.
        # - **CEN**: A self-managed database connected over a Cloud Enterprise Network (CEN) instance.
        # - **dg**: A self-managed database connected over a database gateway.
        self.source_endpoint_instance_type = source_endpoint_instance_type
        # The system ID (SID) of the Oracle database.
        # > This parameter is available and required only if the source database is a self-managed Oracle database and the Oracle database is not a Real Application Cluster (RAC) instance.
        self.source_endpoint_oracle_sid = source_endpoint_oracle_sid
        # The Alibaba Cloud account ID to which the source instance belongs.
        # > This parameter is available and required only when you configure change tracking across Alibaba Cloud accounts.
        self.source_endpoint_owner_id = source_endpoint_owner_id
        # The password of the database account for the source instance.
        self.source_endpoint_password = source_endpoint_password
        # The service port number of the source database.
        # > This parameter is available and required only if the source database is a self-managed database.
        self.source_endpoint_port = source_endpoint_port
        # The region where the source instance resides. For more information, see [Supported regions](https://help.aliyun.com/document_detail/141033.html).
        # > If the source instance is a self-managed database with a public IP address, you can set this parameter to **cn-hangzhou** or the ID of the region that is closest to the self-managed database.
        self.source_endpoint_region = source_endpoint_region
        # The authorized RAM role of the source instance. If the source instance and the change tracking task belong to different Alibaba Cloud accounts, you must specify this parameter to authorize the Alibaba Cloud account that owns the change tracking task to access the source instance.
        # > For more information about the required permissions and authorization methods, see [Configure RAM authorization for cross-account data migration or synchronization](https://help.aliyun.com/document_detail/48468.html).
        self.source_endpoint_role = source_endpoint_role
        # The database account of the source instance.
        # > The required permissions vary based on the database to track. For more information, see the "Permissions" section in [Prepare the database accounts for change tracking](https://help.aliyun.com/document_detail/212653.html).
        self.source_endpoint_user_name = source_endpoint_user_name
        # The path of the CA certificate when the source database is connected over SSL.
        # 
        # > This feature is not supported. Do not specify this parameter.
        self.src_ca_certificate_oss_url = src_ca_certificate_oss_url
        # The password of the CA certificate when the source database is connected over SSL.
        # 
        # > This feature is not supported. Do not specify this parameter.
        self.src_ca_certificate_password = src_ca_certificate_password
        # The path of the client certificate when the source database is connected over SSL.
        # 
        # > This feature is not supported. Do not specify this parameter.
        self.src_client_cert_oss_url = src_client_cert_oss_url
        # The path of the private key of the client certificate when the source database is connected over SSL.
        # 
        # > This feature is not supported. Do not specify this parameter.
        self.src_client_key_oss_url = src_client_key_oss_url
        # The password of the private key of the client certificate when the source database is connected over SSL.
        # 
        # > This feature is not supported. Do not specify this parameter.
        self.src_client_password = src_client_password
        # Specifies whether to track data definition language (DDL) operations. Valid values:
        # 
        # - **true**: Yes. This is the default value.
        # - **false**: No.
        self.subscription_data_type_ddl = subscription_data_type_ddl
        # Specifies whether to track data manipulation language (DML) operations. Valid values:
        # - **true**: Yes. This is the default value.
        # - **false**: No.
        self.subscription_data_type_dml = subscription_data_type_dml
        # The network type of the change tracking task. Set the value to **vpc**, which specifies a virtual private cloud (VPC).
        # 
        # > - If you specify this parameter, the change tracking task is defined as a new-version task. You must also correctly set the **SubscriptionInstanceVPCId** and **SubscriptionInstanceVSwitchID** parameters. If you do not specify this parameter, the change tracking task is defined as a legacy task.
        # - Legacy change tracking tasks support tracking data from self-managed MySQL databases, ApsaraDB RDS for MySQL instances, and PolarDB-X 1.0 instances. New-version change tracking tasks support tracking data from self-managed MySQL databases, ApsaraDB RDS for MySQL instances, PolarDB for MySQL clusters, and Oracle databases.
        # 
        # This parameter is required.
        self.subscription_instance_network_type = subscription_instance_network_type
        # The ID of the VPC where the change tracking instance resides.
        # > This parameter is available and required only if the **SubscriptionInstanceNetworkType** parameter is set to **vpc**.
        self.subscription_instance_vpcid = subscription_instance_vpcid
        # The ID of the vSwitch where the change tracking instance resides.
        # > This parameter is available and required only if the **SubscriptionInstanceNetworkType** parameter is set to **vpc**.
        self.subscription_instance_vswitch_id = subscription_instance_vswitch_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.checkpoint is not None:
            result['Checkpoint'] = self.checkpoint

        if self.db_list is not None:
            result['DbList'] = self.db_list

        if self.dedicated_cluster_id is not None:
            result['DedicatedClusterId'] = self.dedicated_cluster_id

        if self.delay_notice is not None:
            result['DelayNotice'] = self.delay_notice

        if self.delay_phone is not None:
            result['DelayPhone'] = self.delay_phone

        if self.delay_rule_time is not None:
            result['DelayRuleTime'] = self.delay_rule_time

        if self.dts_bis_label is not None:
            result['DtsBisLabel'] = self.dts_bis_label

        if self.dts_instance_id is not None:
            result['DtsInstanceId'] = self.dts_instance_id

        if self.dts_job_id is not None:
            result['DtsJobId'] = self.dts_job_id

        if self.dts_job_name is not None:
            result['DtsJobName'] = self.dts_job_name

        if self.error_notice is not None:
            result['ErrorNotice'] = self.error_notice

        if self.error_phone is not None:
            result['ErrorPhone'] = self.error_phone

        if self.max_du is not None:
            result['MaxDu'] = self.max_du

        if self.min_du is not None:
            result['MinDu'] = self.min_du

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.reserve is not None:
            result['Reserve'] = self.reserve

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.source_endpoint_database_name is not None:
            result['SourceEndpointDatabaseName'] = self.source_endpoint_database_name

        if self.source_endpoint_engine_name is not None:
            result['SourceEndpointEngineName'] = self.source_endpoint_engine_name

        if self.source_endpoint_ip is not None:
            result['SourceEndpointIP'] = self.source_endpoint_ip

        if self.source_endpoint_instance_id is not None:
            result['SourceEndpointInstanceID'] = self.source_endpoint_instance_id

        if self.source_endpoint_instance_type is not None:
            result['SourceEndpointInstanceType'] = self.source_endpoint_instance_type

        if self.source_endpoint_oracle_sid is not None:
            result['SourceEndpointOracleSID'] = self.source_endpoint_oracle_sid

        if self.source_endpoint_owner_id is not None:
            result['SourceEndpointOwnerID'] = self.source_endpoint_owner_id

        if self.source_endpoint_password is not None:
            result['SourceEndpointPassword'] = self.source_endpoint_password

        if self.source_endpoint_port is not None:
            result['SourceEndpointPort'] = self.source_endpoint_port

        if self.source_endpoint_region is not None:
            result['SourceEndpointRegion'] = self.source_endpoint_region

        if self.source_endpoint_role is not None:
            result['SourceEndpointRole'] = self.source_endpoint_role

        if self.source_endpoint_user_name is not None:
            result['SourceEndpointUserName'] = self.source_endpoint_user_name

        if self.src_ca_certificate_oss_url is not None:
            result['SrcCaCertificateOssUrl'] = self.src_ca_certificate_oss_url

        if self.src_ca_certificate_password is not None:
            result['SrcCaCertificatePassword'] = self.src_ca_certificate_password

        if self.src_client_cert_oss_url is not None:
            result['SrcClientCertOssUrl'] = self.src_client_cert_oss_url

        if self.src_client_key_oss_url is not None:
            result['SrcClientKeyOssUrl'] = self.src_client_key_oss_url

        if self.src_client_password is not None:
            result['SrcClientPassword'] = self.src_client_password

        if self.subscription_data_type_ddl is not None:
            result['SubscriptionDataTypeDDL'] = self.subscription_data_type_ddl

        if self.subscription_data_type_dml is not None:
            result['SubscriptionDataTypeDML'] = self.subscription_data_type_dml

        if self.subscription_instance_network_type is not None:
            result['SubscriptionInstanceNetworkType'] = self.subscription_instance_network_type

        if self.subscription_instance_vpcid is not None:
            result['SubscriptionInstanceVPCId'] = self.subscription_instance_vpcid

        if self.subscription_instance_vswitch_id is not None:
            result['SubscriptionInstanceVSwitchId'] = self.subscription_instance_vswitch_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Checkpoint') is not None:
            self.checkpoint = m.get('Checkpoint')

        if m.get('DbList') is not None:
            self.db_list = m.get('DbList')

        if m.get('DedicatedClusterId') is not None:
            self.dedicated_cluster_id = m.get('DedicatedClusterId')

        if m.get('DelayNotice') is not None:
            self.delay_notice = m.get('DelayNotice')

        if m.get('DelayPhone') is not None:
            self.delay_phone = m.get('DelayPhone')

        if m.get('DelayRuleTime') is not None:
            self.delay_rule_time = m.get('DelayRuleTime')

        if m.get('DtsBisLabel') is not None:
            self.dts_bis_label = m.get('DtsBisLabel')

        if m.get('DtsInstanceId') is not None:
            self.dts_instance_id = m.get('DtsInstanceId')

        if m.get('DtsJobId') is not None:
            self.dts_job_id = m.get('DtsJobId')

        if m.get('DtsJobName') is not None:
            self.dts_job_name = m.get('DtsJobName')

        if m.get('ErrorNotice') is not None:
            self.error_notice = m.get('ErrorNotice')

        if m.get('ErrorPhone') is not None:
            self.error_phone = m.get('ErrorPhone')

        if m.get('MaxDu') is not None:
            self.max_du = m.get('MaxDu')

        if m.get('MinDu') is not None:
            self.min_du = m.get('MinDu')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Reserve') is not None:
            self.reserve = m.get('Reserve')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SourceEndpointDatabaseName') is not None:
            self.source_endpoint_database_name = m.get('SourceEndpointDatabaseName')

        if m.get('SourceEndpointEngineName') is not None:
            self.source_endpoint_engine_name = m.get('SourceEndpointEngineName')

        if m.get('SourceEndpointIP') is not None:
            self.source_endpoint_ip = m.get('SourceEndpointIP')

        if m.get('SourceEndpointInstanceID') is not None:
            self.source_endpoint_instance_id = m.get('SourceEndpointInstanceID')

        if m.get('SourceEndpointInstanceType') is not None:
            self.source_endpoint_instance_type = m.get('SourceEndpointInstanceType')

        if m.get('SourceEndpointOracleSID') is not None:
            self.source_endpoint_oracle_sid = m.get('SourceEndpointOracleSID')

        if m.get('SourceEndpointOwnerID') is not None:
            self.source_endpoint_owner_id = m.get('SourceEndpointOwnerID')

        if m.get('SourceEndpointPassword') is not None:
            self.source_endpoint_password = m.get('SourceEndpointPassword')

        if m.get('SourceEndpointPort') is not None:
            self.source_endpoint_port = m.get('SourceEndpointPort')

        if m.get('SourceEndpointRegion') is not None:
            self.source_endpoint_region = m.get('SourceEndpointRegion')

        if m.get('SourceEndpointRole') is not None:
            self.source_endpoint_role = m.get('SourceEndpointRole')

        if m.get('SourceEndpointUserName') is not None:
            self.source_endpoint_user_name = m.get('SourceEndpointUserName')

        if m.get('SrcCaCertificateOssUrl') is not None:
            self.src_ca_certificate_oss_url = m.get('SrcCaCertificateOssUrl')

        if m.get('SrcCaCertificatePassword') is not None:
            self.src_ca_certificate_password = m.get('SrcCaCertificatePassword')

        if m.get('SrcClientCertOssUrl') is not None:
            self.src_client_cert_oss_url = m.get('SrcClientCertOssUrl')

        if m.get('SrcClientKeyOssUrl') is not None:
            self.src_client_key_oss_url = m.get('SrcClientKeyOssUrl')

        if m.get('SrcClientPassword') is not None:
            self.src_client_password = m.get('SrcClientPassword')

        if m.get('SubscriptionDataTypeDDL') is not None:
            self.subscription_data_type_ddl = m.get('SubscriptionDataTypeDDL')

        if m.get('SubscriptionDataTypeDML') is not None:
            self.subscription_data_type_dml = m.get('SubscriptionDataTypeDML')

        if m.get('SubscriptionInstanceNetworkType') is not None:
            self.subscription_instance_network_type = m.get('SubscriptionInstanceNetworkType')

        if m.get('SubscriptionInstanceVPCId') is not None:
            self.subscription_instance_vpcid = m.get('SubscriptionInstanceVPCId')

        if m.get('SubscriptionInstanceVSwitchId') is not None:
            self.subscription_instance_vswitch_id = m.get('SubscriptionInstanceVSwitchId')

        return self

