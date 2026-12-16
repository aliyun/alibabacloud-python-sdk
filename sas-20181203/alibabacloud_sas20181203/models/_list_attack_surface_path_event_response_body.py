# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ListAttackSurfacePathEventResponseBody(DaraModel):
    def __init__(
        self,
        attack_surface_path_event_list: List[main_models.ListAttackSurfacePathEventResponseBodyAttackSurfacePathEventList] = None,
        page_info: main_models.ListAttackSurfacePathEventResponseBodyPageInfo = None,
        request_id: str = None,
    ):
        # The list of attack surface path events. Each item corresponds to an attack path that ends at the specified asset.
        self.attack_surface_path_event_list = attack_surface_path_event_list
        # The pagination information.
        self.page_info = page_info
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.attack_surface_path_event_list:
            for v1 in self.attack_surface_path_event_list:
                 if v1:
                    v1.validate()
        if self.page_info:
            self.page_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AttackSurfacePathEventList'] = []
        if self.attack_surface_path_event_list is not None:
            for k1 in self.attack_surface_path_event_list:
                result['AttackSurfacePathEventList'].append(k1.to_map() if k1 else None)

        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.attack_surface_path_event_list = []
        if m.get('AttackSurfacePathEventList') is not None:
            for k1 in m.get('AttackSurfacePathEventList'):
                temp_model = main_models.ListAttackSurfacePathEventResponseBodyAttackSurfacePathEventList()
                self.attack_surface_path_event_list.append(temp_model.from_map(k1))

        if m.get('PageInfo') is not None:
            temp_model = main_models.ListAttackSurfacePathEventResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListAttackSurfacePathEventResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of entries displayed on the current page during paging in a paged query.
        self.count = count
        # The page number of the current page displayed during paging in a paged query.
        self.current_page = current_page
        # The number of entries returned per page. Default value: 10.
        self.page_size = page_size
        # The total number of attack paths that end at the specified asset and meet the filter conditions.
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

class ListAttackSurfacePathEventResponseBodyAttackSurfacePathEventList(DaraModel):
    def __init__(
        self,
        event_id: int = None,
        last_time: int = None,
        path_length: int = None,
        path_name_desc: str = None,
        path_type: List[str] = None,
        path_type_desc: List[str] = None,
        risk_level: str = None,
        risk_node_count: int = None,
        security_score: float = None,
    ):
        # The ID of the path event.
        self.event_id = event_id
        # The time when the path was last discovered. The value is a UNIX timestamp in milliseconds.
        self.last_time = last_time
        # The length of the path, which is the number of nodes included in the path.
        self.path_length = path_length
        # The path name description. The readable text is returned in the language specified by Lang.
        self.path_name_desc = path_name_desc
        # The list of path type tags, which indicates the combination of attack techniques used in the path.
        self.path_type = path_type
        # The list of path type descriptions, which corresponds to PathType one by one. The readable text is returned in the language specified by Lang.
        self.path_type_desc = path_type_desc
        # The risk level of the path. Valid values:
        # - **high**: High risk. The score is not lower than the high-risk threshold, which is 80 by default.
        # - **medium**: Medium risk. The score is not lower than the medium-risk threshold, which is 50 by default.
        # - **low**: Low risk. The score is lower than the medium-risk threshold.
        # The thresholds are configurable on the server side.
        self.risk_level = risk_level
        # The total number of risks on the path, which is the sum of the number of risks at each node on the path.
        self.risk_node_count = risk_node_count
        # The security score of the path. A higher score indicates a higher risk. The score is calculated based on the weighted sum of the number of risk nodes, the number of sensitive assets, and the path length. The maximum score is 10, and the score is rounded to two decimal places. The weights are configurable on the server side. The risk level is determined by comparing this score with thresholds.
        self.security_score = security_score

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_id is not None:
            result['EventId'] = self.event_id

        if self.last_time is not None:
            result['LastTime'] = self.last_time

        if self.path_length is not None:
            result['PathLength'] = self.path_length

        if self.path_name_desc is not None:
            result['PathNameDesc'] = self.path_name_desc

        if self.path_type is not None:
            result['PathType'] = self.path_type

        if self.path_type_desc is not None:
            result['PathTypeDesc'] = self.path_type_desc

        if self.risk_level is not None:
            result['RiskLevel'] = self.risk_level

        if self.risk_node_count is not None:
            result['RiskNodeCount'] = self.risk_node_count

        if self.security_score is not None:
            result['SecurityScore'] = self.security_score

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EventId') is not None:
            self.event_id = m.get('EventId')

        if m.get('LastTime') is not None:
            self.last_time = m.get('LastTime')

        if m.get('PathLength') is not None:
            self.path_length = m.get('PathLength')

        if m.get('PathNameDesc') is not None:
            self.path_name_desc = m.get('PathNameDesc')

        if m.get('PathType') is not None:
            self.path_type = m.get('PathType')

        if m.get('PathTypeDesc') is not None:
            self.path_type_desc = m.get('PathTypeDesc')

        if m.get('RiskLevel') is not None:
            self.risk_level = m.get('RiskLevel')

        if m.get('RiskNodeCount') is not None:
            self.risk_node_count = m.get('RiskNodeCount')

        if m.get('SecurityScore') is not None:
            self.security_score = m.get('SecurityScore')

        return self

