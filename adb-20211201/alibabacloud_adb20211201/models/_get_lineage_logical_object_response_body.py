# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_adb20211201 import models as main_models
from darabonba.model import DaraModel

class GetLineageLogicalObjectResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetLineageLogicalObjectResponseBodyData = None,
        request_id: str = None,
    ):
        # The current logical information of the lineage object. If no matching metadata is found, only the object type is returned and the other names are left empty.
        self.data = data
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.GetLineageLogicalObjectResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetLineageLogicalObjectResponseBodyData(DaraModel):
    def __init__(
        self,
        catalog: str = None,
        column: str = None,
        object_type: str = None,
        schema: str = None,
        table: str = None,
    ):
        # The name of the catalog to which the object belongs.
        self.catalog = catalog
        # The logical name of the column. This field is empty when a table or view is queried.
        self.column = column
        # The object type. A value of TABLE indicates a table, TABLE_COLUMN indicates a column in a table, VIEW indicates a view, and VIEW_COLUMN indicates a column in a view.
        self.object_type = object_type
        # The name of the database to which the object belongs.
        self.schema = schema
        # The name of the table or view that corresponds to the object.
        self.table = table

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog is not None:
            result['Catalog'] = self.catalog

        if self.column is not None:
            result['Column'] = self.column

        if self.object_type is not None:
            result['ObjectType'] = self.object_type

        if self.schema is not None:
            result['Schema'] = self.schema

        if self.table is not None:
            result['Table'] = self.table

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Catalog') is not None:
            self.catalog = m.get('Catalog')

        if m.get('Column') is not None:
            self.column = m.get('Column')

        if m.get('ObjectType') is not None:
            self.object_type = m.get('ObjectType')

        if m.get('Schema') is not None:
            self.schema = m.get('Schema')

        if m.get('Table') is not None:
            self.table = m.get('Table')

        return self

