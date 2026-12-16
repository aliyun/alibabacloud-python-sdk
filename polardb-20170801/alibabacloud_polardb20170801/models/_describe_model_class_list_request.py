# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeModelClassListRequest(DaraModel):
    def __init__(
        self,
        class_code: str = None,
        model_name: str = None,
        model_type: str = None,
        region_id: str = None,
        related_dbtype: str = None,
    ):
        # The specification code used for exact filtering. The filtered results represent the intersection of the associated database family and the model support scope.
        self.class_code = class_code
        # The name of the model asset. For public models, use the platform model name. For custom models, use CustomModelName.
        self.model_name = model_name
        # The model type. Valid values: public and custom. If this parameter is not empty, ModelName must also be provided.
        self.model_type = model_type
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The associated database type. Valid values: mysql and pg. If this parameter is not provided or is left empty, the default value is pg. This parameter is independent of the inference engine.
        self.related_dbtype = related_dbtype

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.class_code is not None:
            result['ClassCode'] = self.class_code

        if self.model_name is not None:
            result['ModelName'] = self.model_name

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.related_dbtype is not None:
            result['RelatedDBType'] = self.related_dbtype

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClassCode') is not None:
            self.class_code = m.get('ClassCode')

        if m.get('ModelName') is not None:
            self.model_name = m.get('ModelName')

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RelatedDBType') is not None:
            self.related_dbtype = m.get('RelatedDBType')

        return self

