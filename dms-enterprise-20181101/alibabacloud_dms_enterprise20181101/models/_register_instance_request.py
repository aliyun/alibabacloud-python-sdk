# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RegisterInstanceRequest(DaraModel):
    def __init__(
        self,
        data_link_name: str = None,
        database_password: str = None,
        database_user: str = None,
        dba_uid: int = None,
        dba_uid_by_string: str = None,
        ddl_online: int = None,
        ecs_instance_id: str = None,
        ecs_region: str = None,
        enable_sell_sitd: str = None,
        env_type: str = None,
        export_timeout: int = None,
        host: str = None,
        instance_alias: str = None,
        instance_source: str = None,
        instance_type: str = None,
        network_type: str = None,
        port: int = None,
        query_timeout: int = None,
        resource_group: str = None,
        safe_rule: str = None,
        sid: str = None,
        skip_test: bool = None,
        template_id: int = None,
        template_type: str = None,
        tid: int = None,
        use_dsql: int = None,
        vpc_id: str = None,
    ):
        # The name of the datalink for cross-database query.
        # 
        # > - This parameter is required if UseDsql is set to 1.
        # > - The datalink name can only contain lowercase letters and underscores (_).
        # > - The datalink name must be globally unique within the tenant.
        self.data_link_name = data_link_name
        # The password used to access the database.
        # 
        # This parameter is required.
        self.database_password = database_password
        # The username used to access the database.
        # 
        # This parameter is required.
        self.database_user = database_user
        # The UID of the user who assumes the DBA role for the instance. You can call the [ListUsers](https://help.aliyun.com/document_detail/141938.html) or [GetInstance](https://help.aliyun.com/document_detail/141567.html) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.dba_uid = dba_uid
        # The string used to replace the DbaUid field. You can enter a non-numeric DBA UID, such as a role account.
        self.dba_uid_by_string = dba_uid_by_string
        # Specifies whether schema evolution is prioritized. Valid values:
        # - **0**: not used
        # - **1**: native lock-free takes priority, falling back to execute in DMS if failed
        # - **2**: execute via DMS lock-free
        # 
        # > Supported database types: ApsaraDB RDS for MySQL, PolarDB for MySQL engine, ApsaraDB MyBase for MySQL, and MySQL databases from other sources.
        self.ddl_online = ddl_online
        # The ECS instance ID.
        # 
        # > This parameter is required if InstanceSource is set to ECS_OWN.
        self.ecs_instance_id = ecs_instance_id
        # The region where the instance resides.
        # 
        # > This parameter is required if InstanceSource is set to RDS, ECS_OWN, or VPC_IDC.
        self.ecs_region = ecs_region
        # Specifies whether to enable sensitive data protection. Valid values:
        # - **Y**: enables sensitive data protection
        # - **NULL or other values**: disables sensitive data protection
        self.enable_sell_sitd = enable_sell_sitd
        # The environment type. Valid values:
        # - product: production environment
        # - dev: development environment
        # - pre: staging environment
        # - test: test environment
        # - sit: SIT environment
        # - uat: UAT environment
        # - pet: stress testing environment
        # - stag: STAG environment
        # 
        # This parameter is required.
        self.env_type = env_type
        # The export timeout period. Unit: seconds.
        # 
        # This parameter is required.
        self.export_timeout = export_timeout
        # The host address of the destination database.
        # 
        # This parameter is required.
        self.host = host
        # The alias of the instance. This alias helps you quickly identify and locate the instance.
        # 
        # This parameter is required.
        self.instance_alias = instance_alias
        # The source of the database instance. Valid values:
        # 
        # - **PUBLIC_OWN**: self-managed instance connected over the Internet
        # - **RDS**: ApsaraDB RDS instance
        # - **ECS_OWN**: self-managed instance hosted on an ECS instance
        # - **VPC_IDC**: self-managed instance in a VPC-connected IDC
        # 
        # This parameter is required.
        self.instance_source = instance_source
        # The database type. For valid values, see [DbType parameter description](https://help.aliyun.com/document_detail/198106.html).
        # 
        # This parameter is required.
        self.instance_type = instance_type
        # The network type. Valid values:
        # 
        # - **CLASSIC**: classic network
        # - **VPC**: VPC
        # 
        # This parameter is required.
        self.network_type = network_type
        # The access port of the destination database.
        # 
        # This parameter is required.
        self.port = port
        # The query timeout period. Unit: seconds.
        # 
        # This parameter is required.
        self.query_timeout = query_timeout
        # The name of the resource group to which the instance belongs.
        self.resource_group = resource_group
        # The security rule set (GroupName) of the instance. You can call the [ListStandardGroups](https://help.aliyun.com/document_detail/417891.html) or [GetInstance](https://help.aliyun.com/document_detail/141567.html) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.safe_rule = safe_rule
        # The SID of the database.
        # 
        # > This parameter is required if InstanceType is set to ORACLE.
        self.sid = sid
        # Specifies whether the instance ignores the connectivity test. Valid values:
        # - **true**: ignored
        # - **false**: not ignored
        self.skip_test = skip_test
        # The ID of the classification template. You can call the [ListClassificationTemplates](https://help.aliyun.com/document_detail/460613.html) operation to obtain the value of this parameter.
        self.template_id = template_id
        # The classification template type. You can call the [ListClassificationTemplates](https://help.aliyun.com/document_detail/460613.html) operation to obtain the value of this parameter.
        self.template_type = template_type
        # The tenant ID. You can call the [GetUserActiveTenant](https://help.aliyun.com/document_detail/198073.html) operation to obtain the value of this parameter.
        self.tid = tid
        # Specifies whether to enable cross-instance query. Valid values:
        # - **0**: disabled
        # - **1**: enabled
        # 
        # > Supported database types: MySQL, SQL Server, PostgreSQL, PolarDB for PostgreSQL (Compatible with Oracle), and Redis.
        self.use_dsql = use_dsql
        # The VPC ID.
        # 
        # > This parameter is required if InstanceSource is set to VPC_IDC.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_link_name is not None:
            result['DataLinkName'] = self.data_link_name

        if self.database_password is not None:
            result['DatabasePassword'] = self.database_password

        if self.database_user is not None:
            result['DatabaseUser'] = self.database_user

        if self.dba_uid is not None:
            result['DbaUid'] = self.dba_uid

        if self.dba_uid_by_string is not None:
            result['DbaUidByString'] = self.dba_uid_by_string

        if self.ddl_online is not None:
            result['DdlOnline'] = self.ddl_online

        if self.ecs_instance_id is not None:
            result['EcsInstanceId'] = self.ecs_instance_id

        if self.ecs_region is not None:
            result['EcsRegion'] = self.ecs_region

        if self.enable_sell_sitd is not None:
            result['EnableSellSitd'] = self.enable_sell_sitd

        if self.env_type is not None:
            result['EnvType'] = self.env_type

        if self.export_timeout is not None:
            result['ExportTimeout'] = self.export_timeout

        if self.host is not None:
            result['Host'] = self.host

        if self.instance_alias is not None:
            result['InstanceAlias'] = self.instance_alias

        if self.instance_source is not None:
            result['InstanceSource'] = self.instance_source

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.port is not None:
            result['Port'] = self.port

        if self.query_timeout is not None:
            result['QueryTimeout'] = self.query_timeout

        if self.resource_group is not None:
            result['ResourceGroup'] = self.resource_group

        if self.safe_rule is not None:
            result['SafeRule'] = self.safe_rule

        if self.sid is not None:
            result['Sid'] = self.sid

        if self.skip_test is not None:
            result['SkipTest'] = self.skip_test

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.template_type is not None:
            result['TemplateType'] = self.template_type

        if self.tid is not None:
            result['Tid'] = self.tid

        if self.use_dsql is not None:
            result['UseDsql'] = self.use_dsql

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataLinkName') is not None:
            self.data_link_name = m.get('DataLinkName')

        if m.get('DatabasePassword') is not None:
            self.database_password = m.get('DatabasePassword')

        if m.get('DatabaseUser') is not None:
            self.database_user = m.get('DatabaseUser')

        if m.get('DbaUid') is not None:
            self.dba_uid = m.get('DbaUid')

        if m.get('DbaUidByString') is not None:
            self.dba_uid_by_string = m.get('DbaUidByString')

        if m.get('DdlOnline') is not None:
            self.ddl_online = m.get('DdlOnline')

        if m.get('EcsInstanceId') is not None:
            self.ecs_instance_id = m.get('EcsInstanceId')

        if m.get('EcsRegion') is not None:
            self.ecs_region = m.get('EcsRegion')

        if m.get('EnableSellSitd') is not None:
            self.enable_sell_sitd = m.get('EnableSellSitd')

        if m.get('EnvType') is not None:
            self.env_type = m.get('EnvType')

        if m.get('ExportTimeout') is not None:
            self.export_timeout = m.get('ExportTimeout')

        if m.get('Host') is not None:
            self.host = m.get('Host')

        if m.get('InstanceAlias') is not None:
            self.instance_alias = m.get('InstanceAlias')

        if m.get('InstanceSource') is not None:
            self.instance_source = m.get('InstanceSource')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('QueryTimeout') is not None:
            self.query_timeout = m.get('QueryTimeout')

        if m.get('ResourceGroup') is not None:
            self.resource_group = m.get('ResourceGroup')

        if m.get('SafeRule') is not None:
            self.safe_rule = m.get('SafeRule')

        if m.get('Sid') is not None:
            self.sid = m.get('Sid')

        if m.get('SkipTest') is not None:
            self.skip_test = m.get('SkipTest')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TemplateType') is not None:
            self.template_type = m.get('TemplateType')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        if m.get('UseDsql') is not None:
            self.use_dsql = m.get('UseDsql')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

