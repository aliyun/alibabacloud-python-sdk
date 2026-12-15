# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class UpsertCollectionPolicyRequest(DaraModel):
    def __init__(
        self,
        centralize_config: main_models.UpsertCollectionPolicyRequestCentralizeConfig = None,
        centralize_enabled: bool = None,
        data_code: str = None,
        data_config: main_models.UpsertCollectionPolicyRequestDataConfig = None,
        enabled: bool = None,
        policy_config: main_models.UpsertCollectionPolicyRequestPolicyConfig = None,
        policy_name: str = None,
        product_code: str = None,
        resource_directory: main_models.UpsertCollectionPolicyRequestResourceDirectory = None,
    ):
        # The centralized shipping configuration.
        self.centralize_config = centralize_config
        # Specifies whether to enable centralized shipping. Default value: false.
        self.centralize_enabled = centralize_enabled
        # The log type code.
        # 
        # This parameter is required.
        self.data_code = data_code
        # The data configuration. This parameter can be configured only when the log type is a global log type. For example, when productCode is sls, this parameter specifies the region to which global logs are collected during the initial configuration.
        self.data_config = data_config
        # Specifies whether to enable the feature.
        # 
        # This parameter is required.
        self.enabled = enabled
        # The collection rule configuration.
        # 
        # This parameter is required.
        self.policy_config = policy_config
        # The policy name. The name must meet the following rules:
        # - The name can contain only lowercase letters, digits, hyphens (-), and underscores (_).
        # - The name must start with a letter.
        # - The name must be 3 to 63 characters in length.
        # 
        # This parameter is required.
        self.policy_name = policy_name
        # The product code.
        # 
        # This parameter is required.
        self.product_code = product_code
        # The resource directory configuration. The account must have Resource Directory enabled and act as the management account or a delegated administrator.
        self.resource_directory = resource_directory

    def validate(self):
        if self.centralize_config:
            self.centralize_config.validate()
        if self.data_config:
            self.data_config.validate()
        if self.policy_config:
            self.policy_config.validate()
        if self.resource_directory:
            self.resource_directory.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.centralize_config is not None:
            result['centralizeConfig'] = self.centralize_config.to_map()

        if self.centralize_enabled is not None:
            result['centralizeEnabled'] = self.centralize_enabled

        if self.data_code is not None:
            result['dataCode'] = self.data_code

        if self.data_config is not None:
            result['dataConfig'] = self.data_config.to_map()

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.policy_config is not None:
            result['policyConfig'] = self.policy_config.to_map()

        if self.policy_name is not None:
            result['policyName'] = self.policy_name

        if self.product_code is not None:
            result['productCode'] = self.product_code

        if self.resource_directory is not None:
            result['resourceDirectory'] = self.resource_directory.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('centralizeConfig') is not None:
            temp_model = main_models.UpsertCollectionPolicyRequestCentralizeConfig()
            self.centralize_config = temp_model.from_map(m.get('centralizeConfig'))

        if m.get('centralizeEnabled') is not None:
            self.centralize_enabled = m.get('centralizeEnabled')

        if m.get('dataCode') is not None:
            self.data_code = m.get('dataCode')

        if m.get('dataConfig') is not None:
            temp_model = main_models.UpsertCollectionPolicyRequestDataConfig()
            self.data_config = temp_model.from_map(m.get('dataConfig'))

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('policyConfig') is not None:
            temp_model = main_models.UpsertCollectionPolicyRequestPolicyConfig()
            self.policy_config = temp_model.from_map(m.get('policyConfig'))

        if m.get('policyName') is not None:
            self.policy_name = m.get('policyName')

        if m.get('productCode') is not None:
            self.product_code = m.get('productCode')

        if m.get('resourceDirectory') is not None:
            temp_model = main_models.UpsertCollectionPolicyRequestResourceDirectory()
            self.resource_directory = temp_model.from_map(m.get('resourceDirectory'))

        return self

class UpsertCollectionPolicyRequestResourceDirectory(DaraModel):
    def __init__(
        self,
        account_group_type: str = None,
        members: List[str] = None,
    ):
        # The account group type in the resource directory. Supports the all mode and the custom mode.
        self.account_group_type = account_group_type
        # The list of member accounts when the resource directory is configured in custom mode.
        self.members = members

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.account_group_type is not None:
            result['accountGroupType'] = self.account_group_type

        if self.members is not None:
            result['members'] = self.members

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('accountGroupType') is not None:
            self.account_group_type = m.get('accountGroupType')

        if m.get('members') is not None:
            self.members = m.get('members')

        return self

class UpsertCollectionPolicyRequestPolicyConfig(DaraModel):
    def __init__(
        self,
        instance_ids: List[str] = None,
        regions: List[str] = None,
        resource_mode: str = None,
        resource_tags: Dict[str, Any] = None,
    ):
        # The collection of instance IDs. This parameter takes effect only when resourceMode is set to instanceMode. Only instances whose IDs are in this collection are collected.
        self.instance_ids = instance_ids
        # The collection of regions to which the instances belong. This parameter takes effect only when resourceMode is set to attributeMode and supports wildcards. If this parameter is an empty array, no region-based filtering is applied, and all instances meet this filtering condition. Otherwise, only instances in the specified regions are collected. This parameter and resourceTags work together. An instance is collected only when it meets both conditions.
        self.regions = regions
        # The resource collection mode. If this parameter is set to all, all instances under the account are collected to the default Logstore. If this parameter is set to attributeMode, filtering is performed based on the region property and resource tags of the instances. If this parameter is set to instanceMode, filtering is performed based on the instance IDs.
        # 
        # This parameter is required.
        self.resource_mode = resource_mode
        # The resource tags. This parameter takes effect only when resourceMode is set to attributeMode. If this parameter is empty, no tag-based filtering is applied, and all instances meet this filtering condition. Otherwise, only instances that match all the specified resource tags are collected. This parameter and regions work together. An instance is collected only when it meets both conditions.
        self.resource_tags = resource_tags

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_ids is not None:
            result['instanceIds'] = self.instance_ids

        if self.regions is not None:
            result['regions'] = self.regions

        if self.resource_mode is not None:
            result['resourceMode'] = self.resource_mode

        if self.resource_tags is not None:
            result['resourceTags'] = self.resource_tags

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instanceIds') is not None:
            self.instance_ids = m.get('instanceIds')

        if m.get('regions') is not None:
            self.regions = m.get('regions')

        if m.get('resourceMode') is not None:
            self.resource_mode = m.get('resourceMode')

        if m.get('resourceTags') is not None:
            self.resource_tags = m.get('resourceTags')

        return self

class UpsertCollectionPolicyRequestDataConfig(DaraModel):
    def __init__(
        self,
        data_region: str = None,
    ):
        # The region to which global logs are collected. This parameter can be configured only when the log type is a global log type. For example, when productCode is sls, this parameter specifies the region to which global logs are collected during the initial configuration.
        self.data_region = data_region

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_region is not None:
            result['dataRegion'] = self.data_region

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dataRegion') is not None:
            self.data_region = m.get('dataRegion')

        return self

class UpsertCollectionPolicyRequestCentralizeConfig(DaraModel):
    def __init__(
        self,
        dest_logstore: str = None,
        dest_project: str = None,
        dest_region: str = None,
        dest_ttl: int = None,
    ):
        # The destination Logstore for centralized shipping. The region of the Logstore must be the same as the value of destRegion, and the Logstore must belong to the destProject project.
        self.dest_logstore = dest_logstore
        # The destination project for centralized shipping. The region of the project must be the same as the value of destRegion.
        self.dest_project = dest_project
        # The destination region for centralized shipping.
        self.dest_region = dest_region
        # The data retention period in days for the destination Logstore of centralized shipping. This parameter takes effect only when the destination Logstore does not exist and is created for the first time.
        self.dest_ttl = dest_ttl

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dest_logstore is not None:
            result['destLogstore'] = self.dest_logstore

        if self.dest_project is not None:
            result['destProject'] = self.dest_project

        if self.dest_region is not None:
            result['destRegion'] = self.dest_region

        if self.dest_ttl is not None:
            result['destTTL'] = self.dest_ttl

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('destLogstore') is not None:
            self.dest_logstore = m.get('destLogstore')

        if m.get('destProject') is not None:
            self.dest_project = m.get('destProject')

        if m.get('destRegion') is not None:
            self.dest_region = m.get('destRegion')

        if m.get('destTTL') is not None:
            self.dest_ttl = m.get('destTTL')

        return self

