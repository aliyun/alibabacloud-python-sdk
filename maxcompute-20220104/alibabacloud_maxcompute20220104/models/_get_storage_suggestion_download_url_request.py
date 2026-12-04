# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetStorageSuggestionDownloadUrlRequest(DaraModel):
    def __init__(
        self,
        asc_order: bool = None,
        day_to_long_term: int = None,
        day_to_low_frequency: int = None,
        order_column: str = None,
        partition: str = None,
        schema: str = None,
        suggest_type: str = None,
        table: str = None,
        type: str = None,
        use_vpc_endpoint: bool = None,
    ):
        # Specifies whether to sort the results in ascending order based on the specified field. Default value: false, which indicates descending order.
        self.asc_order = asc_order
        # The number of days of inactivity before data is transitioned to long-term storage. A value of -1 indicates that this rule is disabled. If both thresholds are set to -1, platform suggestions are exported.
        self.day_to_long_term = day_to_long_term
        # The number of days of inactivity before data is transitioned to low-frequency storage. A value of -1 indicates that this rule is disabled. If both rules are enabled, the long-term threshold must be greater than the low-frequency threshold.
        self.day_to_low_frequency = day_to_low_frequency
        # The field used for sorting. Default value: savedPrice. Platform suggestions can be sorted by size, price, suggestedPrice, savedPrice, lastAccessTime, or createTime.
        self.order_column = order_column
        # The prefix of the partition name or partition expression. If omitted, all partitions are queried.
        self.partition = partition
        # The schema to which the table belongs. Default value: default.
        self.schema = schema
        # The suggested storage type. Valid values: standard, lowfrequency, and longterm.
        self.suggest_type = suggest_type
        # The prefix of the table name. If omitted, all tables are queried.
        self.table = table
        # The current storage type. Valid values: standard, lowfrequency, and longterm.
        self.type = type
        # Specifies whether to return an OSS download URL that uses a VPC endpoint. Default value: false.
        self.use_vpc_endpoint = use_vpc_endpoint

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asc_order is not None:
            result['ascOrder'] = self.asc_order

        if self.day_to_long_term is not None:
            result['dayToLongTerm'] = self.day_to_long_term

        if self.day_to_low_frequency is not None:
            result['dayToLowFrequency'] = self.day_to_low_frequency

        if self.order_column is not None:
            result['orderColumn'] = self.order_column

        if self.partition is not None:
            result['partition'] = self.partition

        if self.schema is not None:
            result['schema'] = self.schema

        if self.suggest_type is not None:
            result['suggestType'] = self.suggest_type

        if self.table is not None:
            result['table'] = self.table

        if self.type is not None:
            result['type'] = self.type

        if self.use_vpc_endpoint is not None:
            result['useVpcEndpoint'] = self.use_vpc_endpoint

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ascOrder') is not None:
            self.asc_order = m.get('ascOrder')

        if m.get('dayToLongTerm') is not None:
            self.day_to_long_term = m.get('dayToLongTerm')

        if m.get('dayToLowFrequency') is not None:
            self.day_to_low_frequency = m.get('dayToLowFrequency')

        if m.get('orderColumn') is not None:
            self.order_column = m.get('orderColumn')

        if m.get('partition') is not None:
            self.partition = m.get('partition')

        if m.get('schema') is not None:
            self.schema = m.get('schema')

        if m.get('suggestType') is not None:
            self.suggest_type = m.get('suggestType')

        if m.get('table') is not None:
            self.table = m.get('table')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('useVpcEndpoint') is not None:
            self.use_vpc_endpoint = m.get('useVpcEndpoint')

        return self

