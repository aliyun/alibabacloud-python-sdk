# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class UpdateJobContext(DaraModel):
    def __init__(
        self,
        update_job_fields: List[main_models.UpdateJobField] = None,
    ):
        # The array of UpdateJob asynchronous operation records. Only the most recent record of each operation type is returned.
        self.update_job_fields = update_job_fields

    def validate(self):
        if self.update_job_fields:
            for v1 in self.update_job_fields:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['UpdateJobFields'] = []
        if self.update_job_fields is not None:
            for k1 in self.update_job_fields:
                result['UpdateJobFields'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.update_job_fields = []
        if m.get('UpdateJobFields') is not None:
            for k1 in m.get('UpdateJobFields'):
                temp_model = main_models.UpdateJobField()
                self.update_job_fields.append(temp_model.from_map(k1))

        return self

