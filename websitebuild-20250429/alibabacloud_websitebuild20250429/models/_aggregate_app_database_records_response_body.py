# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class AggregateAppDatabaseRecordsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.AggregateAppDatabaseRecordsResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code returned when the request fails.
        self.code = code
        # The aggregation results of the site content records.
        self.data = data
        # The error message returned when the request fails.
        self.message = message
        # The unique identifier of the request. You can use this ID to troubleshoot issues.
        self.request_id = request_id
        # Indicates whether the request was successful. For batch operations, also check the processing result of each record.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.AggregateAppDatabaseRecordsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class AggregateAppDatabaseRecordsResponseBodyData(DaraModel):
    def __init__(
        self,
        rows: List[Dict[str, Any]] = None,
        specs: List[Dict[str, Any]] = None,
        values: List[Any] = None,
    ):
        # The grouping and aggregation results. Each row contains the grouping fields and the metrics named by the Alias parameter.
        self.rows = rows
        # The list of available values summarized by product specification name.
        self.specs = specs
        # The list of distinct values for the specified field.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.rows is not None:
            result['Rows'] = self.rows

        if self.specs is not None:
            result['Specs'] = self.specs

        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Rows') is not None:
            self.rows = m.get('Rows')

        if m.get('Specs') is not None:
            self.specs = m.get('Specs')

        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

