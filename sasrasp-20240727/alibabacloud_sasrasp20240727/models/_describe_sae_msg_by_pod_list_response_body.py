# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sasrasp20240727 import models as main_models
from darabonba.model import DaraModel

class DescribeSaeMsgByPodListResponseBody(DaraModel):
    def __init__(
        self,
        pod_access_rasp_list: List[main_models.DescribeSaeMsgByPodListResponseBodyPodAccessRaspList] = None,
        request_id: str = None,
    ):
        # The list of RASP accessed states of the SAE instance pods.
        self.pod_access_rasp_list = pod_access_rasp_list
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.pod_access_rasp_list:
            for v1 in self.pod_access_rasp_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['PodAccessRaspList'] = []
        if self.pod_access_rasp_list is not None:
            for k1 in self.pod_access_rasp_list:
                result['PodAccessRaspList'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.pod_access_rasp_list = []
        if m.get('PodAccessRaspList') is not None:
            for k1 in m.get('PodAccessRaspList'):
                temp_model = main_models.DescribeSaeMsgByPodListResponseBodyPodAccessRaspList()
                self.pod_access_rasp_list.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeSaeMsgByPodListResponseBodyPodAccessRaspList(DaraModel):
    def __init__(
        self,
        access_rasp_state: bool = None,
        pod_id: str = None,
    ):
        # Indicates whether the pod is integrated with Runtime Application Self-Protection (RASP). Valid values:
        # - true: Integrated.
        # - false: Not integrated.
        self.access_rasp_state = access_rasp_state
        # The pod UID of the SAE instance.
        self.pod_id = pod_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_rasp_state is not None:
            result['AccessRaspState'] = self.access_rasp_state

        if self.pod_id is not None:
            result['PodId'] = self.pod_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessRaspState') is not None:
            self.access_rasp_state = m.get('AccessRaspState')

        if m.get('PodId') is not None:
            self.pod_id = m.get('PodId')

        return self

