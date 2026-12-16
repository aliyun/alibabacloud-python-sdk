# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aligenieoauth2_1_0 import models as main_models
from darabonba.model import DaraModel

class QueryDeviceListResponseBody(DaraModel):
    def __init__(
        self,
        device_list: List[main_models.QueryDeviceListResponseBodyDeviceList] = None,
        encode_key: str = None,
        encode_type: str = None,
        request_id: str = None,
    ):
        # Device List
        self.device_list = device_list
        # Entity key
        self.encode_key = encode_key
        # Entity Type
        self.encode_type = encode_type
        # Request ID
        self.request_id = request_id

    def validate(self):
        if self.device_list:
            for v1 in self.device_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DeviceList'] = []
        if self.device_list is not None:
            for k1 in self.device_list:
                result['DeviceList'].append(k1.to_map() if k1 else None)

        if self.encode_key is not None:
            result['EncodeKey'] = self.encode_key

        if self.encode_type is not None:
            result['EncodeType'] = self.encode_type

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.device_list = []
        if m.get('DeviceList') is not None:
            for k1 in m.get('DeviceList'):
                temp_model = main_models.QueryDeviceListResponseBodyDeviceList()
                self.device_list.append(temp_model.from_map(k1))

        if m.get('EncodeKey') is not None:
            self.encode_key = m.get('EncodeKey')

        if m.get('EncodeType') is not None:
            self.encode_type = m.get('EncodeType')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class QueryDeviceListResponseBodyDeviceList(DaraModel):
    def __init__(
        self,
        device_icon_url: str = None,
        device_name: str = None,
        device_open_id: str = None,
        device_union_ids: List[main_models.QueryDeviceListResponseBodyDeviceListDeviceUnionIds] = None,
        model: str = None,
        online: str = None,
    ):
        # Device image URL
        self.device_icon_url = device_icon_url
        # Device name
        self.device_name = device_name
        # UUID
        self.device_open_id = device_open_id
        # List of device UnionId information
        self.device_union_ids = device_union_ids
        self.model = model
        # Status: 1 for online, 0 for offline
        self.online = online

    def validate(self):
        if self.device_union_ids:
            for v1 in self.device_union_ids:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.device_icon_url is not None:
            result['DeviceIconUrl'] = self.device_icon_url

        if self.device_name is not None:
            result['DeviceName'] = self.device_name

        if self.device_open_id is not None:
            result['DeviceOpenId'] = self.device_open_id

        result['DeviceUnionIds'] = []
        if self.device_union_ids is not None:
            for k1 in self.device_union_ids:
                result['DeviceUnionIds'].append(k1.to_map() if k1 else None)

        if self.model is not None:
            result['Model'] = self.model

        if self.online is not None:
            result['Online'] = self.online

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DeviceIconUrl') is not None:
            self.device_icon_url = m.get('DeviceIconUrl')

        if m.get('DeviceName') is not None:
            self.device_name = m.get('DeviceName')

        if m.get('DeviceOpenId') is not None:
            self.device_open_id = m.get('DeviceOpenId')

        self.device_union_ids = []
        if m.get('DeviceUnionIds') is not None:
            for k1 in m.get('DeviceUnionIds'):
                temp_model = main_models.QueryDeviceListResponseBodyDeviceListDeviceUnionIds()
                self.device_union_ids.append(temp_model.from_map(k1))

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Online') is not None:
            self.online = m.get('Online')

        return self

class QueryDeviceListResponseBodyDeviceListDeviceUnionIds(DaraModel):
    def __init__(
        self,
        organization_id: str = None,
        union_id: str = None,
    ):
        # Organization ID
        self.organization_id = organization_id
        # UnionId
        self.union_id = union_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.organization_id is not None:
            result['OrganizationId'] = self.organization_id

        if self.union_id is not None:
            result['UnionId'] = self.union_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OrganizationId') is not None:
            self.organization_id = m.get('OrganizationId')

        if m.get('UnionId') is not None:
            self.union_id = m.get('UnionId')

        return self

