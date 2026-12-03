# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ecd20200930 import models as main_models
from darabonba.model import DaraModel

class DescribeEndUserApplyCoordinateResponseBody(DaraModel):
    def __init__(
        self,
        desktop_apply_coordinate_models: List[main_models.DescribeEndUserApplyCoordinateResponseBodyDesktopApplyCoordinateModels] = None,
        desktop_group_apply_coordinate_models: List[main_models.DescribeEndUserApplyCoordinateResponseBodyDesktopGroupApplyCoordinateModels] = None,
        request_id: str = None,
    ):
        # The list of remote assistance requests from cloud desktop users.
        self.desktop_apply_coordinate_models = desktop_apply_coordinate_models
        # The list of remote assistance requests from desktop group users.
        self.desktop_group_apply_coordinate_models = desktop_group_apply_coordinate_models
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.desktop_apply_coordinate_models:
            for v1 in self.desktop_apply_coordinate_models:
                 if v1:
                    v1.validate()
        if self.desktop_group_apply_coordinate_models:
            for v1 in self.desktop_group_apply_coordinate_models:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['DesktopApplyCoordinateModels'] = []
        if self.desktop_apply_coordinate_models is not None:
            for k1 in self.desktop_apply_coordinate_models:
                result['DesktopApplyCoordinateModels'].append(k1.to_map() if k1 else None)

        result['DesktopGroupApplyCoordinateModels'] = []
        if self.desktop_group_apply_coordinate_models is not None:
            for k1 in self.desktop_group_apply_coordinate_models:
                result['DesktopGroupApplyCoordinateModels'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.desktop_apply_coordinate_models = []
        if m.get('DesktopApplyCoordinateModels') is not None:
            for k1 in m.get('DesktopApplyCoordinateModels'):
                temp_model = main_models.DescribeEndUserApplyCoordinateResponseBodyDesktopApplyCoordinateModels()
                self.desktop_apply_coordinate_models.append(temp_model.from_map(k1))

        self.desktop_group_apply_coordinate_models = []
        if m.get('DesktopGroupApplyCoordinateModels') is not None:
            for k1 in m.get('DesktopGroupApplyCoordinateModels'):
                temp_model = main_models.DescribeEndUserApplyCoordinateResponseBodyDesktopGroupApplyCoordinateModels()
                self.desktop_group_apply_coordinate_models.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeEndUserApplyCoordinateResponseBodyDesktopGroupApplyCoordinateModels(DaraModel):
    def __init__(
        self,
        apply_coordinate_time: int = None,
        desktop_id: str = None,
        end_user_id: str = None,
    ):
        # The time when the desktop group user requested administrator assistance.
        self.apply_coordinate_time = apply_coordinate_time
        # The cloud desktop ID.
        self.desktop_id = desktop_id
        # The ID of the end user.
        self.end_user_id = end_user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.apply_coordinate_time is not None:
            result['ApplyCoordinateTime'] = self.apply_coordinate_time

        if self.desktop_id is not None:
            result['DesktopId'] = self.desktop_id

        if self.end_user_id is not None:
            result['EndUserId'] = self.end_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplyCoordinateTime') is not None:
            self.apply_coordinate_time = m.get('ApplyCoordinateTime')

        if m.get('DesktopId') is not None:
            self.desktop_id = m.get('DesktopId')

        if m.get('EndUserId') is not None:
            self.end_user_id = m.get('EndUserId')

        return self

class DescribeEndUserApplyCoordinateResponseBodyDesktopApplyCoordinateModels(DaraModel):
    def __init__(
        self,
        apply_coordinate_time: int = None,
        desktop_id: str = None,
        end_user_id: str = None,
    ):
        # The time when the cloud desktop user requested administrator assistance.
        self.apply_coordinate_time = apply_coordinate_time
        # The cloud desktop ID.
        self.desktop_id = desktop_id
        # The ID of the end user.
        self.end_user_id = end_user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.apply_coordinate_time is not None:
            result['ApplyCoordinateTime'] = self.apply_coordinate_time

        if self.desktop_id is not None:
            result['DesktopId'] = self.desktop_id

        if self.end_user_id is not None:
            result['EndUserId'] = self.end_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ApplyCoordinateTime') is not None:
            self.apply_coordinate_time = m.get('ApplyCoordinateTime')

        if m.get('DesktopId') is not None:
            self.desktop_id = m.get('DesktopId')

        if m.get('EndUserId') is not None:
            self.end_user_id = m.get('EndUserId')

        return self

