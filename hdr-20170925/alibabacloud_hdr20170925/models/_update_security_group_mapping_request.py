# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateSecurityGroupMappingRequest(DaraModel):
    def __init__(
        self,
        auto_create_security_group: bool = None,
        auto_sync_rule: bool = None,
        create_security_group_name: str = None,
        dr_infrastructure_id: str = None,
        primary_security_group_id: str = None,
        product_infrastructure_id: str = None,
        secondary_security_group_id: str = None,
        security_group_mapping_id: str = None,
        site_pair_id: str = None,
        site_scope_type: str = None,
    ):
        # Specifies whether to create the disaster recovery site security group by copying the production site security group.
        self.auto_create_security_group = auto_create_security_group
        # Specifies whether to automatically synchronize security group rules. If set to true, changes to the rules at the production site are automatically synchronized to the disaster recovery site. Only synchronization from the production site to the disaster recovery site is supported.
        self.auto_sync_rule = auto_sync_rule
        # The name specified during the automatic creation of the disaster recovery site security group. If not specified, the name of the production site security group is used.
        self.create_security_group_name = create_security_group_name
        # The ID of the disaster recovery site infrastructure. Used for non-cloud disaster recovery.
        self.dr_infrastructure_id = dr_infrastructure_id
        # The ID of the production site security group.
        # 
        # This parameter is required.
        self.primary_security_group_id = primary_security_group_id
        # The ID of the production site infrastructure. Used for non-cloud disaster recovery.
        self.product_infrastructure_id = product_infrastructure_id
        # The ID of the disaster recovery site security group.
        self.secondary_security_group_id = secondary_security_group_id
        # The ID of the security group mapping.
        # 
        # This parameter is required.
        self.security_group_mapping_id = security_group_mapping_id
        # The ID of the site pair.
        # 
        # This parameter is required.
        self.site_pair_id = site_pair_id
        # The resource mapping type. Valid values:
        # - DR: production to disaster recovery
        # - DRILL: production to drill
        # - PRODUCT: non-cloud to Alibaba Cloud
        # Default value: DR.
        self.site_scope_type = site_scope_type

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

        if self.dr_infrastructure_id is not None:
            result['DrInfrastructureId'] = self.dr_infrastructure_id

        if self.primary_security_group_id is not None:
            result['PrimarySecurityGroupId'] = self.primary_security_group_id

        if self.product_infrastructure_id is not None:
            result['ProductInfrastructureId'] = self.product_infrastructure_id

        if self.secondary_security_group_id is not None:
            result['SecondarySecurityGroupId'] = self.secondary_security_group_id

        if self.security_group_mapping_id is not None:
            result['SecurityGroupMappingId'] = self.security_group_mapping_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.site_scope_type is not None:
            result['SiteScopeType'] = self.site_scope_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoCreateSecurityGroup') is not None:
            self.auto_create_security_group = m.get('AutoCreateSecurityGroup')

        if m.get('AutoSyncRule') is not None:
            self.auto_sync_rule = m.get('AutoSyncRule')

        if m.get('CreateSecurityGroupName') is not None:
            self.create_security_group_name = m.get('CreateSecurityGroupName')

        if m.get('DrInfrastructureId') is not None:
            self.dr_infrastructure_id = m.get('DrInfrastructureId')

        if m.get('PrimarySecurityGroupId') is not None:
            self.primary_security_group_id = m.get('PrimarySecurityGroupId')

        if m.get('ProductInfrastructureId') is not None:
            self.product_infrastructure_id = m.get('ProductInfrastructureId')

        if m.get('SecondarySecurityGroupId') is not None:
            self.secondary_security_group_id = m.get('SecondarySecurityGroupId')

        if m.get('SecurityGroupMappingId') is not None:
            self.security_group_mapping_id = m.get('SecurityGroupMappingId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('SiteScopeType') is not None:
            self.site_scope_type = m.get('SiteScopeType')

        return self

