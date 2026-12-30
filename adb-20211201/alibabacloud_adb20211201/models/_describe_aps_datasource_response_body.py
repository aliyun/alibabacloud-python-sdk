# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_adb20211201 import models as main_models
from darabonba.model import DaraModel

class DescribeApsDatasourceResponseBody(DaraModel):
    def __init__(
        self,
        aps_datasource: main_models.DescribeApsDatasourceResponseBodyApsDatasource = None,
        request_id: str = None,
    ):
        # The APS data source information.
        self.aps_datasource = aps_datasource
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.aps_datasource:
            self.aps_datasource.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aps_datasource is not None:
            result['ApsDatasource'] = self.aps_datasource.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApsDatasource') is not None:
            temp_model = main_models.DescribeApsDatasourceResponseBodyApsDatasource()
            self.aps_datasource = temp_model.from_map(m.get('ApsDatasource'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeApsDatasourceResponseBodyApsDatasource(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        dbcluster_id: str = None,
        databricks_info: main_models.DescribeApsDatasourceResponseBodyApsDatasourceDatabricksInfo = None,
        datasource_description: str = None,
        datasource_name: str = None,
        datasource_type: str = None,
        hive_info: main_models.DescribeApsDatasourceResponseBodyApsDatasourceHiveInfo = None,
        kafka_info: main_models.DescribeApsDatasourceResponseBodyApsDatasourceKafkaInfo = None,
        polar_dbmysql_info: main_models.DescribeApsDatasourceResponseBodyApsDatasourcePolarDBMysqlInfo = None,
        rds_mysql_info: main_models.DescribeApsDatasourceResponseBodyApsDatasourceRdsMysqlInfo = None,
        sls_info: main_models.DescribeApsDatasourceResponseBodyApsDatasourceSlsInfo = None,
    ):
        # The creation time. The time is displayed in UTC and follows the ISO 8601 standard in the yyyy-MM-ddTHH:mm:ssZ format.
        self.create_time = create_time
        # The cluster ID.
        self.dbcluster_id = dbcluster_id
        # The Databricks information.
        self.databricks_info = databricks_info
        # The description of the data source.
        self.datasource_description = datasource_description
        # The name of the data source.
        self.datasource_name = datasource_name
        # The type of the data source.
        self.datasource_type = datasource_type
        # The Hive data source information.
        self.hive_info = hive_info
        # The Kafka instance information.
        self.kafka_info = kafka_info
        # This field is no longer supported.
        self.polar_dbmysql_info = polar_dbmysql_info
        # This field is no longer supported.
        self.rds_mysql_info = rds_mysql_info
        # The Simple Log Service (SLS) project.
        self.sls_info = sls_info

    def validate(self):
        if self.databricks_info:
            self.databricks_info.validate()
        if self.hive_info:
            self.hive_info.validate()
        if self.kafka_info:
            self.kafka_info.validate()
        if self.polar_dbmysql_info:
            self.polar_dbmysql_info.validate()
        if self.rds_mysql_info:
            self.rds_mysql_info.validate()
        if self.sls_info:
            self.sls_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.databricks_info is not None:
            result['DatabricksInfo'] = self.databricks_info.to_map()

        if self.datasource_description is not None:
            result['DatasourceDescription'] = self.datasource_description

        if self.datasource_name is not None:
            result['DatasourceName'] = self.datasource_name

        if self.datasource_type is not None:
            result['DatasourceType'] = self.datasource_type

        if self.hive_info is not None:
            result['HiveInfo'] = self.hive_info.to_map()

        if self.kafka_info is not None:
            result['KafkaInfo'] = self.kafka_info.to_map()

        if self.polar_dbmysql_info is not None:
            result['PolarDBMysqlInfo'] = self.polar_dbmysql_info.to_map()

        if self.rds_mysql_info is not None:
            result['RdsMysqlInfo'] = self.rds_mysql_info.to_map()

        if self.sls_info is not None:
            result['SlsInfo'] = self.sls_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DatabricksInfo') is not None:
            temp_model = main_models.DescribeApsDatasourceResponseBodyApsDatasourceDatabricksInfo()
            self.databricks_info = temp_model.from_map(m.get('DatabricksInfo'))

        if m.get('DatasourceDescription') is not None:
            self.datasource_description = m.get('DatasourceDescription')

        if m.get('DatasourceName') is not None:
            self.datasource_name = m.get('DatasourceName')

        if m.get('DatasourceType') is not None:
            self.datasource_type = m.get('DatasourceType')

        if m.get('HiveInfo') is not None:
            temp_model = main_models.DescribeApsDatasourceResponseBodyApsDatasourceHiveInfo()
            self.hive_info = temp_model.from_map(m.get('HiveInfo'))

        if m.get('KafkaInfo') is not None:
            temp_model = main_models.DescribeApsDatasourceResponseBodyApsDatasourceKafkaInfo()
            self.kafka_info = temp_model.from_map(m.get('KafkaInfo'))

        if m.get('PolarDBMysqlInfo') is not None:
            temp_model = main_models.DescribeApsDatasourceResponseBodyApsDatasourcePolarDBMysqlInfo()
            self.polar_dbmysql_info = temp_model.from_map(m.get('PolarDBMysqlInfo'))

        if m.get('RdsMysqlInfo') is not None:
            temp_model = main_models.DescribeApsDatasourceResponseBodyApsDatasourceRdsMysqlInfo()
            self.rds_mysql_info = temp_model.from_map(m.get('RdsMysqlInfo'))

        if m.get('SlsInfo') is not None:
            temp_model = main_models.DescribeApsDatasourceResponseBodyApsDatasourceSlsInfo()
            self.sls_info = temp_model.from_map(m.get('SlsInfo'))

        return self

class DescribeApsDatasourceResponseBodyApsDatasourceSlsInfo(DaraModel):
    def __init__(
        self,
        across: bool = None,
        across_role: str = None,
        across_uid: str = None,
        project: str = None,
        source_region_id: str = None,
        store: str = None,
    ):
        # Specifies whether the resource belongs to a different account. Valid values:
        # 
        # - **true**: The current network instance is a cross-account resource.
        # - **false**: The current network instance belongs to the current account.
        self.across = across
        # The name of the cross-account role.
        self.across_role = across_role
        # The cross-account UID.
        self.across_uid = across_uid
        # The name of the SLS project.
        self.project = project
        # The ID of the region to which the production site belongs.
        self.source_region_id = source_region_id
        # The name of the SLS Logstore.
        self.store = store

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.across is not None:
            result['Across'] = self.across

        if self.across_role is not None:
            result['AcrossRole'] = self.across_role

        if self.across_uid is not None:
            result['AcrossUid'] = self.across_uid

        if self.project is not None:
            result['Project'] = self.project

        if self.source_region_id is not None:
            result['SourceRegionId'] = self.source_region_id

        if self.store is not None:
            result['Store'] = self.store

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Across') is not None:
            self.across = m.get('Across')

        if m.get('AcrossRole') is not None:
            self.across_role = m.get('AcrossRole')

        if m.get('AcrossUid') is not None:
            self.across_uid = m.get('AcrossUid')

        if m.get('Project') is not None:
            self.project = m.get('Project')

        if m.get('SourceRegionId') is not None:
            self.source_region_id = m.get('SourceRegionId')

        if m.get('Store') is not None:
            self.store = m.get('Store')

        return self

class DescribeApsDatasourceResponseBodyApsDatasourceRdsMysqlInfo(DaraModel):
    def __init__(
        self,
        connect_url: str = None,
        instance_id: str = None,
        region_id: str = None,
        security_group: str = None,
        user_name: str = None,
    ):
        # The endpoint of the data source.
        self.connect_url = connect_url
        # The ID of the data source instance.
        self.instance_id = instance_id
        # The ID of the region where the data source resides.
        self.region_id = region_id
        # The security group ID.
        self.security_group = security_group
        # The username used to connect to the data source.
        self.user_name = user_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.connect_url is not None:
            result['ConnectUrl'] = self.connect_url

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.security_group is not None:
            result['SecurityGroup'] = self.security_group

        if self.user_name is not None:
            result['UserName'] = self.user_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConnectUrl') is not None:
            self.connect_url = m.get('ConnectUrl')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SecurityGroup') is not None:
            self.security_group = m.get('SecurityGroup')

        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')

        return self

class DescribeApsDatasourceResponseBodyApsDatasourcePolarDBMysqlInfo(DaraModel):
    def __init__(
        self,
        across: bool = None,
        across_role: str = None,
        across_uid: str = None,
        connect_url: str = None,
        instance_id: str = None,
        region_id: str = None,
        security_group: str = None,
        user_name: str = None,
    ):
        # Specifies whether the resource belongs to a different account.
        self.across = across
        # The name of the cross-account role.
        self.across_role = across_role
        # The cross-account UID.
        self.across_uid = across_uid
        # The endpoint of the data source.
        self.connect_url = connect_url
        # The ID of the data source instance.
        self.instance_id = instance_id
        # The ID of the region where the data source resides.
        self.region_id = region_id
        # The security group ID.
        self.security_group = security_group
        # The username used to connect to the data source.
        self.user_name = user_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.across is not None:
            result['Across'] = self.across

        if self.across_role is not None:
            result['AcrossRole'] = self.across_role

        if self.across_uid is not None:
            result['AcrossUid'] = self.across_uid

        if self.connect_url is not None:
            result['ConnectUrl'] = self.connect_url

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.security_group is not None:
            result['SecurityGroup'] = self.security_group

        if self.user_name is not None:
            result['UserName'] = self.user_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Across') is not None:
            self.across = m.get('Across')

        if m.get('AcrossRole') is not None:
            self.across_role = m.get('AcrossRole')

        if m.get('AcrossUid') is not None:
            self.across_uid = m.get('AcrossUid')

        if m.get('ConnectUrl') is not None:
            self.connect_url = m.get('ConnectUrl')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SecurityGroup') is not None:
            self.security_group = m.get('SecurityGroup')

        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')

        return self

class DescribeApsDatasourceResponseBodyApsDatasourceKafkaInfo(DaraModel):
    def __init__(
        self,
        kafka_cluster_id: str = None,
        kafka_topic: str = None,
    ):
        # The Kafka instance ID.
        self.kafka_cluster_id = kafka_cluster_id
        # kafka topic
        self.kafka_topic = kafka_topic

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.kafka_cluster_id is not None:
            result['KafkaClusterId'] = self.kafka_cluster_id

        if self.kafka_topic is not None:
            result['KafkaTopic'] = self.kafka_topic

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('KafkaClusterId') is not None:
            self.kafka_cluster_id = m.get('KafkaClusterId')

        if m.get('KafkaTopic') is not None:
            self.kafka_topic = m.get('KafkaTopic')

        return self

class DescribeApsDatasourceResponseBodyApsDatasourceHiveInfo(DaraModel):
    def __init__(
        self,
        emr_cluster_id: str = None,
        meta_store_uri: str = None,
        security_group: str = None,
        vswitch: str = None,
    ):
        # The EMR cluster ID.
        self.emr_cluster_id = emr_cluster_id
        # The Hive metastore URL.
        self.meta_store_uri = meta_store_uri
        # The security group ID.
        self.security_group = security_group
        # The vSwitch ID.
        self.vswitch = vswitch

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.emr_cluster_id is not None:
            result['EmrClusterId'] = self.emr_cluster_id

        if self.meta_store_uri is not None:
            result['MetaStoreUri'] = self.meta_store_uri

        if self.security_group is not None:
            result['SecurityGroup'] = self.security_group

        if self.vswitch is not None:
            result['Vswitch'] = self.vswitch

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EmrClusterId') is not None:
            self.emr_cluster_id = m.get('EmrClusterId')

        if m.get('MetaStoreUri') is not None:
            self.meta_store_uri = m.get('MetaStoreUri')

        if m.get('SecurityGroup') is not None:
            self.security_group = m.get('SecurityGroup')

        if m.get('Vswitch') is not None:
            self.vswitch = m.get('Vswitch')

        return self

class DescribeApsDatasourceResponseBodyApsDatasourceDatabricksInfo(DaraModel):
    def __init__(
        self,
        access_token: str = None,
        workspace_url: str = None,
    ):
        # The token used to access Databricks.
        self.access_token = access_token
        # The workspace URL.
        self.workspace_url = workspace_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_token is not None:
            result['accessToken'] = self.access_token

        if self.workspace_url is not None:
            result['workspaceURL'] = self.workspace_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accessToken') is not None:
            self.access_token = m.get('accessToken')

        if m.get('workspaceURL') is not None:
            self.workspace_url = m.get('workspaceURL')

        return self

