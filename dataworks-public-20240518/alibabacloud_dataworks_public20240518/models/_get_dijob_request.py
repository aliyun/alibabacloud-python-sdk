# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetDIJobRequest(DaraModel):
    def __init__(
        self,
        dijob_id: int = None,
        id: int = None,
        project_id: int = None,
        with_details: bool = None,
    ):
        # **[Deprecated]** This field is deprecated. Use the Id field instead.
        self.dijob_id = dijob_id
        # The ID of the data integration synchronization task. You can obtain the ID from the `PagingInfo.DIJobs[].Id` parameter returned by the [ListDIJobs](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListDIJobs) operation.
        self.id = id
        # The ID of the DataWorks workspace. You can call the ListProjects operation to obtain the workspace ID.
        self.project_id = project_id
        # Specifies whether to return detailed configuration information. The detailed configuration information includes TransformationRules, TableMappings, and JobSettings. Default value: true.
        self.with_details = with_details

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dijob_id is not None:
            result['DIJobId'] = self.dijob_id

        if self.id is not None:
            result['Id'] = self.id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.with_details is not None:
            result['WithDetails'] = self.with_details

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DIJobId') is not None:
            self.dijob_id = m.get('DIJobId')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('WithDetails') is not None:
            self.with_details = m.get('WithDetails')

        return self

