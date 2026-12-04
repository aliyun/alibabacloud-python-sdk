# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListMvRecommendationsByProjectResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListMvRecommendationsByProjectResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The recommendation list and pagination information for the specified project.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request.
        self.http_code = http_code
        # The unique ID of the API request. You can provide this ID to troubleshoot API call issues.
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
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.ListMvRecommendationsByProjectResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class ListMvRecommendationsByProjectResponseBodyData(DaraModel):
    def __init__(
        self,
        mv_recommendation_list: List[main_models.ListMvRecommendationsByProjectResponseBodyDataMvRecommendationList] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The materialized view recommendations that meet the query conditions.
        self.mv_recommendation_list = mv_recommendation_list
        # The current page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The total number of records that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.mv_recommendation_list:
            for v1 in self.mv_recommendation_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['mvRecommendationList'] = []
        if self.mv_recommendation_list is not None:
            for k1 in self.mv_recommendation_list:
                result['mvRecommendationList'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.mv_recommendation_list = []
        if m.get('mvRecommendationList') is not None:
            for k1 in m.get('mvRecommendationList'):
                temp_model = main_models.ListMvRecommendationsByProjectResponseBodyDataMvRecommendationList()
                self.mv_recommendation_list.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListMvRecommendationsByProjectResponseBodyDataMvRecommendationList(DaraModel):
    def __init__(
        self,
        abstract_info: str = None,
        calculations: int = None,
        complexity: float = None,
        id: str = None,
        is_created: bool = None,
        level: int = None,
        project_located: str = None,
        projects: List[str] = None,
        query: str = None,
        recommend_date: str = None,
        scan_size: int = None,
        score: int = None,
        tables: List[str] = None,
        tenant_id: str = None,
        types: List[str] = None,
        used_instance_count: int = None,
    ):
        # The summary of the recommended query.
        self.abstract_info = abstract_info
        # The estimated computing resources required to create the materialized view. This value is calculated by multiplying the scan size by the complexity.
        self.calculations = calculations
        # The computational complexity coefficient of the recommended query.
        self.complexity = complexity
        # The ID of the materialized view recommendation. You can obtain the ID from the recommendation list.
        self.id = id
        # Indicates whether the materialized view corresponding to the recommendation has been created. This parameter is returned only when a creation record exists.
        self.is_created = is_created
        # The recommendation level. You can use this level for sorting.
        self.level = level
        # The project where the created materialized view resides. This parameter is returned only when a creation record exists.
        self.project_located = project_located
        # The list of projects involved in the recommendation.
        self.projects = projects
        # The query statement recommended for creating the materialized view.
        self.query = query
        # The date of the recommendation analysis. The format is yyyyMMdd.
        self.recommend_date = recommend_date
        # The estimated amount of data to be scanned when the recommended materialized view is created. Unit: bytes.
        self.scan_size = scan_size
        # The recommendation score. You can use this score for sorting.
        self.score = score
        # The list of source tables involved in the recommended query.
        self.tables = tables
        # The ID of the MaxCompute tenant to which the recommendation belongs.
        self.tenant_id = tenant_id
        # The list of operation types included in the recommended query.
        self.types = types
        # The estimated number of job instances that can benefit from the materialized view.
        self.used_instance_count = used_instance_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.abstract_info is not None:
            result['abstractInfo'] = self.abstract_info

        if self.calculations is not None:
            result['calculations'] = self.calculations

        if self.complexity is not None:
            result['complexity'] = self.complexity

        if self.id is not None:
            result['id'] = self.id

        if self.is_created is not None:
            result['isCreated'] = self.is_created

        if self.level is not None:
            result['level'] = self.level

        if self.project_located is not None:
            result['projectLocated'] = self.project_located

        if self.projects is not None:
            result['projects'] = self.projects

        if self.query is not None:
            result['query'] = self.query

        if self.recommend_date is not None:
            result['recommendDate'] = self.recommend_date

        if self.scan_size is not None:
            result['scanSize'] = self.scan_size

        if self.score is not None:
            result['score'] = self.score

        if self.tables is not None:
            result['tables'] = self.tables

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        if self.types is not None:
            result['types'] = self.types

        if self.used_instance_count is not None:
            result['usedInstanceCount'] = self.used_instance_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('abstractInfo') is not None:
            self.abstract_info = m.get('abstractInfo')

        if m.get('calculations') is not None:
            self.calculations = m.get('calculations')

        if m.get('complexity') is not None:
            self.complexity = m.get('complexity')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('isCreated') is not None:
            self.is_created = m.get('isCreated')

        if m.get('level') is not None:
            self.level = m.get('level')

        if m.get('projectLocated') is not None:
            self.project_located = m.get('projectLocated')

        if m.get('projects') is not None:
            self.projects = m.get('projects')

        if m.get('query') is not None:
            self.query = m.get('query')

        if m.get('recommendDate') is not None:
            self.recommend_date = m.get('recommendDate')

        if m.get('scanSize') is not None:
            self.scan_size = m.get('scanSize')

        if m.get('score') is not None:
            self.score = m.get('score')

        if m.get('tables') is not None:
            self.tables = m.get('tables')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        if m.get('types') is not None:
            self.types = m.get('types')

        if m.get('usedInstanceCount') is not None:
            self.used_instance_count = m.get('usedInstanceCount')

        return self

