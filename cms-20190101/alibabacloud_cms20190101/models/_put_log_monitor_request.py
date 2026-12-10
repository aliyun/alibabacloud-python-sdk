# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20190101 import models as main_models
from darabonba.model import DaraModel

class PutLogMonitorRequest(DaraModel):
    def __init__(
        self,
        aggregates: List[main_models.PutLogMonitorRequestAggregates] = None,
        group_id: str = None,
        groupbys: List[main_models.PutLogMonitorRequestGroupbys] = None,
        log_id: str = None,
        metric_express: str = None,
        metric_name: str = None,
        region_id: str = None,
        sls_logstore: str = None,
        sls_project: str = None,
        sls_region_id: str = None,
        tumblingwindows: str = None,
        unit: str = None,
        value_filter: List[main_models.PutLogMonitorRequestValueFilter] = None,
        value_filter_relation: str = None,
    ):
        # The definition of the aggregation calculation.
        # 
        # This parameter is required.
        self.aggregates = aggregates
        # The ID of the application group.
        self.group_id = group_id
        # The spatial dimension aggregation for data. This is equivalent to the GROUP BY clause in SQL, which groups monitoring data based on specified dimensions. If no dimension is selected for GROUP BY, all monitoring data is aggregated based on the aggregation method.
        self.groupbys = groupbys
        # The ID of the log monitoring task.
        self.log_id = log_id
        # The extended field. The extended field provides arithmetic operations for the results of statistical methods.
        # 
        # For example, if you configure the total number of HTTP status code requests (TotalNumber) and the number of requests with an HTTP status code greater than 499 (5xxNumber) in the statistical method, you can use the extended field to calculate the server error rate: 5xxNumber/TotalNumber*100.
        # 
        # JSON format: {"extend":{"errorPercent":"5xxNumber/TotalNumber*100"}}. The fields are described as follows:
        # 
        # - extend: required.
        # 
        # - errorPercent: the alias of the new field generated from the calculation result. You can name it based on your actual needs. 
        # 
        # - errorPercent: the calculation expression of the existing field.
        self.metric_express = metric_express
        # The name of the metric. For more information about the metrics supported by CloudMonitor for Alibaba Cloud services, see [Cloud service monitoring metrics](https://help.aliyun.com/document_detail/163515.html).
        # 
        # This parameter is required.
        self.metric_name = metric_name
        self.region_id = region_id
        # The name of the Simple Log Service Logstore.
        # 
        # This parameter is required.
        self.sls_logstore = sls_logstore
        # The name of the Simple Log Service project.
        # 
        # This parameter is required.
        self.sls_project = sls_project
        # The region where the Simple Log Service project resides.
        # 
        # This parameter is required.
        self.sls_region_id = sls_region_id
        # The precomputation window time. Unit: seconds. CloudMonitor performs an aggregation calculation on the data at the defined precomputation time.
        self.tumblingwindows = tumblingwindows
        # The unit.
        self.unit = unit
        # The filtering rule for screening, used together with ValueFilterRelation. This is equivalent to the WHERE clause in SQL. If you do not specify this parameter, all data is processed. For example, if the log contains the Level and Error fields and you want to count the number of times Error occurs per minute, you can define the statistical method as summing Level where Level=Error.
        self.value_filter = value_filter
        # The filter condition for log filtering. Valid values:
        # 
        # - and: AND.
        # 
        # - or: OR.
        # 
        # > This parameter must be used together with `ValueFilter.N.Key`.
        # 
        # This parameter is required.
        self.value_filter_relation = value_filter_relation

    def validate(self):
        if self.aggregates:
            for v1 in self.aggregates:
                 if v1:
                    v1.validate()
        if self.groupbys:
            for v1 in self.groupbys:
                 if v1:
                    v1.validate()
        if self.value_filter:
            for v1 in self.value_filter:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Aggregates'] = []
        if self.aggregates is not None:
            for k1 in self.aggregates:
                result['Aggregates'].append(k1.to_map() if k1 else None)

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        result['Groupbys'] = []
        if self.groupbys is not None:
            for k1 in self.groupbys:
                result['Groupbys'].append(k1.to_map() if k1 else None)

        if self.log_id is not None:
            result['LogId'] = self.log_id

        if self.metric_express is not None:
            result['MetricExpress'] = self.metric_express

        if self.metric_name is not None:
            result['MetricName'] = self.metric_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.sls_logstore is not None:
            result['SlsLogstore'] = self.sls_logstore

        if self.sls_project is not None:
            result['SlsProject'] = self.sls_project

        if self.sls_region_id is not None:
            result['SlsRegionId'] = self.sls_region_id

        if self.tumblingwindows is not None:
            result['Tumblingwindows'] = self.tumblingwindows

        if self.unit is not None:
            result['Unit'] = self.unit

        result['ValueFilter'] = []
        if self.value_filter is not None:
            for k1 in self.value_filter:
                result['ValueFilter'].append(k1.to_map() if k1 else None)

        if self.value_filter_relation is not None:
            result['ValueFilterRelation'] = self.value_filter_relation

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.aggregates = []
        if m.get('Aggregates') is not None:
            for k1 in m.get('Aggregates'):
                temp_model = main_models.PutLogMonitorRequestAggregates()
                self.aggregates.append(temp_model.from_map(k1))

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        self.groupbys = []
        if m.get('Groupbys') is not None:
            for k1 in m.get('Groupbys'):
                temp_model = main_models.PutLogMonitorRequestGroupbys()
                self.groupbys.append(temp_model.from_map(k1))

        if m.get('LogId') is not None:
            self.log_id = m.get('LogId')

        if m.get('MetricExpress') is not None:
            self.metric_express = m.get('MetricExpress')

        if m.get('MetricName') is not None:
            self.metric_name = m.get('MetricName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SlsLogstore') is not None:
            self.sls_logstore = m.get('SlsLogstore')

        if m.get('SlsProject') is not None:
            self.sls_project = m.get('SlsProject')

        if m.get('SlsRegionId') is not None:
            self.sls_region_id = m.get('SlsRegionId')

        if m.get('Tumblingwindows') is not None:
            self.tumblingwindows = m.get('Tumblingwindows')

        if m.get('Unit') is not None:
            self.unit = m.get('Unit')

        self.value_filter = []
        if m.get('ValueFilter') is not None:
            for k1 in m.get('ValueFilter'):
                temp_model = main_models.PutLogMonitorRequestValueFilter()
                self.value_filter.append(temp_model.from_map(k1))

        if m.get('ValueFilterRelation') is not None:
            self.value_filter_relation = m.get('ValueFilterRelation')

        return self

class PutLogMonitorRequestValueFilter(DaraModel):
    def __init__(
        self,
        key: str = None,
        operator: str = None,
        value: str = None,
    ):
        # The name of the field matched in the log. Valid values of N: 1 to 10.
        self.key = key
        # The matching method for the field value. Valid values of N: 1 to 10. Valid values:
        # - `contain`: contains.
        # - `notContain`: does not contain.
        # - `>`: greater than.
        # - `<`: less than.
        # - `>=`: greater than or equal to.
        # - `<=`: less than or equal to.
        self.operator = operator
        # The value of the field matched in the log. Valid values of N: 1 to 10.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class PutLogMonitorRequestGroupbys(DaraModel):
    def __init__(
        self,
        alias: str = None,
        field_name: str = None,
    ):
        # The alias for GROUP BY. Valid values of N: 1 to 10.
        self.alias = alias
        # The field name for GROUP BY. Valid values of N: 1 to 10.
        self.field_name = field_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['Alias'] = self.alias

        if self.field_name is not None:
            result['FieldName'] = self.field_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Alias') is not None:
            self.alias = m.get('Alias')

        if m.get('FieldName') is not None:
            self.field_name = m.get('FieldName')

        return self

class PutLogMonitorRequestAggregates(DaraModel):
    def __init__(
        self,
        alias: str = None,
        field_name: str = None,
        function: str = None,
    ):
        # The alias of the aggregation calculation. Valid values of N: 1 to 10.
        # 
        # This parameter is required.
        self.alias = alias
        # The original field name for the aggregation calculation. Valid values of N: 1 to 10.
        # 
        # This parameter is required.
        self.field_name = field_name
        # The statistical method used to aggregate log data within the calculation period. Valid values of N: 1 to 10. Valid values:
        # - count: count.
        # - sum: sum.
        # - avg: average value.
        # - max: maximum value.
        # - min: minimum value.
        # - countps: the average count per second for the specified field within the statistical period.
        # - sumps: the average sum per second for the specified field within the statistical period.
        # - distinct: the number of times the specified field appears within the statistical period after deduplication.
        # 
        # This parameter is required.
        self.function = function

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alias is not None:
            result['Alias'] = self.alias

        if self.field_name is not None:
            result['FieldName'] = self.field_name

        if self.function is not None:
            result['Function'] = self.function

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Alias') is not None:
            self.alias = m.get('Alias')

        if m.get('FieldName') is not None:
            self.field_name = m.get('FieldName')

        if m.get('Function') is not None:
            self.function = m.get('Function')

        return self

