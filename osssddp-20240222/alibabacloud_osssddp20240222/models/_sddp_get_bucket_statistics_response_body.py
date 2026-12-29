# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_osssddp20240222 import models as main_models
from darabonba.model import DaraModel

class SddpGetBucketStatisticsResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        rule_list: List[main_models.SddpGetBucketStatisticsResponseBodyRuleList] = None,
        stat: main_models.SddpGetBucketStatisticsResponseBodyStat = None,
        sync_status: str = None,
        usage_statistics: str = None,
    ):
        # The unique identifier of the request, which can be used to query call records.
        self.request_id = request_id
        # The top five recognition rules sorted in descending order of the total number of hits.
        self.rule_list = rule_list
        # The number of objects in the bucket, counted by model tags and sensitive data recognition results.
        self.stat = stat
        # The status of the asynchronous query. Processing indicates that the query is in progress, and Completed indicates that the results are ready.
        self.sync_status = sync_status
        # The OSS recognition usage of the bucket, returned as a JSON object string. You can use it to compare the cumulative usage of the current month with that of the previous full calendar month.
        # 
        # | Key | JSON type | Description |
        # | --- | --- | --- |
        # | `available` | boolean | Specifies whether the usage data is obtained. If the value is false, only this flag is returned. You can query the data later. |
        # | `currentStartDate` and `currentEndDate` | string | The first day of the current month and the day of the query. |
        # | `previousStartDate` and `previousEndDate` | string | The first and last days of the previous full calendar month. |
        # | `current` and `previous` | object | The cumulative usage of the current month and the usage of the previous full month. |
        # | `current.textDetectSize` and `previous.textDetectSize` | integer | The amount of data for text recognition, in bytes. |
        # | `current.aiTextUsed` and `previous.aiTextUsed` | integer | The AI text recognition usage, in the number of calls. |
        # | `current.aiImageUsed` and `previous.aiImageUsed` | integer | The AI image recognition usage, in the number of calls. |
        # 
        # The four date fields use the `YYYY-MM-DD` format in UTC+8. The following example shows the response when available is true.
        # 
        # ```json
        # {
        #   "available": true,
        #   "currentStartDate": "2026-12-01",
        #   "currentEndDate": "2026-12-18",
        #   "previousStartDate": "2026-11-01",
        #   "previousEndDate": "2026-11-30",
        #   "current": {
        #     "textDetectSize": 1048576,
        #     "aiTextUsed": 12,
        #     "aiImageUsed": 3
        #   },
        #   "previous": {
        #     "textDetectSize": 2097152,
        #     "aiTextUsed": 28,
        #     "aiImageUsed": 7
        #   }
        # }
        # ```
        self.usage_statistics = usage_statistics

    def validate(self):
        if self.rule_list:
            for v1 in self.rule_list:
                 if v1:
                    v1.validate()
        if self.stat:
            self.stat.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['RuleList'] = []
        if self.rule_list is not None:
            for k1 in self.rule_list:
                result['RuleList'].append(k1.to_map() if k1 else None)

        if self.stat is not None:
            result['Stat'] = self.stat.to_map()

        if self.sync_status is not None:
            result['SyncStatus'] = self.sync_status

        if self.usage_statistics is not None:
            result['UsageStatistics'] = self.usage_statistics

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.rule_list = []
        if m.get('RuleList') is not None:
            for k1 in m.get('RuleList'):
                temp_model = main_models.SddpGetBucketStatisticsResponseBodyRuleList()
                self.rule_list.append(temp_model.from_map(k1))

        if m.get('Stat') is not None:
            temp_model = main_models.SddpGetBucketStatisticsResponseBodyStat()
            self.stat = temp_model.from_map(m.get('Stat'))

        if m.get('SyncStatus') is not None:
            self.sync_status = m.get('SyncStatus')

        if m.get('UsageStatistics') is not None:
            self.usage_statistics = m.get('UsageStatistics')

        return self

class SddpGetBucketStatisticsResponseBodyStat(DaraModel):
    def __init__(
        self,
        model_tag_stat: List[main_models.SddpGetBucketStatisticsResponseBodyStatModelTagStat] = None,
        sensitive_identify_stat: main_models.SddpGetBucketStatisticsResponseBodyStatSensitiveIdentifyStat = None,
    ):
        # The tag statistics of objects by model label. A single object can hit multiple labels.
        self.model_tag_stat = model_tag_stat
        # The number of recognized objects and sensitive objects in the bucket.
        self.sensitive_identify_stat = sensitive_identify_stat

    def validate(self):
        if self.model_tag_stat:
            for v1 in self.model_tag_stat:
                 if v1:
                    v1.validate()
        if self.sensitive_identify_stat:
            self.sensitive_identify_stat.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ModelTagStat'] = []
        if self.model_tag_stat is not None:
            for k1 in self.model_tag_stat:
                result['ModelTagStat'].append(k1.to_map() if k1 else None)

        if self.sensitive_identify_stat is not None:
            result['SensitiveIdentifyStat'] = self.sensitive_identify_stat.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.model_tag_stat = []
        if m.get('ModelTagStat') is not None:
            for k1 in m.get('ModelTagStat'):
                temp_model = main_models.SddpGetBucketStatisticsResponseBodyStatModelTagStat()
                self.model_tag_stat.append(temp_model.from_map(k1))

        if m.get('SensitiveIdentifyStat') is not None:
            temp_model = main_models.SddpGetBucketStatisticsResponseBodyStatSensitiveIdentifyStat()
            self.sensitive_identify_stat = temp_model.from_map(m.get('SensitiveIdentifyStat'))

        return self

class SddpGetBucketStatisticsResponseBodyStatSensitiveIdentifyStat(DaraModel):
    def __init__(
        self,
        identified_count: int = None,
        sensitive_count: int = None,
        total: int = None,
    ):
        # The number of recognized objects included in the statistics.
        self.identified_count = identified_count
        # The number of objects that hit at least one piece of sensitive data.
        self.sensitive_count = sensitive_count
        # The total number of objects included in the recognition result statistics.
        self.total = total

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identified_count is not None:
            result['IdentifiedCount'] = self.identified_count

        if self.sensitive_count is not None:
            result['SensitiveCount'] = self.sensitive_count

        if self.total is not None:
            result['Total'] = self.total

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IdentifiedCount') is not None:
            self.identified_count = m.get('IdentifiedCount')

        if m.get('SensitiveCount') is not None:
            self.sensitive_count = m.get('SensitiveCount')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        return self

class SddpGetBucketStatisticsResponseBodyStatModelTagStat(DaraModel):
    def __init__(
        self,
        count: int = None,
        id: int = None,
        name: str = None,
    ):
        # The number of distinct objects that hit the tag.
        self.count = count
        # The ID of the model tag.
        self.id = id
        # The name of the model tag. Available only when the name is included in the response.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

class SddpGetBucketStatisticsResponseBodyRuleList(DaraModel):
    def __init__(
        self,
        count: int = None,
        id: int = None,
        name: str = None,
    ):
        # The total number of hits of the rule across all recognized objects in the bucket.
        self.count = count
        # The ID of the recognition rule.
        self.id = id
        # The name of the recognition rule.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

