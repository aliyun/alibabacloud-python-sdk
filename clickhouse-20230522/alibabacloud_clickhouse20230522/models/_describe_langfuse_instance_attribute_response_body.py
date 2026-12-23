# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_clickhouse20230522 import models as main_models
from darabonba.model import DaraModel

class DescribeLangfuseInstanceAttributeResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.DescribeLangfuseInstanceAttributeResponseBodyData = None,
        request_id: str = None,
    ):
        # The response data.
        self.data = data
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.DescribeLangfuseInstanceAttributeResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeLangfuseInstanceAttributeResponseBodyData(DaraModel):
    def __init__(
        self,
        ai_gateway_instance_name: str = None,
        charge_type: str = None,
        clickhouse_database: str = None,
        clickhouse_instance_id: str = None,
        clickhouse_instance_type: str = None,
        create_time: str = None,
        dbinstance_id: str = None,
        deploy_schema: str = None,
        description: str = None,
        disable_signup: bool = None,
        disable_username_password: bool = None,
        engine: str = None,
        engine_version: str = None,
        expire_time: str = None,
        instance_class: str = None,
        latest_engine_minor_version: str = None,
        lock_mode: str = None,
        lock_reason: str = None,
        login_endpoint_type: str = None,
        maintain_end_time: str = None,
        maintain_start_time: str = None,
        multi_zones: List[main_models.DescribeLangfuseInstanceAttributeResponseBodyDataMultiZones] = None,
        node_count: int = None,
        region_id: str = None,
        resource_group_id: str = None,
        status: str = None,
        upgrade_switch_time: str = None,
        v_switch_id: str = None,
        vpc_id: str = None,
        zone_id: str = None,
    ):
        # The name of the associated AI gateway instance. The format is cgw- followed by 16 hexadecimal characters. If no AI gateway is associated, an empty value is returned.
        self.ai_gateway_instance_name = ai_gateway_instance_name
        # The billing method.
        self.charge_type = charge_type
        # The name of the ApsaraDB for ClickHouse database used by Langfuse.
        self.clickhouse_database = clickhouse_database
        # The ID of the ApsaraDB for ClickHouse instance used by the Langfuse instance.
        self.clickhouse_instance_id = clickhouse_instance_id
        # The type of the ApsaraDB for ClickHouse instance used by Langfuse, such as Enterprise Edition or Community Edition.
        self.clickhouse_instance_type = clickhouse_instance_type
        # The creation time of the cluster. Format: yyyy-MM-ddTHH:mm:ssZ.
        self.create_time = create_time
        # The cluster ID.
        self.dbinstance_id = dbinstance_id
        # The zone deployment status of the cluster. Valid values:
        # 
        # - single_az: The server is deployed to the primary zone specified by ZoneId.
        # - multi_az: The server is deployed to multiple zones specified by MultiZones.
        # 
        # The keeper is always deployed to multiple zones specified by MultiZones.
        self.deploy_schema = deploy_schema
        # The cluster description.
        self.description = description
        # Specifies whether registration through the Langfuse UI is disabled. Valid values:
        # - true: Registration is disabled.
        # - false: Registration is allowed.
        # If this parameter is not specified, false is returned.
        self.disable_signup = disable_signup
        # Specifies whether logon with a username and password is disabled. Valid values:
        # - true: Logon with a username and password is disabled.
        # - false: Logon with a username and password is allowed.
        # If this parameter is not specified, false is returned. After logon with a username and password is disabled, users can only log on through SSO.
        self.disable_username_password = disable_username_password
        # The engine type.
        self.engine = engine
        # The DPI engine version.
        self.engine_version = engine_version
        # The expiration time of the cluster. Format: yyyy-MM-ddTHH:mm:ssZ.
        # > For pay-as-you-go clusters, no expiration time is available and an empty value is returned.
        self.expire_time = expire_time
        # The instance class. Valid values:
        # 
        # - enterprise: Enterprise Edition.
        self.instance_class = instance_class
        # The latest minor engine version.
        self.latest_engine_minor_version = latest_engine_minor_version
        # The lock mode of the cluster.
        self.lock_mode = lock_mode
        # The reason why the cluster is locked.
        self.lock_reason = lock_reason
        # The type of the logon access endpoint, which determines whether the public endpoint or the VPC internal endpoint is used as the base URL for SSO callbacks. Valid values:
        # - public: The public endpoint.
        # - vpc: The VPC internal endpoint.
        # If this parameter is not specified, public is returned.
        self.login_endpoint_type = login_endpoint_type
        # The end time of the maintenance window.
        self.maintain_end_time = maintain_end_time
        # The start time of the maintenance window.
        self.maintain_start_time = maintain_start_time
        # The multi-zone information.
        self.multi_zones = multi_zones
        # The number of nodes.
        self.node_count = node_count
        # The region ID.
        self.region_id = region_id
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # The instance status.
        self.status = status
        # The scheduled switchover time for the upgrade last requested by calling UpgradeLangfuseMinorVersion. Format: yyyy-MM-ddTHH:mm:ssZ (UTC). If no upgrade is scheduled, an empty value is returned.
        self.upgrade_switch_time = upgrade_switch_time
        # The vSwitch ID.
        self.v_switch_id = v_switch_id
        # The ID of the virtual private cloud (VPC).
        self.vpc_id = vpc_id
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        if self.multi_zones:
            for v1 in self.multi_zones:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ai_gateway_instance_name is not None:
            result['AiGatewayInstanceName'] = self.ai_gateway_instance_name

        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        if self.clickhouse_database is not None:
            result['ClickhouseDatabase'] = self.clickhouse_database

        if self.clickhouse_instance_id is not None:
            result['ClickhouseInstanceId'] = self.clickhouse_instance_id

        if self.clickhouse_instance_type is not None:
            result['ClickhouseInstanceType'] = self.clickhouse_instance_type

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.deploy_schema is not None:
            result['DeploySchema'] = self.deploy_schema

        if self.description is not None:
            result['Description'] = self.description

        if self.disable_signup is not None:
            result['DisableSignup'] = self.disable_signup

        if self.disable_username_password is not None:
            result['DisableUsernamePassword'] = self.disable_username_password

        if self.engine is not None:
            result['Engine'] = self.engine

        if self.engine_version is not None:
            result['EngineVersion'] = self.engine_version

        if self.expire_time is not None:
            result['ExpireTime'] = self.expire_time

        if self.instance_class is not None:
            result['InstanceClass'] = self.instance_class

        if self.latest_engine_minor_version is not None:
            result['LatestEngineMinorVersion'] = self.latest_engine_minor_version

        if self.lock_mode is not None:
            result['LockMode'] = self.lock_mode

        if self.lock_reason is not None:
            result['LockReason'] = self.lock_reason

        if self.login_endpoint_type is not None:
            result['LoginEndpointType'] = self.login_endpoint_type

        if self.maintain_end_time is not None:
            result['MaintainEndTime'] = self.maintain_end_time

        if self.maintain_start_time is not None:
            result['MaintainStartTime'] = self.maintain_start_time

        result['MultiZones'] = []
        if self.multi_zones is not None:
            for k1 in self.multi_zones:
                result['MultiZones'].append(k1.to_map() if k1 else None)

        if self.node_count is not None:
            result['NodeCount'] = self.node_count

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.status is not None:
            result['Status'] = self.status

        if self.upgrade_switch_time is not None:
            result['UpgradeSwitchTime'] = self.upgrade_switch_time

        if self.v_switch_id is not None:
            result['VSwitchId'] = self.v_switch_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AiGatewayInstanceName') is not None:
            self.ai_gateway_instance_name = m.get('AiGatewayInstanceName')

        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        if m.get('ClickhouseDatabase') is not None:
            self.clickhouse_database = m.get('ClickhouseDatabase')

        if m.get('ClickhouseInstanceId') is not None:
            self.clickhouse_instance_id = m.get('ClickhouseInstanceId')

        if m.get('ClickhouseInstanceType') is not None:
            self.clickhouse_instance_type = m.get('ClickhouseInstanceType')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('DeploySchema') is not None:
            self.deploy_schema = m.get('DeploySchema')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DisableSignup') is not None:
            self.disable_signup = m.get('DisableSignup')

        if m.get('DisableUsernamePassword') is not None:
            self.disable_username_password = m.get('DisableUsernamePassword')

        if m.get('Engine') is not None:
            self.engine = m.get('Engine')

        if m.get('EngineVersion') is not None:
            self.engine_version = m.get('EngineVersion')

        if m.get('ExpireTime') is not None:
            self.expire_time = m.get('ExpireTime')

        if m.get('InstanceClass') is not None:
            self.instance_class = m.get('InstanceClass')

        if m.get('LatestEngineMinorVersion') is not None:
            self.latest_engine_minor_version = m.get('LatestEngineMinorVersion')

        if m.get('LockMode') is not None:
            self.lock_mode = m.get('LockMode')

        if m.get('LockReason') is not None:
            self.lock_reason = m.get('LockReason')

        if m.get('LoginEndpointType') is not None:
            self.login_endpoint_type = m.get('LoginEndpointType')

        if m.get('MaintainEndTime') is not None:
            self.maintain_end_time = m.get('MaintainEndTime')

        if m.get('MaintainStartTime') is not None:
            self.maintain_start_time = m.get('MaintainStartTime')

        self.multi_zones = []
        if m.get('MultiZones') is not None:
            for k1 in m.get('MultiZones'):
                temp_model = main_models.DescribeLangfuseInstanceAttributeResponseBodyDataMultiZones()
                self.multi_zones.append(temp_model.from_map(k1))

        if m.get('NodeCount') is not None:
            self.node_count = m.get('NodeCount')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpgradeSwitchTime') is not None:
            self.upgrade_switch_time = m.get('UpgradeSwitchTime')

        if m.get('VSwitchId') is not None:
            self.v_switch_id = m.get('VSwitchId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class DescribeLangfuseInstanceAttributeResponseBodyDataMultiZones(DaraModel):
    def __init__(
        self,
        v_switch_ids: List[str] = None,
        zone_id: str = None,
    ):
        # The vSwitch ID.
        self.v_switch_ids = v_switch_ids
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

