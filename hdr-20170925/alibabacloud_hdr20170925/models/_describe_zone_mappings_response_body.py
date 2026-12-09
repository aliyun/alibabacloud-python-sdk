# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeZoneMappingsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
        zone_mappings: main_models.DescribeZoneMappingsResponseBodyZoneMappings = None,
    ):
        # The return code. The value is 200 for a successful call, or a numeric string corresponding to the error code for a failed call.
        self.code = code
        # The return message. The value is successful for a successful call, or the error description for a failed call.
        self.message = message
        # The request ID. The ID is generated and passed through by the POP gateway for troubleshooting.
        self.request_id = request_id
        # Indicates whether the call is successful. If the value is false, the gateway maps the response to an API error based on the Code and Message values.
        self.success = success
        # The zone mappings.
        self.zone_mappings = zone_mappings

    def validate(self):
        if self.zone_mappings:
            self.zone_mappings.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.zone_mappings is not None:
            result['ZoneMappings'] = self.zone_mappings.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('ZoneMappings') is not None:
            temp_model = main_models.DescribeZoneMappingsResponseBodyZoneMappings()
            self.zone_mappings = temp_model.from_map(m.get('ZoneMappings'))

        return self

class DescribeZoneMappingsResponseBodyZoneMappings(DaraModel):
    def __init__(
        self,
        zone_mapping: List[main_models.DescribeZoneMappingsResponseBodyZoneMappingsZoneMapping] = None,
    ):
        # The list of zone mappings.
        self.zone_mapping = zone_mapping

    def validate(self):
        if self.zone_mapping:
            for v1 in self.zone_mapping:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ZoneMapping'] = []
        if self.zone_mapping is not None:
            for k1 in self.zone_mapping:
                result['ZoneMapping'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.zone_mapping = []
        if m.get('ZoneMapping') is not None:
            for k1 in m.get('ZoneMapping'):
                temp_model = main_models.DescribeZoneMappingsResponseBodyZoneMappingsZoneMapping()
                self.zone_mapping.append(temp_model.from_map(k1))

        return self

class DescribeZoneMappingsResponseBodyZoneMappingsZoneMapping(DaraModel):
    def __init__(
        self,
        create_time: str = None,
        primary_infrastructure_id: str = None,
        primary_region_id: str = None,
        primary_zone_id: str = None,
        primary_zone_name: str = None,
        secondary_infrastructure_id: str = None,
        secondary_region_id: str = None,
        secondary_zone_id: str = None,
        secondary_zone_name: str = None,
        site_pair_id: str = None,
        will_create: bool = None,
        zone_mapping_id: str = None,
    ):
        # The creation time in ISO 8601 format.
        self.create_time = create_time
        # The ID of the infrastructure at the production site. Used for non-cloud disaster recovery.
        self.primary_infrastructure_id = primary_infrastructure_id
        # The region of the production site.
        self.primary_region_id = primary_region_id
        # The zone ID of the production site.
        self.primary_zone_id = primary_zone_id
        # The zone name of the production site.
        self.primary_zone_name = primary_zone_name
        # The ID of the infrastructure at the disaster recovery site. Used for non-cloud disaster recovery.
        self.secondary_infrastructure_id = secondary_infrastructure_id
        # The region of the disaster recovery site.
        self.secondary_region_id = secondary_region_id
        # The zone ID of the disaster recovery site.
        self.secondary_zone_id = secondary_zone_id
        # The zone name of the disaster recovery site.
        self.secondary_zone_name = secondary_zone_name
        # The ID of the site pair.
        self.site_pair_id = site_pair_id
        # An unused reserved field. The value is always false.
        self.will_create = will_create
        # The ID of the zone mapping.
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

        if self.primary_infrastructure_id is not None:
            result['PrimaryInfrastructureId'] = self.primary_infrastructure_id

        if self.primary_region_id is not None:
            result['PrimaryRegionId'] = self.primary_region_id

        if self.primary_zone_id is not None:
            result['PrimaryZoneId'] = self.primary_zone_id

        if self.primary_zone_name is not None:
            result['PrimaryZoneName'] = self.primary_zone_name

        if self.secondary_infrastructure_id is not None:
            result['SecondaryInfrastructureId'] = self.secondary_infrastructure_id

        if self.secondary_region_id is not None:
            result['SecondaryRegionId'] = self.secondary_region_id

        if self.secondary_zone_id is not None:
            result['SecondaryZoneId'] = self.secondary_zone_id

        if self.secondary_zone_name is not None:
            result['SecondaryZoneName'] = self.secondary_zone_name

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.will_create is not None:
            result['WillCreate'] = self.will_create

        if self.zone_mapping_id is not None:
            result['ZoneMappingId'] = self.zone_mapping_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('PrimaryInfrastructureId') is not None:
            self.primary_infrastructure_id = m.get('PrimaryInfrastructureId')

        if m.get('PrimaryRegionId') is not None:
            self.primary_region_id = m.get('PrimaryRegionId')

        if m.get('PrimaryZoneId') is not None:
            self.primary_zone_id = m.get('PrimaryZoneId')

        if m.get('PrimaryZoneName') is not None:
            self.primary_zone_name = m.get('PrimaryZoneName')

        if m.get('SecondaryInfrastructureId') is not None:
            self.secondary_infrastructure_id = m.get('SecondaryInfrastructureId')

        if m.get('SecondaryRegionId') is not None:
            self.secondary_region_id = m.get('SecondaryRegionId')

        if m.get('SecondaryZoneId') is not None:
            self.secondary_zone_id = m.get('SecondaryZoneId')

        if m.get('SecondaryZoneName') is not None:
            self.secondary_zone_name = m.get('SecondaryZoneName')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('WillCreate') is not None:
            self.will_create = m.get('WillCreate')

        if m.get('ZoneMappingId') is not None:
            self.zone_mapping_id = m.get('ZoneMappingId')

        return self

