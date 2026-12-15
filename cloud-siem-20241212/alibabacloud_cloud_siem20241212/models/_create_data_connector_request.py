# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDataConnectorRequest(DaraModel):
    def __init__(
        self,
        auth_config_id: str = None,
        auth_config_product: str = None,
        auth_config_vendor: str = None,
        data_connector_config: str = None,
        data_connector_status: str = None,
        data_connector_type: str = None,
        dest_data_source_id: str = None,
        lang: str = None,
        log_project_name: str = None,
        log_region_id: str = None,
        log_store_name: str = None,
        region_id: str = None,
        role_for: int = None,
        src_data_type: str = None,
    ):
        # The ID of the configuration item for the Kafka or S3 instance connected to the data connector in the multi-cloud configuration.
        self.auth_config_id = auth_config_id
        # The cloud service to which the authentication configuration belongs.
        self.auth_config_product = auth_config_product
        # The name of the authentication vendor.
        self.auth_config_vendor = auth_config_vendor
        # The configuration information of the data connector.
        # 
        # This parameter is required.
        self.data_connector_config = data_connector_config
        # The enabling status. Valid values:
        # - "enabled"
        # - "disabled"
        # 
        # Default value: "enabled".
        self.data_connector_status = data_connector_status
        # The type of the data connector. Valid values:
        # ● "oss"
        # ● "s3"
        # ● "kafka"
        # 
        # This parameter is required.
        self.data_connector_type = data_connector_type
        # The ID of the destination data source.
        # 
        # This parameter is required.
        self.dest_data_source_id = dest_data_source_id
        # The language of the response message. Valid values:
        # - **zh** (default): Chinese.
        # - **en**: English.
        self.lang = lang
        # The project of the destination data source.
        # 
        # This parameter is required.
        self.log_project_name = log_project_name
        # The region of the destination data source.
        # 
        # This parameter is required.
        self.log_region_id = log_region_id
        # The Logstore of the destination data source.
        # 
        # This parameter is required.
        self.log_store_name = log_store_name
        # The region where the data management center of Threat Analysis is located. You must select the region of the management center based on the region where your assets are located. Valid values:
        # - cn-hangzhou: The assets are located in the Chinese mainland.
        # - ap-southeast-1: The assets are located outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the user whose perspective the administrator switches to.
        self.role_for = role_for
        # The type of the source data source. Examples:
        # - "oss"
        # - "kafka"
        # - "s3"
        # 
        # This parameter is required.
        self.src_data_type = src_data_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_config_id is not None:
            result['AuthConfigId'] = self.auth_config_id

        if self.auth_config_product is not None:
            result['AuthConfigProduct'] = self.auth_config_product

        if self.auth_config_vendor is not None:
            result['AuthConfigVendor'] = self.auth_config_vendor

        if self.data_connector_config is not None:
            result['DataConnectorConfig'] = self.data_connector_config

        if self.data_connector_status is not None:
            result['DataConnectorStatus'] = self.data_connector_status

        if self.data_connector_type is not None:
            result['DataConnectorType'] = self.data_connector_type

        if self.dest_data_source_id is not None:
            result['DestDataSourceId'] = self.dest_data_source_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.log_project_name is not None:
            result['LogProjectName'] = self.log_project_name

        if self.log_region_id is not None:
            result['LogRegionId'] = self.log_region_id

        if self.log_store_name is not None:
            result['LogStoreName'] = self.log_store_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.role_for is not None:
            result['RoleFor'] = self.role_for

        if self.src_data_type is not None:
            result['SrcDataType'] = self.src_data_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthConfigId') is not None:
            self.auth_config_id = m.get('AuthConfigId')

        if m.get('AuthConfigProduct') is not None:
            self.auth_config_product = m.get('AuthConfigProduct')

        if m.get('AuthConfigVendor') is not None:
            self.auth_config_vendor = m.get('AuthConfigVendor')

        if m.get('DataConnectorConfig') is not None:
            self.data_connector_config = m.get('DataConnectorConfig')

        if m.get('DataConnectorStatus') is not None:
            self.data_connector_status = m.get('DataConnectorStatus')

        if m.get('DataConnectorType') is not None:
            self.data_connector_type = m.get('DataConnectorType')

        if m.get('DestDataSourceId') is not None:
            self.dest_data_source_id = m.get('DestDataSourceId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('LogProjectName') is not None:
            self.log_project_name = m.get('LogProjectName')

        if m.get('LogRegionId') is not None:
            self.log_region_id = m.get('LogRegionId')

        if m.get('LogStoreName') is not None:
            self.log_store_name = m.get('LogStoreName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RoleFor') is not None:
            self.role_for = m.get('RoleFor')

        if m.get('SrcDataType') is not None:
            self.src_data_type = m.get('SrcDataType')

        return self

