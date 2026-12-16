# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_vpc20160428 import models as main_models
from darabonba.model import DaraModel

class DescribePhysicalConnectionsResponseBody(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        physical_connection_set: main_models.DescribePhysicalConnectionsResponseBodyPhysicalConnectionSet = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The page number. Default value: **1**.
        self.page_number = page_number
        # The number of entries returned per page during paging for a paged query. Default value: **10**. Valid values: **1** to **50**.
        self.page_size = page_size
        self.physical_connection_set = physical_connection_set
        # The request ID.
        self.request_id = request_id
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        if self.physical_connection_set:
            self.physical_connection_set.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.physical_connection_set is not None:
            result['PhysicalConnectionSet'] = self.physical_connection_set.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('PhysicalConnectionSet') is not None:
            temp_model = main_models.DescribePhysicalConnectionsResponseBodyPhysicalConnectionSet()
            self.physical_connection_set = temp_model.from_map(m.get('PhysicalConnectionSet'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribePhysicalConnectionsResponseBodyPhysicalConnectionSet(DaraModel):
    def __init__(
        self,
        physical_connection_type: List[main_models.DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionType] = None,
    ):
        self.physical_connection_type = physical_connection_type

    def validate(self):
        if self.physical_connection_type:
            for v1 in self.physical_connection_type:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['PhysicalConnectionType'] = []
        if self.physical_connection_type is not None:
            for k1 in self.physical_connection_type:
                result['PhysicalConnectionType'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.physical_connection_type = []
        if m.get('PhysicalConnectionType') is not None:
            for k1 in m.get('PhysicalConnectionType'):
                temp_model = main_models.DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionType()
                self.physical_connection_type.append(temp_model.from_map(k1))

        return self

class DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionType(DaraModel):
    def __init__(
        self,
        access_point_id: str = None,
        access_point_type: str = None,
        ad_detail_location: str = None,
        ad_location: str = None,
        bandwidth: int = None,
        business_status: str = None,
        charge_type: str = None,
        circuit_code: str = None,
        creation_time: str = None,
        description: str = None,
        device_features_selected: str = None,
        down_delay_time: int = None,
        enabled_time: str = None,
        end_time: str = None,
        expect_spec: str = None,
        has_reservation_data: str = None,
        line_operator: str = None,
        loa_status: str = None,
        macsec_keys: main_models.DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionTypeMacsecKeys = None,
        name: str = None,
        optical_module_model: str = None,
        order_mode: str = None,
        parent_physical_connection_ali_uid: int = None,
        parent_physical_connection_id: str = None,
        peer_location: str = None,
        physical_connection_id: str = None,
        port_number: str = None,
        port_type: str = None,
        product_type: str = None,
        qos_id: str = None,
        redundant_physical_connection_id: str = None,
        reservation_active_time: str = None,
        reservation_internet_charge_type: str = None,
        reservation_order_type: str = None,
        resource_group_id: str = None,
        spec: str = None,
        status: str = None,
        tags: main_models.DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionTypeTags = None,
        type: str = None,
        virtual_physical_connection_count: int = None,
        vlan_id: str = None,
        vpconn_status: str = None,
    ):
        self.access_point_id = access_point_id
        self.access_point_type = access_point_type
        self.ad_detail_location = ad_detail_location
        self.ad_location = ad_location
        self.bandwidth = bandwidth
        self.business_status = business_status
        self.charge_type = charge_type
        self.circuit_code = circuit_code
        self.creation_time = creation_time
        self.description = description
        self.device_features_selected = device_features_selected
        self.down_delay_time = down_delay_time
        self.enabled_time = enabled_time
        self.end_time = end_time
        self.expect_spec = expect_spec
        self.has_reservation_data = has_reservation_data
        self.line_operator = line_operator
        self.loa_status = loa_status
        self.macsec_keys = macsec_keys
        self.name = name
        self.optical_module_model = optical_module_model
        self.order_mode = order_mode
        self.parent_physical_connection_ali_uid = parent_physical_connection_ali_uid
        self.parent_physical_connection_id = parent_physical_connection_id
        self.peer_location = peer_location
        self.physical_connection_id = physical_connection_id
        self.port_number = port_number
        self.port_type = port_type
        self.product_type = product_type
        self.qos_id = qos_id
        self.redundant_physical_connection_id = redundant_physical_connection_id
        self.reservation_active_time = reservation_active_time
        self.reservation_internet_charge_type = reservation_internet_charge_type
        self.reservation_order_type = reservation_order_type
        self.resource_group_id = resource_group_id
        self.spec = spec
        self.status = status
        self.tags = tags
        self.type = type
        self.virtual_physical_connection_count = virtual_physical_connection_count
        self.vlan_id = vlan_id
        self.vpconn_status = vpconn_status

    def validate(self):
        if self.macsec_keys:
            self.macsec_keys.validate()
        if self.tags:
            self.tags.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_point_id is not None:
            result['AccessPointId'] = self.access_point_id

        if self.access_point_type is not None:
            result['AccessPointType'] = self.access_point_type

        if self.ad_detail_location is not None:
            result['AdDetailLocation'] = self.ad_detail_location

        if self.ad_location is not None:
            result['AdLocation'] = self.ad_location

        if self.bandwidth is not None:
            result['Bandwidth'] = self.bandwidth

        if self.business_status is not None:
            result['BusinessStatus'] = self.business_status

        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        if self.circuit_code is not None:
            result['CircuitCode'] = self.circuit_code

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.description is not None:
            result['Description'] = self.description

        if self.device_features_selected is not None:
            result['DeviceFeaturesSelected'] = self.device_features_selected

        if self.down_delay_time is not None:
            result['DownDelayTime'] = self.down_delay_time

        if self.enabled_time is not None:
            result['EnabledTime'] = self.enabled_time

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.expect_spec is not None:
            result['ExpectSpec'] = self.expect_spec

        if self.has_reservation_data is not None:
            result['HasReservationData'] = self.has_reservation_data

        if self.line_operator is not None:
            result['LineOperator'] = self.line_operator

        if self.loa_status is not None:
            result['LoaStatus'] = self.loa_status

        if self.macsec_keys is not None:
            result['MacsecKeys'] = self.macsec_keys.to_map()

        if self.name is not None:
            result['Name'] = self.name

        if self.optical_module_model is not None:
            result['OpticalModuleModel'] = self.optical_module_model

        if self.order_mode is not None:
            result['OrderMode'] = self.order_mode

        if self.parent_physical_connection_ali_uid is not None:
            result['ParentPhysicalConnectionAliUid'] = self.parent_physical_connection_ali_uid

        if self.parent_physical_connection_id is not None:
            result['ParentPhysicalConnectionId'] = self.parent_physical_connection_id

        if self.peer_location is not None:
            result['PeerLocation'] = self.peer_location

        if self.physical_connection_id is not None:
            result['PhysicalConnectionId'] = self.physical_connection_id

        if self.port_number is not None:
            result['PortNumber'] = self.port_number

        if self.port_type is not None:
            result['PortType'] = self.port_type

        if self.product_type is not None:
            result['ProductType'] = self.product_type

        if self.qos_id is not None:
            result['QosId'] = self.qos_id

        if self.redundant_physical_connection_id is not None:
            result['RedundantPhysicalConnectionId'] = self.redundant_physical_connection_id

        if self.reservation_active_time is not None:
            result['ReservationActiveTime'] = self.reservation_active_time

        if self.reservation_internet_charge_type is not None:
            result['ReservationInternetChargeType'] = self.reservation_internet_charge_type

        if self.reservation_order_type is not None:
            result['ReservationOrderType'] = self.reservation_order_type

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.spec is not None:
            result['Spec'] = self.spec

        if self.status is not None:
            result['Status'] = self.status

        if self.tags is not None:
            result['Tags'] = self.tags.to_map()

        if self.type is not None:
            result['Type'] = self.type

        if self.virtual_physical_connection_count is not None:
            result['VirtualPhysicalConnectionCount'] = self.virtual_physical_connection_count

        if self.vlan_id is not None:
            result['VlanId'] = self.vlan_id

        if self.vpconn_status is not None:
            result['VpconnStatus'] = self.vpconn_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessPointId') is not None:
            self.access_point_id = m.get('AccessPointId')

        if m.get('AccessPointType') is not None:
            self.access_point_type = m.get('AccessPointType')

        if m.get('AdDetailLocation') is not None:
            self.ad_detail_location = m.get('AdDetailLocation')

        if m.get('AdLocation') is not None:
            self.ad_location = m.get('AdLocation')

        if m.get('Bandwidth') is not None:
            self.bandwidth = m.get('Bandwidth')

        if m.get('BusinessStatus') is not None:
            self.business_status = m.get('BusinessStatus')

        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        if m.get('CircuitCode') is not None:
            self.circuit_code = m.get('CircuitCode')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('DeviceFeaturesSelected') is not None:
            self.device_features_selected = m.get('DeviceFeaturesSelected')

        if m.get('DownDelayTime') is not None:
            self.down_delay_time = m.get('DownDelayTime')

        if m.get('EnabledTime') is not None:
            self.enabled_time = m.get('EnabledTime')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('ExpectSpec') is not None:
            self.expect_spec = m.get('ExpectSpec')

        if m.get('HasReservationData') is not None:
            self.has_reservation_data = m.get('HasReservationData')

        if m.get('LineOperator') is not None:
            self.line_operator = m.get('LineOperator')

        if m.get('LoaStatus') is not None:
            self.loa_status = m.get('LoaStatus')

        if m.get('MacsecKeys') is not None:
            temp_model = main_models.DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionTypeMacsecKeys()
            self.macsec_keys = temp_model.from_map(m.get('MacsecKeys'))

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OpticalModuleModel') is not None:
            self.optical_module_model = m.get('OpticalModuleModel')

        if m.get('OrderMode') is not None:
            self.order_mode = m.get('OrderMode')

        if m.get('ParentPhysicalConnectionAliUid') is not None:
            self.parent_physical_connection_ali_uid = m.get('ParentPhysicalConnectionAliUid')

        if m.get('ParentPhysicalConnectionId') is not None:
            self.parent_physical_connection_id = m.get('ParentPhysicalConnectionId')

        if m.get('PeerLocation') is not None:
            self.peer_location = m.get('PeerLocation')

        if m.get('PhysicalConnectionId') is not None:
            self.physical_connection_id = m.get('PhysicalConnectionId')

        if m.get('PortNumber') is not None:
            self.port_number = m.get('PortNumber')

        if m.get('PortType') is not None:
            self.port_type = m.get('PortType')

        if m.get('ProductType') is not None:
            self.product_type = m.get('ProductType')

        if m.get('QosId') is not None:
            self.qos_id = m.get('QosId')

        if m.get('RedundantPhysicalConnectionId') is not None:
            self.redundant_physical_connection_id = m.get('RedundantPhysicalConnectionId')

        if m.get('ReservationActiveTime') is not None:
            self.reservation_active_time = m.get('ReservationActiveTime')

        if m.get('ReservationInternetChargeType') is not None:
            self.reservation_internet_charge_type = m.get('ReservationInternetChargeType')

        if m.get('ReservationOrderType') is not None:
            self.reservation_order_type = m.get('ReservationOrderType')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Spec') is not None:
            self.spec = m.get('Spec')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Tags') is not None:
            temp_model = main_models.DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionTypeTags()
            self.tags = temp_model.from_map(m.get('Tags'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('VirtualPhysicalConnectionCount') is not None:
            self.virtual_physical_connection_count = m.get('VirtualPhysicalConnectionCount')

        if m.get('VlanId') is not None:
            self.vlan_id = m.get('VlanId')

        if m.get('VpconnStatus') is not None:
            self.vpconn_status = m.get('VpconnStatus')

        return self

class DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionTypeTags(DaraModel):
    def __init__(
        self,
        tags: List[main_models.DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionTypeTagsTags] = None,
    ):
        self.tags = tags

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['tags'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.tags = []
        if m.get('tags') is not None:
            for k1 in m.get('tags'):
                temp_model = main_models.DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionTypeTagsTags()
                self.tags.append(temp_model.from_map(k1))

        return self

class DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionTypeTagsTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        self.key = key
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionTypeMacsecKeys(DaraModel):
    def __init__(
        self,
        macsec_key: List[main_models.DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionTypeMacsecKeysMacsecKey] = None,
    ):
        self.macsec_key = macsec_key

    def validate(self):
        if self.macsec_key:
            for v1 in self.macsec_key:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['MacsecKey'] = []
        if self.macsec_key is not None:
            for k1 in self.macsec_key:
                result['MacsecKey'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.macsec_key = []
        if m.get('MacsecKey') is not None:
            for k1 in m.get('MacsecKey'):
                temp_model = main_models.DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionTypeMacsecKeysMacsecKey()
                self.macsec_key.append(temp_model.from_map(k1))

        return self

class DescribePhysicalConnectionsResponseBodyPhysicalConnectionSetPhysicalConnectionTypeMacsecKeysMacsecKey(DaraModel):
    def __init__(
        self,
        cak: str = None,
        cipher_suite: str = None,
        ckn: str = None,
        start_on: str = None,
        status: str = None,
    ):
        self.cak = cak
        self.cipher_suite = cipher_suite
        self.ckn = ckn
        self.start_on = start_on
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cak is not None:
            result['Cak'] = self.cak

        if self.cipher_suite is not None:
            result['CipherSuite'] = self.cipher_suite

        if self.ckn is not None:
            result['Ckn'] = self.ckn

        if self.start_on is not None:
            result['StartOn'] = self.start_on

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cak') is not None:
            self.cak = m.get('Cak')

        if m.get('CipherSuite') is not None:
            self.cipher_suite = m.get('CipherSuite')

        if m.get('Ckn') is not None:
            self.ckn = m.get('Ckn')

        if m.get('StartOn') is not None:
            self.start_on = m.get('StartOn')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

