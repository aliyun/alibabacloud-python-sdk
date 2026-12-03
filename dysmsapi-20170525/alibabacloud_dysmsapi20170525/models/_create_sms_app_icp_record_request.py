# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSmsAppIcpRecordRequest(DaraModel):
    def __init__(
        self,
        app_approval_date: str = None,
        app_icp_license_number: str = None,
        app_icp_record_pic: str = None,
        app_principal_unit_name: str = None,
        app_runtime_pic: str = None,
        app_service_name: str = None,
        app_store_download_pic: str = None,
        domain: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The ICP filing approval date. The format is YYYY-MM-DD.
        # 
        # This parameter is required.
        self.app_approval_date = app_approval_date
        # The ICP filing/license number. The length cannot exceed 15 characters.
        # 
        # This parameter is required.
        self.app_icp_license_number = app_icp_license_number
        # The fileKey of the APP-ICP filing details screenshot.
        # 
        # 1. ICP filing query method:
        # Go to the [MIIT Service Platform](https://beian.miit.gov.cn/#/Integrated/recordQuery) to query the ICP filing and go to the details page.
        # 
        # 2. ICP filing file information uploaded to OSS. File upload requirements:
        # 
        # - The name of the file to be uploaded cannot contain Chinese characters or special characters.
        # - Only JPG, PNG, GIF, and JPEG image formats are supported. The image size cannot exceed 5 MB.
        # - The screenshot must contain the complete URL.
        # - Select APP for the filing type in the search.
        # - The name of the sponsoring unit must be exactly the same as the name of the enterprise or institution associated with the signature qualification.
        # - The ICP filing/license number must be complete and clear.
        # - The service name must be exactly the same as the signature name.
        # 
        # 3. How to obtain the fileKey: [Upload files through OSS](https://help.aliyun.com/document_detail/2833114.html).
        # 
        # This parameter is required.
        self.app_icp_record_pic = app_icp_record_pic
        # ICP filing: the name of the sponsoring unit. The length cannot exceed 50 characters.
        # 
        # This parameter is required.
        self.app_principal_unit_name = app_principal_unit_name
        # The OSS key of the APP actual runtime screenshot.
        self.app_runtime_pic = app_runtime_pic
        # ICP filing: the service name. The length cannot exceed 15 characters.
        # 
        # This parameter is required.
        self.app_service_name = app_service_name
        # The OSS key of the APP app store download screenshot.
        self.app_store_download_pic = app_store_download_pic
        # The APP app store link.
        # 
        # > 
        # > - The link must start with http:// or https://.
        # 
        # This parameter is required.
        self.domain = domain
        self.owner_id = owner_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_approval_date is not None:
            result['AppApprovalDate'] = self.app_approval_date

        if self.app_icp_license_number is not None:
            result['AppIcpLicenseNumber'] = self.app_icp_license_number

        if self.app_icp_record_pic is not None:
            result['AppIcpRecordPic'] = self.app_icp_record_pic

        if self.app_principal_unit_name is not None:
            result['AppPrincipalUnitName'] = self.app_principal_unit_name

        if self.app_runtime_pic is not None:
            result['AppRuntimePic'] = self.app_runtime_pic

        if self.app_service_name is not None:
            result['AppServiceName'] = self.app_service_name

        if self.app_store_download_pic is not None:
            result['AppStoreDownloadPic'] = self.app_store_download_pic

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppApprovalDate') is not None:
            self.app_approval_date = m.get('AppApprovalDate')

        if m.get('AppIcpLicenseNumber') is not None:
            self.app_icp_license_number = m.get('AppIcpLicenseNumber')

        if m.get('AppIcpRecordPic') is not None:
            self.app_icp_record_pic = m.get('AppIcpRecordPic')

        if m.get('AppPrincipalUnitName') is not None:
            self.app_principal_unit_name = m.get('AppPrincipalUnitName')

        if m.get('AppRuntimePic') is not None:
            self.app_runtime_pic = m.get('AppRuntimePic')

        if m.get('AppServiceName') is not None:
            self.app_service_name = m.get('AppServiceName')

        if m.get('AppStoreDownloadPic') is not None:
            self.app_store_download_pic = m.get('AppStoreDownloadPic')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

