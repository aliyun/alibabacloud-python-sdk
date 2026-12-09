# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeNetworkMappingsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        network_mappings: main_models.DescribeNetworkMappingsResponseBodyNetworkMappings = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The return code. The value is 200 if the call is successful, or a numeric string corresponding to the error code if the call fails.
        self.code = code
        # The return message. The value is successful if the call is successful, or the error description if the call fails.
        self.message = message
        # The vSwitch mappings.
        self.network_mappings = network_mappings
        # The request ID. It is generated and passed through by the POP gateway for troubleshooting.
        self.request_id = request_id
        # Indicates whether the call was successful. If the value is false, the gateway maps the Code and Message to an API error.
        self.success = success

    def validate(self):
        if self.network_mappings:
            self.network_mappings.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.network_mappings is not None:
            result['NetworkMappings'] = self.network_mappings.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('NetworkMappings') is not None:
            temp_model = main_models.DescribeNetworkMappingsResponseBodyNetworkMappings()
            self.network_mappings = temp_model.from_map(m.get('NetworkMappings'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DescribeNetworkMappingsResponseBodyNetworkMappings(DaraModel):
    def __init__(
        self,
        network_mapping: List[main_models.DescribeNetworkMappingsResponseBodyNetworkMappingsNetworkMapping] = None,
    ):
        # The list of vSwitch mappings.
        self.network_mapping = network_mapping

    def validate(self):
        if self.network_mapping:
            for v1 in self.network_mapping:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['NetworkMapping'] = []
        if self.network_mapping is not None:
            for k1 in self.network_mapping:
                result['NetworkMapping'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.network_mapping = []
        if m.get('NetworkMapping') is not None:
            for k1 in m.get('NetworkMapping'):
                temp_model = main_models.DescribeNetworkMappingsResponseBodyNetworkMappingsNetworkMapping()
                self.network_mapping.append(temp_model.from_map(k1))

        return self

class DescribeNetworkMappingsResponseBodyNetworkMappingsNetworkMapping(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        error_code: str = None,
        error_params: str = None,
        network_mapping_id: str = None,
        primary_infrastructure_id: str = None,
        primary_network_detail: str = None,
        primary_network_id: str = None,
        primary_network_name: str = None,
        secondary_infrastructure_id: str = None,
        secondary_network_detail: str = None,
        secondary_network_id: str = None,
        secondary_network_name: str = None,
        site_pair_id: str = None,
        site_scope_type: str = None,
        status: str = None,
        zone_mapping_id: str = None,
    ):
        # The creation time in ISO 8601 format.
        self.create_time = create_time
        # The error code returned when the mapping is inconsistent, in the format of an i18n error code key. This field is not returned by the current query operation.
        self.error_code = error_code
        # The parameters attached to the error code, in JSON string format, used to fill placeholders in the error message. This field is not returned by the current query operation.
        self.error_params = error_params
        # The network mapping ID.
        self.network_mapping_id = network_mapping_id
        # The infrastructure ID of the primary site. Used for non-cloud disaster recovery.
        self.primary_infrastructure_id = primary_infrastructure_id
        # The vSwitch details of the primary site.
        self.primary_network_detail = primary_network_detail
        # The vSwitch ID of the primary site.
        self.primary_network_id = primary_network_id
        # The vSwitch name of the primary site.
        self.primary_network_name = primary_network_name
        # The infrastructure ID of the secondary site. Used for non-cloud disaster recovery.
        self.secondary_infrastructure_id = secondary_infrastructure_id
        # The vSwitch details of the secondary site.
        self.secondary_network_detail = secondary_network_detail
        # The vSwitch ID of the secondary site.
        self.secondary_network_id = secondary_network_id
        # The vSwitch name of the secondary site.
        self.secondary_network_name = secondary_network_name
        # The site pair ID.
        self.site_pair_id = site_pair_id
        # The resource mapping type. Valid values:
        # - DR: Production to disaster recovery.
        # - DRILL: Production to drill.
        self.site_scope_type = site_scope_type
        # The mapping consistency status. Valid values:
        # - compliant: Consistent.
        # - notcompliant: Inconsistent.
        # - creating: Creating.
        self.status = status
        # The associated zone mapping ID.
        self.zone_mapping_id = zone_mapping_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_params is not None:
            result['ErrorParams'] = self.error_params

        if self.network_mapping_id is not None:
            result['NetworkMappingId'] = self.network_mapping_id

        if self.primary_infrastructure_id is not None:
            result['PrimaryInfrastructureId'] = self.primary_infrastructure_id

        if self.primary_network_detail is not None:
            result['PrimaryNetworkDetail'] = self.primary_network_detail

        if self.primary_network_id is not None:
            result['PrimaryNetworkId'] = self.primary_network_id

        if self.primary_network_name is not None:
            result['PrimaryNetworkName'] = self.primary_network_name

        if self.secondary_infrastructure_id is not None:
            result['SecondaryInfrastructureId'] = self.secondary_infrastructure_id

        if self.secondary_network_detail is not None:
            result['SecondaryNetworkDetail'] = self.secondary_network_detail

        if self.secondary_network_id is not None:
            result['SecondaryNetworkId'] = self.secondary_network_id

        if self.secondary_network_name is not None:
            result['SecondaryNetworkName'] = self.secondary_network_name

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.site_scope_type is not None:
            result['SiteScopeType'] = self.site_scope_type

        if self.status is not None:
            result['Status'] = self.status

        if self.zone_mapping_id is not None:
            result['ZoneMappingId'] = self.zone_mapping_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorParams') is not None:
            self.error_params = m.get('ErrorParams')

        if m.get('NetworkMappingId') is not None:
            self.network_mapping_id = m.get('NetworkMappingId')

        if m.get('PrimaryInfrastructureId') is not None:
            self.primary_infrastructure_id = m.get('PrimaryInfrastructureId')

        if m.get('PrimaryNetworkDetail') is not None:
            self.primary_network_detail = m.get('PrimaryNetworkDetail')

        if m.get('PrimaryNetworkId') is not None:
            self.primary_network_id = m.get('PrimaryNetworkId')

        if m.get('PrimaryNetworkName') is not None:
            self.primary_network_name = m.get('PrimaryNetworkName')

        if m.get('SecondaryInfrastructureId') is not None:
            self.secondary_infrastructure_id = m.get('SecondaryInfrastructureId')

        if m.get('SecondaryNetworkDetail') is not None:
            self.secondary_network_detail = m.get('SecondaryNetworkDetail')

        if m.get('SecondaryNetworkId') is not None:
            self.secondary_network_id = m.get('SecondaryNetworkId')

        if m.get('SecondaryNetworkName') is not None:
            self.secondary_network_name = m.get('SecondaryNetworkName')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('SiteScopeType') is not None:
            self.site_scope_type = m.get('SiteScopeType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('ZoneMappingId') is not None:
            self.zone_mapping_id = m.get('ZoneMappingId')

        return self

