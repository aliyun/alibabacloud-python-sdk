# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class TagMetaAssetRequest(DaraModel):
    def __init__(
        self,
        create_tag_if_not_exists: bool = None,
        meta_items: List[main_models.TagMetaAssetRequestMetaItems] = None,
        meta_type: str = None,
        tag_name: str = None,
        tag_spread: bool = None,
        tid: int = None,
    ):
        # Specifies whether to enable automatic creation of the label if it does not exist. Valid values:
        # - true: Enables automatic creation of the label.
        # - false: Does not enable automatic creation of the label.
        # 
        # Set the value to true in DataAgent scenarios.
        # 
        # This parameter is required.
        self.create_tag_if_not_exists = create_tag_if_not_exists
        # The list of table assets to which the tag is bound. Specify the list in JSON array format. Each element specifies a table by using MetaId.
        # 
        # This parameter is required.
        self.meta_items = meta_items
        # The Asset Type to which the label is attached. Set the value to META_TABLE, which indicates a table asset.
        # 
        # This parameter is required.
        self.meta_type = meta_type
        # The tag name. In DataAgent workspace scenarios, use the following format: `sys::DMS-DA::${DataAgentRegionId}::space:${DataAgentWorkspaceId}`. DataAgentRegionId is the region ID of DataAgent, and DataAgentWorkspaceId is the workspace ID. Use the same TagName when adding and querying the database and table information of the same workspace.
        # 
        # This parameter is required.
        self.tag_name = tag_name
        # Specifies whether to propagate the tag. Valid values:
        # - true: The tag of the table asset is propagated upward to the parent database.
        # - false: The tag is not propagated.
        # 
        # Set the value to true in DataAgent scenarios so that the parent database can be obtained by querying the database list through ListTagMetaAsset.
        # 
        # This parameter is required.
        self.tag_spread = tag_spread
        # The tenant ID.
        # > You can obtain the tenant ID by moving the pointer over the profile picture in the upper-right corner of the console. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid

    def validate(self):
        if self.meta_items:
            for v1 in self.meta_items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_tag_if_not_exists is not None:
            result['CreateTagIfNotExists'] = self.create_tag_if_not_exists

        result['MetaItems'] = []
        if self.meta_items is not None:
            for k1 in self.meta_items:
                result['MetaItems'].append(k1.to_map() if k1 else None)

        if self.meta_type is not None:
            result['MetaType'] = self.meta_type

        if self.tag_name is not None:
            result['TagName'] = self.tag_name

        if self.tag_spread is not None:
            result['TagSpread'] = self.tag_spread

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTagIfNotExists') is not None:
            self.create_tag_if_not_exists = m.get('CreateTagIfNotExists')

        self.meta_items = []
        if m.get('MetaItems') is not None:
            for k1 in m.get('MetaItems'):
                temp_model = main_models.TagMetaAssetRequestMetaItems()
                self.meta_items.append(temp_model.from_map(k1))

        if m.get('MetaType') is not None:
            self.meta_type = m.get('MetaType')

        if m.get('TagName') is not None:
            self.tag_name = m.get('TagName')

        if m.get('TagSpread') is not None:
            self.tag_spread = m.get('TagSpread')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

class TagMetaAssetRequestMetaItems(DaraModel):
    def __init__(
        self,
        meta_id: str = None,
    ):
        # The identifier of the table asset. When MetaType is set to META_TABLE, the format is `dbId,tableFullName`, where dbId is the DMS database ID and tableFullName is the table name. For SQL Server tables, use `schema name.table name` as the tableFullName.
        # 
        # This parameter is required.
        self.meta_id = meta_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.meta_id is not None:
            result['MetaId'] = self.meta_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MetaId') is not None:
            self.meta_id = m.get('MetaId')

        return self

