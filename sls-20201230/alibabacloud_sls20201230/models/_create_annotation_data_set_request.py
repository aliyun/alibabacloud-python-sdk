# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class CreateAnnotationDataSetRequest(DaraModel):
    def __init__(
        self,
        body: main_models.MLDataSetParam = None,
        dataset_id: str = None,
    ):
        # The request parameters of the dataset struct.
        self.body = body
        # The unique identifier of the dataset.
        self.dataset_id = dataset_id

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        if self.dataset_id is not None:
            result['datasetId'] = self.dataset_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.MLDataSetParam()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('datasetId') is not None:
            self.dataset_id = m.get('datasetId')

        return self

