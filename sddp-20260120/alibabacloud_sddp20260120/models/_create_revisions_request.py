# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sddp20260120 import models as main_models
from darabonba.model import DaraModel

class CreateRevisionsRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        is_sync_read_only_result: bool = None,
        revision_list: List[main_models.CreateRevisionsRequestRevisionList] = None,
    ):
        # **[Deprecated]**
        self.client_token = client_token
        # Specifies whether to synchronize the changes to associated read-only instances. Default value: false.
        self.is_sync_read_only_result = is_sync_read_only_result
        # The list of detection results to be corrected. Each item corresponds to a column to be corrected. If the list is empty, no correction records are created.
        self.revision_list = revision_list

    def validate(self):
        if self.revision_list:
            for v1 in self.revision_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.is_sync_read_only_result is not None:
            result['IsSyncReadOnlyResult'] = self.is_sync_read_only_result

        result['RevisionList'] = []
        if self.revision_list is not None:
            for k1 in self.revision_list:
                result['RevisionList'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('IsSyncReadOnlyResult') is not None:
            self.is_sync_read_only_result = m.get('IsSyncReadOnlyResult')

        self.revision_list = []
        if m.get('RevisionList') is not None:
            for k1 in m.get('RevisionList'):
                temp_model = main_models.CreateRevisionsRequestRevisionList()
                self.revision_list.append(temp_model.from_map(k1))

        return self

class CreateRevisionsRequestRevisionList(DaraModel):
    def __init__(
        self,
        column_name: str = None,
        data_asset_source_id: str = None,
        data_source_name: str = None,
        instance_id: str = None,
        product_code: str = None,
        region_id: str = None,
        revision_risk_level_id: int = None,
        revision_rule_id: int = None,
        table_name: str = None,
        task_id: int = None,
        template_id: int = None,
    ):
        # The name of the column.
        self.column_name = column_name
        # The data source ID of the asset to be corrected. Specify the DataAssetSourceId from the detection results.
        self.data_asset_source_id = data_asset_source_id
        # The name of the database.
        self.data_source_name = data_source_name
        # The ID of the data asset instance.
        self.instance_id = instance_id
        # The product name.
        self.product_code = product_code
        # The region ID.
        self.region_id = region_id
        # The ID of the risk level after correction. If not specified, the system determines the risk level based on the correction rule.
        self.revision_risk_level_id = revision_risk_level_id
        # The ID of the detection rule to be used after correction.
        self.revision_rule_id = revision_rule_id
        # The name of the table.
        self.table_name = table_name
        # The ID of the task that generated the detection results to be corrected.
        self.task_id = task_id
        # The ID of the detection template used for correction. If not specified, the primary detection template of the current account is used.
        self.template_id = template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.column_name is not None:
            result['ColumnName'] = self.column_name

        if self.data_asset_source_id is not None:
            result['DataAssetSourceId'] = self.data_asset_source_id

        if self.data_source_name is not None:
            result['DataSourceName'] = self.data_source_name

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.product_code is not None:
            result['ProductCode'] = self.product_code

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.revision_risk_level_id is not None:
            result['RevisionRiskLevelId'] = self.revision_risk_level_id

        if self.revision_rule_id is not None:
            result['RevisionRuleId'] = self.revision_rule_id

        if self.table_name is not None:
            result['TableName'] = self.table_name

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ColumnName') is not None:
            self.column_name = m.get('ColumnName')

        if m.get('DataAssetSourceId') is not None:
            self.data_asset_source_id = m.get('DataAssetSourceId')

        if m.get('DataSourceName') is not None:
            self.data_source_name = m.get('DataSourceName')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('ProductCode') is not None:
            self.product_code = m.get('ProductCode')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('RevisionRiskLevelId') is not None:
            self.revision_risk_level_id = m.get('RevisionRiskLevelId')

        if m.get('RevisionRuleId') is not None:
            self.revision_rule_id = m.get('RevisionRuleId')

        if m.get('TableName') is not None:
            self.table_name = m.get('TableName')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

