# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UpdateCaasmAssetStatusRequest(DaraModel):
    def __init__(
        self,
        business_system: str = None,
        category: int = None,
        criteria: str = None,
        exclusion_reason: str = None,
        handle_related: bool = None,
        id_list: List[int] = None,
        lang: str = None,
        owner_department: str = None,
        related_ip_asset_id_list: List[int] = None,
        status: str = None,
    ):
        # The name of the business system to which the asset belongs. This parameter takes effect only for domain names (Category=0). Maximum length: 256 characters. If you do not specify this parameter, the value is not modified. If you specify an empty string, the value is cleared.
        self.business_system = business_system
        # The asset category. This parameter is required. Valid values:
        # - **0**: domain name.
        # - **1**: IP address.
        # - **2**: certificate.
        # Other values return an invalid parameter error.
        # 
        # This parameter is required.
        self.category = category
        # The filter condition, which is a JSON array string in the format of [{"name":"filter key","logicalExp":"AND or OR","value":"filter value"}]. Filter keys include rootDomain, subDomain, relatedIp, ip, port, status, license, createTime, expireTime, and tagIdList. The default value of logicalExp is OR. An empty array **[]** indicates that all matching assets of the current tenant are selected. This parameter is ignored if IdList is specified. Batch status changes filtered by tag (tagIdList) are not supported.
        self.criteria = criteria
        # The description of the exclusion reason. This parameter takes effect only for domain names (Category=0) and is required when you set the asset to an excluded status such as IGNORED or NOT_OWNED. Maximum length: 256 characters. If you do not specify this parameter, the value is not modified. If you specify an empty string, the value is cleared.
        self.exclusion_reason = exclusion_reason
        # Specifies whether to handle associated assets in conjunction. Default value: false. Domain names are associated with their related IP addresses. IP addresses are associated with associated domain names. Certificates are associated with associated domain names. If the Status of a domain name is IGNORED or NOT_OWNED, no associated assets are handled in conjunction. If RelatedIpAssetIdList is explicitly specified, the exact selected assets are handled in conjunction.
        self.handle_related = handle_related
        # The list of asset record IDs to be processed. A maximum of 100 IDs are supported. If IdList is specified, the Criteria filter condition is ignored. If IdList is not specified, assets are selected based on Criteria. Batch processing automatically skips assets from cloud synchronization sources.
        self.id_list = id_list
        # The language of the asset profile report that is asynchronously generated after the ownership is submitted. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        # If you do not specify this parameter, the user\"s preferred language is used.
        self.lang = lang
        # The name of the department to which the asset belongs. This parameter takes effect only for domain names (Category=0). Maximum length: 256 characters. If you do not specify this parameter, the value is not modified. If you specify an empty string, the value is cleared.
        self.owner_department = owner_department
        # The list of associated IP asset IDs whose ownership needs to be synchronized. A maximum of 100 IDs are supported. This parameter is supported only for single domain name operations (Status must be specified and IdList must contain exactly one domain name), and you can only select IP assets that are directly resolved from the domain name. An empty array indicates that no associated assets are handled in conjunction. If this parameter is not specified and HandleRelated is set to true, all recommended IP addresses are handled in conjunction.
        self.related_ip_asset_id_list = related_ip_asset_id_list
        # The target asset status. Valid values:
        # - **ASSIGNED**: assigned. The attack surface management feature must be enabled. Otherwise, an unsupported operation error is returned.
        # - **UNCONFIRMED**: unconfirmed.
        # - **UNDER_INVESTIGATION**: under investigation.
        # - **IGNORED**: ignored.
        # - **NOT_OWNED**: not owned by the company. This value is supported only for domain names (Category=0).
        # When the status is IGNORED or NOT_OWNED, the ownership of associated IP addresses is not modified in conjunction. For domain names, you can leave Status empty to update only the ownership information.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_system is not None:
            result['BusinessSystem'] = self.business_system

        if self.category is not None:
            result['Category'] = self.category

        if self.criteria is not None:
            result['Criteria'] = self.criteria

        if self.exclusion_reason is not None:
            result['ExclusionReason'] = self.exclusion_reason

        if self.handle_related is not None:
            result['HandleRelated'] = self.handle_related

        if self.id_list is not None:
            result['IdList'] = self.id_list

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.owner_department is not None:
            result['OwnerDepartment'] = self.owner_department

        if self.related_ip_asset_id_list is not None:
            result['RelatedIpAssetIdList'] = self.related_ip_asset_id_list

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessSystem') is not None:
            self.business_system = m.get('BusinessSystem')

        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('Criteria') is not None:
            self.criteria = m.get('Criteria')

        if m.get('ExclusionReason') is not None:
            self.exclusion_reason = m.get('ExclusionReason')

        if m.get('HandleRelated') is not None:
            self.handle_related = m.get('HandleRelated')

        if m.get('IdList') is not None:
            self.id_list = m.get('IdList')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('OwnerDepartment') is not None:
            self.owner_department = m.get('OwnerDepartment')

        if m.get('RelatedIpAssetIdList') is not None:
            self.related_ip_asset_id_list = m.get('RelatedIpAssetIdList')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

