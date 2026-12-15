# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class ListSourceModelsResponseBody(DaraModel):
    def __init__(
        self,
        count: int = None,
        source_models: List[main_models.ListSourceModelsResponseBodySourceModels] = None,
        total: int = None,
    ):
        # The number of SourceModels returned in this request.
        self.count = count
        # The list of models on the current page, sorted in descending order by last modified time. If no matching results are found or the page number is out of bounds, an empty array [] is returned.
        self.source_models = source_models
        # The total number of SourceModels that meet the query conditions.
        self.total = total

    def validate(self):
        if self.source_models:
            for v1 in self.source_models:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['count'] = self.count

        result['sourceModels'] = []
        if self.source_models is not None:
            for k1 in self.source_models:
                result['sourceModels'].append(k1.to_map() if k1 else None)

        if self.total is not None:
            result['total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('count') is not None:
            self.count = m.get('count')

        self.source_models = []
        if m.get('sourceModels') is not None:
            for k1 in m.get('sourceModels'):
                temp_model = main_models.ListSourceModelsResponseBodySourceModels()
                self.source_models.append(temp_model.from_map(k1))

        if m.get('total') is not None:
            self.total = m.get('total')

        return self

class ListSourceModelsResponseBodySourceModels(DaraModel):
    def __init__(
        self,
        create_time: int = None,
        last_modify_time: int = None,
        project: main_models.ListSourceModelsResponseBodySourceModelsProject = None,
    ):
        # The creation time of the SourceModel. It is a UNIX timestamp in seconds.
        self.create_time = create_time
        # The last modified time of the SourceModel. It is a UNIX timestamp in seconds.
        self.last_modify_time = last_modify_time
        # The basic information of the project.
        self.project = project

    def validate(self):
        if self.project:
            self.project.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time is not None:
            result['createTime'] = self.create_time

        if self.last_modify_time is not None:
            result['lastModifyTime'] = self.last_modify_time

        if self.project is not None:
            result['project'] = self.project.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('createTime') is not None:
            self.create_time = m.get('createTime')

        if m.get('lastModifyTime') is not None:
            self.last_modify_time = m.get('lastModifyTime')

        if m.get('project') is not None:
            temp_model = main_models.ListSourceModelsResponseBodySourceModelsProject()
            self.project = temp_model.from_map(m.get('project'))

        return self

class ListSourceModelsResponseBodySourceModelsProject(DaraModel):
    def __init__(
        self,
        description: str = None,
        project_name: str = None,
        region_id: str = None,
    ):
        # The description of the project.
        self.description = description
        # The name of the project.
        self.project_name = project_name
        # The region ID of the project.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.region_id is not None:
            result['regionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('regionId') is not None:
            self.region_id = m.get('regionId')

        return self

