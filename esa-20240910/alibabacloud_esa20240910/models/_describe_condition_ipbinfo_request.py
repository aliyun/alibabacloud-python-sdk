# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeConditionIPBInfoRequest(DaraModel):
    def __init__(
        self,
        data_id: str = None,
    ):
        # The configuration ID. Valid values:
        # 
        # - condition_country_config_cn: a mapping list of Chinese country names and their corresponding codes
        # - condition_country_config_en: a mapping list of English country names and their corresponding codes
        # - esa_condition_subdivision_1_config_cn: a mapping list of Chinese region (first-level administrative division) names and their corresponding codes
        # - esa_condition_subdivision_1_config_en: a mapping list of English region (first-level administrative division) names and their corresponding codes
        # - esa_condition_isp_config_cn: a mapping list of Chinese ISP names and their corresponding codes
        # - esa_condition_isp_config_en: a mapping list of English ISP names and their corresponding codes
        # - esa_condition_lb_region_config_cn: a mapping list of Chinese load balancing region names and their corresponding codes
        # - esa_condition_lb_region_config_en: a mapping list of English load balancing region names and their corresponding codes
        # 
        # This parameter is required.
        self.data_id = data_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_id is not None:
            result['DataId'] = self.data_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataId') is not None:
            self.data_id = m.get('DataId')

        return self

