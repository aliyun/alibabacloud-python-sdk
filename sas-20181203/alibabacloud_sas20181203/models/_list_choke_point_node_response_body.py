# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ListChokePointNodeResponseBody(DaraModel):
    def __init__(
        self,
        choke_point_node_list: List[main_models.ListChokePointNodeResponseBodyChokePointNodeList] = None,
        page_info: main_models.ListChokePointNodeResponseBodyPageInfo = None,
        request_id: str = None,
    ):
        # The list of choke points.
        self.choke_point_node_list = choke_point_node_list
        # The pagination information.
        self.page_info = page_info
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.choke_point_node_list:
            for v1 in self.choke_point_node_list:
                 if v1:
                    v1.validate()
        if self.page_info:
            self.page_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ChokePointNodeList'] = []
        if self.choke_point_node_list is not None:
            for k1 in self.choke_point_node_list:
                result['ChokePointNodeList'].append(k1.to_map() if k1 else None)

        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.choke_point_node_list = []
        if m.get('ChokePointNodeList') is not None:
            for k1 in m.get('ChokePointNodeList'):
                temp_model = main_models.ListChokePointNodeResponseBodyChokePointNodeList()
                self.choke_point_node_list.append(temp_model.from_map(k1))

        if m.get('PageInfo') is not None:
            temp_model = main_models.ListChokePointNodeResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListChokePointNodeResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of entries on the current page.
        self.count = count
        # The current page number.
        self.current_page = current_page
        # The number of entries returned per page.
        self.page_size = page_size
        # The total number of entries.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListChokePointNodeResponseBodyChokePointNodeList(DaraModel):
    def __init__(
        self,
        node_detail: str = None,
        node_name: str = None,
        node_type: str = None,
        node_uuid: str = None,
        sensitive_asset_count: int = None,
        through_path_count: int = None,
    ):
        # The details of the node. The value is a JSON string, and the content varies based on the node type.
        self.node_detail = node_detail
        # The name of the node.
        self.node_name = node_name
        # The node type. Valid values: role, user_group, access_key, host, bucket, mag, and credential. The actual values are subject to the server configuration.
        self.node_type = node_type
        # The UUID of the choke point.
        self.node_uuid = node_uuid
        # The number of sensitive assets associated with the node.
        self.sensitive_asset_count = sensitive_asset_count
        # The number of attack paths that pass through the node.
        self.through_path_count = through_path_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.node_detail is not None:
            result['NodeDetail'] = self.node_detail

        if self.node_name is not None:
            result['NodeName'] = self.node_name

        if self.node_type is not None:
            result['NodeType'] = self.node_type

        if self.node_uuid is not None:
            result['NodeUuid'] = self.node_uuid

        if self.sensitive_asset_count is not None:
            result['SensitiveAssetCount'] = self.sensitive_asset_count

        if self.through_path_count is not None:
            result['ThroughPathCount'] = self.through_path_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NodeDetail') is not None:
            self.node_detail = m.get('NodeDetail')

        if m.get('NodeName') is not None:
            self.node_name = m.get('NodeName')

        if m.get('NodeType') is not None:
            self.node_type = m.get('NodeType')

        if m.get('NodeUuid') is not None:
            self.node_uuid = m.get('NodeUuid')

        if m.get('SensitiveAssetCount') is not None:
            self.sensitive_asset_count = m.get('SensitiveAssetCount')

        if m.get('ThroughPathCount') is not None:
            self.through_path_count = m.get('ThroughPathCount')

        return self

