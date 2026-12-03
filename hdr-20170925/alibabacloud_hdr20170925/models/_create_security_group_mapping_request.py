# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSecurityGroupMappingRequest(DaraModel):
    def __init__(
        self,
        auto_create_security_group: bool = None,
        auto_sync_rule: bool = None,
        create_security_group_name: str = None,
        primary_infrastructure_id: str = None,
        primary_security_group_id: str = None,
        secondary_infrastructure_id: str = None,
        secondary_security_group_id: str = None,
        site_pair_id: str = None,
        site_scope_type: str = None,
        zone_mapping_id: str = None,
    ):
        # Specifies whether to create a secondary site security group by copying the primary site security group.
        self.auto_create_security_group = auto_create_security_group
        # Specifies whether to automatically synchronize security group rules. If set to true, changes to the primary site rules are automatically synchronized to the secondary site. Only synchronization from the primary site to the secondary site is supported.
        self.auto_sync_rule = auto_sync_rule
        # The name specified for automatic creation of the secondary site security group. If not specified, the name of the primary site security group is used.
        self.create_security_group_name = create_security_group_name
        # The ID of the primary site infrastructure. Used for non-cloud disaster recovery.
        self.primary_infrastructure_id = primary_infrastructure_id
        # The ID of the primary site security group.
        # 
        # This parameter is required.
        self.primary_security_group_id = primary_security_group_id
        # The ID of the secondary site infrastructure. Used for non-cloud disaster recovery.
        self.secondary_infrastructure_id = secondary_infrastructure_id
        # The ID of the secondary site security group.
        self.secondary_security_group_id = secondary_security_group_id
        # The site pair ID.
        # 
        # This parameter is required.
        self.site_pair_id = site_pair_id
        # The resource mapping type. Valid values: DR for primary to secondary, DRILL for primary to drill, and PRODUCT for non-cloud to Alibaba Cloud. Default value: DR.
        self.site_scope_type = site_scope_type
        # The zone mapping ID.
        self.zone_mapping_id = zone_mapping_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_create_security_group is not None:
            result['AutoCreateSecurityGroup'] = self.auto_create_security_group

        if self.auto_sync_rule is not None:
            result['AutoSyncRule'] = self.auto_sync_rule

        if self.create_security_group_name is not None:
            result['CreateSecurityGroupName'] = self.create_security_group_name

        if self.primary_infrastructure_id is not None:
            result['PrimaryInfrastructureId'] = self.primary_infrastructure_id

        if self.primary_security_group_id is not None:
            result['PrimarySecurityGroupId'] = self.primary_security_group_id

        if self.secondary_infrastructure_id is not None:
            result['SecondaryInfrastructureId'] = self.secondary_infrastructure_id

        if self.secondary_security_group_id is not None:
            result['SecondarySecurityGroupId'] = self.secondary_security_group_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.site_scope_type is not None:
            result['SiteScopeType'] = self.site_scope_type

        if self.zone_mapping_id is not None:
            result['ZoneMappingId'] = self.zone_mapping_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoCreateSecurityGroup') is not None:
            self.auto_create_security_group = m.get('AutoCreateSecurityGroup')

        if m.get('AutoSyncRule') is not None:
            self.auto_sync_rule = m.get('AutoSyncRule')

        if m.get('CreateSecurityGroupName') is not None:
            self.create_security_group_name = m.get('CreateSecurityGroupName')

        if m.get('PrimaryInfrastructureId') is not None:
            self.primary_infrastructure_id = m.get('PrimaryInfrastructureId')

        if m.get('PrimarySecurityGroupId') is not None:
            self.primary_security_group_id = m.get('PrimarySecurityGroupId')

        if m.get('SecondaryInfrastructureId') is not None:
            self.secondary_infrastructure_id = m.get('SecondaryInfrastructureId')

        if m.get('SecondarySecurityGroupId') is not None:
            self.secondary_security_group_id = m.get('SecondarySecurityGroupId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('SiteScopeType') is not None:
            self.site_scope_type = m.get('SiteScopeType')

        if m.get('ZoneMappingId') is not None:
            self.zone_mapping_id = m.get('ZoneMappingId')

        return self

