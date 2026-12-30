# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_imm20200930 import models as main_models
from darabonba.model import DaraModel

class Boundary(DaraModel):
    def __init__(
        self,
        height: int = None,
        left: int = None,
        polygon: List[main_models.PointInt64] = None,
        top: int = None,
        width: int = None,
    ):
        # The height in pixels (px).
        self.height = height
        # The distance of the vertex X-coordinate from the left edge, in pixels (px).
        self.left = left
        # The closed polygon area enclosed by multiple points. This is valid when the boundary describes a polygon box instead of a rectangular box. >Notice: This field and the rectangular area parameters composed of Width, Height, Left, and Top are mutually exclusive. The boundary description can only be a rectangular box or a polygon box, and the specific type matches the shape of the box content.
        self.polygon = polygon
        # The distance of the vertex Y-coordinate from the top edge, in pixels (px).
        self.top = top
        # The width in pixels (px).
        self.width = width

    def validate(self):
        if self.polygon:
            for v1 in self.polygon:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.height is not None:
            result['Height'] = self.height

        if self.left is not None:
            result['Left'] = self.left

        result['Polygon'] = []
        if self.polygon is not None:
            for k1 in self.polygon:
                result['Polygon'].append(k1.to_map() if k1 else None)

        if self.top is not None:
            result['Top'] = self.top

        if self.width is not None:
            result['Width'] = self.width

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Height') is not None:
            self.height = m.get('Height')

        if m.get('Left') is not None:
            self.left = m.get('Left')

        self.polygon = []
        if m.get('Polygon') is not None:
            for k1 in m.get('Polygon'):
                temp_model = main_models.PointInt64()
                self.polygon.append(temp_model.from_map(k1))

        if m.get('Top') is not None:
            self.top = m.get('Top')

        if m.get('Width') is not None:
            self.width = m.get('Width')

        return self

