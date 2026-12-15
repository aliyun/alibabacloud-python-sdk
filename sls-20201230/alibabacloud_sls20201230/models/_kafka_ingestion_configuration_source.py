# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class KafkaIngestionConfigurationSource(DaraModel):
    def __init__(
        self,
        bootstrap_servers: str = None,
        communication: str = None,
        consumer_group: str = None,
        default_time_source: str = None,
        enable_sls_context: bool = None,
        enable_vpc_nat: bool = None,
        encoding: str = None,
        format: Dict[str, Any] = None,
        from_position: str = None,
        name_resolutions: str = None,
        parse_array: bool = None,
        processor_id: str = None,
        security_groups: str = None,
        time_field: str = None,
        time_format: str = None,
        time_pattern: str = None,
        time_zone: str = None,
        topics: str = None,
        value_type: str = None,
        vpc_id: str = None,
        vswitch_id: str = None,
    ):
        # The bootstrap servers.
        # 
        # This parameter is required.
        self.bootstrap_servers = bootstrap_servers
        # The communication protocol.
        self.communication = communication
        # The consumer group.
        self.consumer_group = consumer_group
        # The default time source.
        self.default_time_source = default_time_source
        # Specifies whether to enable the log context.
        self.enable_sls_context = enable_sls_context
        # Specifies whether to use VPC NAT.
        self.enable_vpc_nat = enable_vpc_nat
        # The encoding format.
        # 
        # This parameter is required.
        self.encoding = encoding
        # The format.
        self.format = format
        # The start position.
        # 
        # This parameter is required.
        self.from_position = from_position
        # The private domain resolution.
        self.name_resolutions = name_resolutions
        # Specifies whether to parse array elements.
        # 
        # This parameter is required.
        self.parse_array = parse_array
        # The write processor ID.
        self.processor_id = processor_id
        # The security groups.
        self.security_groups = security_groups
        # The time field.
        self.time_field = time_field
        # The time field format.
        self.time_format = time_format
        # The regular expression for time extraction.
        self.time_pattern = time_pattern
        # The time zone.
        self.time_zone = time_zone
        # The topic list.
        # 
        # This parameter is required.
        self.topics = topics
        # The data format.
        # 
        # This parameter is required.
        self.value_type = value_type
        # vpcId
        self.vpc_id = vpc_id
        # Vswitch Id
        self.vswitch_id = vswitch_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bootstrap_servers is not None:
            result['bootstrapServers'] = self.bootstrap_servers

        if self.communication is not None:
            result['communication'] = self.communication

        if self.consumer_group is not None:
            result['consumerGroup'] = self.consumer_group

        if self.default_time_source is not None:
            result['defaultTimeSource'] = self.default_time_source

        if self.enable_sls_context is not None:
            result['enableSlsContext'] = self.enable_sls_context

        if self.enable_vpc_nat is not None:
            result['enableVpcNat'] = self.enable_vpc_nat

        if self.encoding is not None:
            result['encoding'] = self.encoding

        if self.format is not None:
            result['format'] = self.format

        if self.from_position is not None:
            result['fromPosition'] = self.from_position

        if self.name_resolutions is not None:
            result['nameResolutions'] = self.name_resolutions

        if self.parse_array is not None:
            result['parseArray'] = self.parse_array

        if self.processor_id is not None:
            result['processorId'] = self.processor_id

        if self.security_groups is not None:
            result['securityGroups'] = self.security_groups

        if self.time_field is not None:
            result['timeField'] = self.time_field

        if self.time_format is not None:
            result['timeFormat'] = self.time_format

        if self.time_pattern is not None:
            result['timePattern'] = self.time_pattern

        if self.time_zone is not None:
            result['timeZone'] = self.time_zone

        if self.topics is not None:
            result['topics'] = self.topics

        if self.value_type is not None:
            result['valueType'] = self.value_type

        if self.vpc_id is not None:
            result['vpcId'] = self.vpc_id

        if self.vswitch_id is not None:
            result['vswitchId'] = self.vswitch_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bootstrapServers') is not None:
            self.bootstrap_servers = m.get('bootstrapServers')

        if m.get('communication') is not None:
            self.communication = m.get('communication')

        if m.get('consumerGroup') is not None:
            self.consumer_group = m.get('consumerGroup')

        if m.get('defaultTimeSource') is not None:
            self.default_time_source = m.get('defaultTimeSource')

        if m.get('enableSlsContext') is not None:
            self.enable_sls_context = m.get('enableSlsContext')

        if m.get('enableVpcNat') is not None:
            self.enable_vpc_nat = m.get('enableVpcNat')

        if m.get('encoding') is not None:
            self.encoding = m.get('encoding')

        if m.get('format') is not None:
            self.format = m.get('format')

        if m.get('fromPosition') is not None:
            self.from_position = m.get('fromPosition')

        if m.get('nameResolutions') is not None:
            self.name_resolutions = m.get('nameResolutions')

        if m.get('parseArray') is not None:
            self.parse_array = m.get('parseArray')

        if m.get('processorId') is not None:
            self.processor_id = m.get('processorId')

        if m.get('securityGroups') is not None:
            self.security_groups = m.get('securityGroups')

        if m.get('timeField') is not None:
            self.time_field = m.get('timeField')

        if m.get('timeFormat') is not None:
            self.time_format = m.get('timeFormat')

        if m.get('timePattern') is not None:
            self.time_pattern = m.get('timePattern')

        if m.get('timeZone') is not None:
            self.time_zone = m.get('timeZone')

        if m.get('topics') is not None:
            self.topics = m.get('topics')

        if m.get('valueType') is not None:
            self.value_type = m.get('valueType')

        if m.get('vpcId') is not None:
            self.vpc_id = m.get('vpcId')

        if m.get('vswitchId') is not None:
            self.vswitch_id = m.get('vswitchId')

        return self

