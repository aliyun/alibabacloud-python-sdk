# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddInstanceRequest(DaraModel):
    def __init__(
        self,
        data_link_name: str = None,
        database_password: str = None,
        database_user: str = None,
        dba_id: int = None,
        ddl_online: int = None,
        ecs_instance_id: str = None,
        ecs_region: str = None,
        enable_sell_common: str = None,
        enable_sell_sitd: str = None,
        enable_sell_stable: str = None,
        enable_sell_trust: str = None,
        env_type: str = None,
        export_timeout: int = None,
        host: str = None,
        instance_alias: str = None,
        instance_source: str = None,
        instance_type: str = None,
        login_type: int = None,
        network_type: str = None,
        port: int = None,
        query_timeout: int = None,
        role_arn: str = None,
        safe_rule: str = None,
        sid: str = None,
        skip_test: bool = None,
        template_id: int = None,
        template_type: str = None,
        tid: int = None,
        use_dsql: int = None,
        use_ssl: int = None,
        vpc_id: str = None,
    ):
        # The name of the cross-database query datalink.
        # 
        # > - This parameter is required if UseDsql is set to 1.
        # > - The DBLink name can contain only lowercase letters and underscores (_).
        # > - The DBLink name must be globally unique within the tenant.
        self.data_link_name = data_link_name
        # The database password.
        self.database_password = database_password
        # The database account.
        self.database_user = database_user
        # The user ID of the DBA for the instance. You can call the [ListUsers](https://help.aliyun.com/document_detail/141938.html) or [GetInstance](https://help.aliyun.com/document_detail/141567.html) operation to obtain this value.
        self.dba_id = dba_id
        # Specifies whether DMS structure change is prioritized. Valid values:
        # - **0**: Do not use.
        # - **1**: Native Online DDL takes priority.
        # - **2**: DMS lock-free structure change takes priority.
        # 
        # > Supported database types: ApsaraDB RDS for MySQL, PolarDB for MySQL, MyBase for MySQL, and other MySQL sources.
        self.ddl_online = ddl_online
        # The instance ID. For example, if your instance is a Database Gateway instance, enter the gateway ID.
        # 
        # > This parameter is required if InstanceSource is set to ECS_OWN or GATEWAY.
        self.ecs_instance_id = ecs_instance_id
        # The region in which the instance resides.
        # 
        # > This parameter is required if InstanceSource is set to RDS, ECS_OWN, GATEWAY, or VPC_IDC.
        self.ecs_region = ecs_region
        # Specifies whether to enable the security collaboration feature for the instance. Valid values:
        # - Y: Enable.
        # - N: Do not enable.
        self.enable_sell_common = enable_sell_common
        # Specifies whether to enable the sensitive data protection feature for the instance. Valid values:
        # - Y: Enable.
        # - N: Do not enable.
        self.enable_sell_sitd = enable_sell_sitd
        # Specifies whether to enable the stable change feature for the instance. Valid values:
        # - Y: Enable.
        # - N: Do not enable.
        self.enable_sell_stable = enable_sell_stable
        # Specifies whether to enable security hosting for the instance. Valid values:
        # - Y: Enable security hosting mode.
        # - N: Do not enable security hosting mode.
        # 
        # This parameter is required.
        self.enable_sell_trust = enable_sell_trust
        # The environment type. Valid values:
        # - **product**: production environment.
        # - **dev**: development environment.
        # - **pre**: pre-release environment.
        # - **test**: test environment.
        # - **sit**: SIT environment.
        # - **uat**: UAT environment.
        # - **pet**: stress testing environment.
        # - **stag**: STAG environment.
        # 
        # This parameter is required.
        self.env_type = env_type
        # The export timeout period. Unit: seconds.
        # 
        # This parameter is required.
        self.export_timeout = export_timeout
        # The database connection address.
        # 
        # This parameter is required.
        self.host = host
        # The alias of the instance, which helps you quickly identify the instance.
        # 
        # This parameter is required.
        self.instance_alias = instance_alias
        # The source of the instance. Valid values:
        # 
        # - **PUBLIC_OWN**: a self-managed instance connected over the Internet.
        # - **RDS**: an ApsaraDB RDS instance.
        # - **ECS_OWN**: a self-managed instance on an ECS instance.
        # - **VPC_IDC**: a self-managed instance in a VPC-connected IDC.
        # - **GATEWAY**: a Database Gateway instance.
        # 
        # This parameter is required.
        self.instance_source = instance_source
        # The database type. For valid values, see [DbType parameter description](https://help.aliyun.com/document_detail/198106.html).
        # 
        # This parameter is required.
        self.instance_type = instance_type
        # - 0: username and password logon.
        # - 1: password-only (Redis).
        # - 2: password-free logon (Redis).
        self.login_type = login_type
        # The network type. Valid values:
        # 
        # - **CLASSIC**: classic network.
        # - **VPC**: VPC network.
        # 
        # This parameter is required.
        self.network_type = network_type
        # The database connection port.
        # 
        # This parameter is required.
        self.port = port
        # The query timeout period. Unit: seconds.
        # 
        # This parameter is required.
        self.query_timeout = query_timeout
        # The ARN of the authorized role in the target account, used for cross-tenant registration.
        self.role_arn = role_arn
        # If you want to enable the security collaboration feature, you must specify the security rule set (GroupName) for the instance. You can call the [ListStandardGroups](https://help.aliyun.com/document_detail/465940.html) or [GetInstance](https://help.aliyun.com/document_detail/465826.html) operation to obtain this value.
        self.safe_rule = safe_rule
        # The SID of the instance.
        # 
        # > This parameter is required if InstanceType is set to ORACLE.
        self.sid = sid
        # Specifies whether to skip the connectivity test for the instance. Valid values:
        # - **true**: Skip.
        # - **false**: Do not skip.
        self.skip_test = skip_test
        # The ID of the data classification template. You can call the [ListClassificationTemplates](https://help.aliyun.com/document_detail/465947.html) operation to obtain this value.
        self.template_id = template_id
        # The categorization templatetype. You can call the [ListClassificationTemplates](https://help.aliyun.com/document_detail/465947.html) operation to obtain this value.
        self.template_type = template_type
        # The tenant ID.
        # > You can find the tenant ID by hovering over the profile icon in the upper-right corner of the DMS console.
        self.tid = tid
        # Specifies whether to enable cross-instance query. Valid values:
        # - **0**: Disable.
        # - **1**: Enable.
        # 
        # > Supported database types: MySQL, SQL Server, PostgreSQL, PolarDB for PostgreSQL (Oracle-Compatible), and Redis.
        self.use_dsql = use_dsql
        # Specifies whether to enable SSL connection. After SSL is enabled, DMS connects to the database over SSL. The database must have SSL enabled before you use this parameter. Valid values:
        # 
        # - **0**: Default value (DMS and the database service automatically negotiate whether to enable SSL). The system automatically identifies whether the target database has SSL enabled. If SSL is enabled, DMS connects to the database over SSL. Otherwise, DMS connects through a regular method.
        # - **1**: Enable SSL connection. If the database does not have SSL enabled, this parameter does not take effect.
        # - **-1**: Disable SSL connection.
        # 
        # > - This configuration item is available only when the database type is MySQL or Redis.
        # > - SSL (Secure Sockets Layer) encrypts network Connections at the transport layer, improving the security and integrity of communication data, but increases network connection response time.
        self.use_ssl = use_ssl
        # The instance ID of the VPC.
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

        if self.dba_id is not None:
            result['DbaId'] = self.dba_id

        if self.ddl_online is not None:
            result['DdlOnline'] = self.ddl_online

        if self.ecs_instance_id is not None:
            result['EcsInstanceId'] = self.ecs_instance_id

        if self.ecs_region is not None:
            result['EcsRegion'] = self.ecs_region

        if self.enable_sell_common is not None:
            result['EnableSellCommon'] = self.enable_sell_common

        if self.enable_sell_sitd is not None:
            result['EnableSellSitd'] = self.enable_sell_sitd

        if self.enable_sell_stable is not None:
            result['EnableSellStable'] = self.enable_sell_stable

        if self.enable_sell_trust is not None:
            result['EnableSellTrust'] = self.enable_sell_trust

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

        if self.login_type is not None:
            result['LoginType'] = self.login_type

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.port is not None:
            result['Port'] = self.port

        if self.query_timeout is not None:
            result['QueryTimeout'] = self.query_timeout

        if self.role_arn is not None:
            result['RoleArn'] = self.role_arn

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

        if self.use_ssl is not None:
            result['UseSsl'] = self.use_ssl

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

        if m.get('DbaId') is not None:
            self.dba_id = m.get('DbaId')

        if m.get('DdlOnline') is not None:
            self.ddl_online = m.get('DdlOnline')

        if m.get('EcsInstanceId') is not None:
            self.ecs_instance_id = m.get('EcsInstanceId')

        if m.get('EcsRegion') is not None:
            self.ecs_region = m.get('EcsRegion')

        if m.get('EnableSellCommon') is not None:
            self.enable_sell_common = m.get('EnableSellCommon')

        if m.get('EnableSellSitd') is not None:
            self.enable_sell_sitd = m.get('EnableSellSitd')

        if m.get('EnableSellStable') is not None:
            self.enable_sell_stable = m.get('EnableSellStable')

        if m.get('EnableSellTrust') is not None:
            self.enable_sell_trust = m.get('EnableSellTrust')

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

        if m.get('LoginType') is not None:
            self.login_type = m.get('LoginType')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('QueryTimeout') is not None:
            self.query_timeout = m.get('QueryTimeout')

        if m.get('RoleArn') is not None:
            self.role_arn = m.get('RoleArn')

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

        if m.get('UseSsl') is not None:
            self.use_ssl = m.get('UseSsl')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

