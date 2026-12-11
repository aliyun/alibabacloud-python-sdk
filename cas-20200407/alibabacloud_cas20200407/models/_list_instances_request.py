# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListInstancesRequest(DaraModel):
    def __init__(
        self,
        auto_reissue_flag: int = None,
        brand: str = None,
        certificate_status: str = None,
        certificate_type: str = None,
        current_page: int = None,
        instance_type: str = None,
        keyword: str = None,
        resource_group_id: str = None,
        server_deploy_flag: int = None,
        show_size: int = None,
        status: str = None,
        version_type: str = None,
    ):
        # The hosting status. Valid values:
        # - 1: Managed.
        # - 0: Unmanaged.
        self.auto_reissue_flag = auto_reissue_flag
        # The CA brand. Valid values: WoSign, CFCA, DigiCert, GeoTrust, GlobalSign, vTrus, and Alibaba.
        self.brand = brand
        # The certificate status. Valid values:
        # - **issued**: Issued.
        # - **revoked**: Revoked.
        # - **willExpire**: About to expire.
        # - **expired**: Expired.
        self.certificate_status = certificate_status
        # The certificate type. Valid values: DV, OV, and EV.
        self.certificate_type = certificate_type
        # The paging Settings for the page number of the current page in a paged query. Default value: **1**.
        self.current_page = current_page
        # The instance type. Valid values: BUY (formal certificate) and TEST (test certificate).
        self.instance_type = instance_type
        # The keyword for fuzzy match. It matches domain names, instance names, or resource IDs.
        self.keyword = keyword
        # The resource group ID.
        self.resource_group_id = resource_group_id
        # Specifies whether to return only instances that meet the server deployment conditions. Valid values:
        # - 1: Yes.
        # - 0: No.
        self.server_deploy_flag = server_deploy_flag
        # The paging Settings for the number of instances to return on each page in a paged query. Default value: **10**. Maximum value: **100**.
        self.show_size = show_size
        # The instance status. Valid values:
        # - **inactive**: Pending.
        # - **pending**: Under review. The latest certificate is submitted for review.
        # - **willExpire**: The instance is about to expire.
        # - **expired**: The instance has expired.
        # - **refund**: Refunded.
        # - **normal**: Normal.
        # - **closed**: Closed and unavailable.
        self.status = status
        # The edition type. Valid values: basic (Basic Edition), standard (Standard Edition), professional (Professional Edition), and ultimate (Ultimate Edition).
        self.version_type = version_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_reissue_flag is not None:
            result['AutoReissueFlag'] = self.auto_reissue_flag

        if self.brand is not None:
            result['Brand'] = self.brand

        if self.certificate_status is not None:
            result['CertificateStatus'] = self.certificate_status

        if self.certificate_type is not None:
            result['CertificateType'] = self.certificate_type

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.server_deploy_flag is not None:
            result['ServerDeployFlag'] = self.server_deploy_flag

        if self.show_size is not None:
            result['ShowSize'] = self.show_size

        if self.status is not None:
            result['Status'] = self.status

        if self.version_type is not None:
            result['VersionType'] = self.version_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoReissueFlag') is not None:
            self.auto_reissue_flag = m.get('AutoReissueFlag')

        if m.get('Brand') is not None:
            self.brand = m.get('Brand')

        if m.get('CertificateStatus') is not None:
            self.certificate_status = m.get('CertificateStatus')

        if m.get('CertificateType') is not None:
            self.certificate_type = m.get('CertificateType')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ServerDeployFlag') is not None:
            self.server_deploy_flag = m.get('ServerDeployFlag')

        if m.get('ShowSize') is not None:
            self.show_size = m.get('ShowSize')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('VersionType') is not None:
            self.version_type = m.get('VersionType')

        return self

