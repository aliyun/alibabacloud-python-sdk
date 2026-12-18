# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class HttpRouteSystemParameters(DaraModel):
    def __init__(
        self,
        header_parameters: List[main_models.HttpRouteSystemParameterMapping] = None,
        query_parameters: List[main_models.HttpRouteSystemParameterMapping] = None,
    ):
        # The mappings written to the headers of backend requests.
        self.header_parameters = header_parameters
        # The mappings written to the query parameters of backend requests.
        self.query_parameters = query_parameters

    def validate(self):
        if self.header_parameters:
            for v1 in self.header_parameters:
                 if v1:
                    v1.validate()
        if self.query_parameters:
            for v1 in self.query_parameters:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['headerParameters'] = []
        if self.header_parameters is not None:
            for k1 in self.header_parameters:
                result['headerParameters'].append(k1.to_map() if k1 else None)

        result['queryParameters'] = []
        if self.query_parameters is not None:
            for k1 in self.query_parameters:
                result['queryParameters'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.header_parameters = []
        if m.get('headerParameters') is not None:
            for k1 in m.get('headerParameters'):
                temp_model = main_models.HttpRouteSystemParameterMapping()
                self.header_parameters.append(temp_model.from_map(k1))

        self.query_parameters = []
        if m.get('queryParameters') is not None:
            for k1 in m.get('queryParameters'):
                temp_model = main_models.HttpRouteSystemParameterMapping()
                self.query_parameters.append(temp_model.from_map(k1))

        return self

