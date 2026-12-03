# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteCustomResourceRequest(DaraModel):
    def __init__(
        self,
        custom_resource_id: str = None,
        main_biz_type: str = None,
    ):
        # The ID of the custom resource task to delete.
        self.custom_resource_id = custom_resource_id
        # The business type to which the custom resource belongs.
        self.main_biz_type = main_biz_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.custom_resource_id is not None:
            result['CustomResourceId'] = self.custom_resource_id

        if self.main_biz_type is not None:
            result['MainBizType'] = self.main_biz_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomResourceId') is not None:
            self.custom_resource_id = m.get('CustomResourceId')

        if m.get('MainBizType') is not None:
            self.main_biz_type = m.get('MainBizType')

        return self

