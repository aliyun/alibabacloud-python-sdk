# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeSaeMsgByPodListRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
        pod_id_list: List[str] = None,
    ):
        # The message language. Valid values:
        # - zh: Chinese.
        # - en: English.
        # 
        # Default value: zh.
        self.lang = lang
        # The list of pod UIDs of the SAE instances to query. You can specify up to 50 pod UIDs.
        self.pod_id_list = pod_id_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lang is not None:
            result['Lang'] = self.lang

        if self.pod_id_list is not None:
            result['PodIdList'] = self.pod_id_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PodIdList') is not None:
            self.pod_id_list = m.get('PodIdList')

        return self

