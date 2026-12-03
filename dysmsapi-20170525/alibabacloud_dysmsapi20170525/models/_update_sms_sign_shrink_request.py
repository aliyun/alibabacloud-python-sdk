# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateSmsSignShrinkRequest(DaraModel):
    def __init__(
        self,
        app_icp_record_id: int = None,
        apply_scene_content: str = None,
        authorization_letter_id: int = None,
        more_data_shrink: str = None,
        owner_id: int = None,
        qualification_id: int = None,
        remark: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        sign_name: str = None,
        sign_source: int = None,
        sign_type: int = None,
        third_party: bool = None,
        trademark_id: int = None,
    ):
        # The ID of the app ICP filing entity.
        # > - If SignSource is set to 2, you must pass the ICP filing entity ID.
        # > - You can obtain the ICP filing entity ID by calling the [CreateSmsAppIcpRecord](~~CreateSmsAppIcpRecord~~) API operation.
        self.app_icp_record_id = app_icp_record_id
        # The app store link. If the signature source is "Launched App", which means the SignSource parameter is set to 2, enter an app store link that starts with http:// or https:// and make sure that the app is launched.
        self.apply_scene_content = apply_scene_content
        # The ID of the letter of authorization. If the signature is for third-party use, the ID of the letter of authorization cannot be empty. Otherwise, the signature review fails. The unified social credit code in the letter of authorization must be consistent with the unified social credit code field in the qualification information bound to the signature. Otherwise, the signature creation fails.
        self.authorization_letter_id = authorization_letter_id
        # The additional materials. Upload supplementary business proof documents or business screenshots to help reviewers understand your business details. For more information, see [Signature application materials](~~108076#section-xup-k46-yi4~~) and upload the relevant materials.
        self.more_data_shrink = more_data_shrink
        self.owner_id = owner_id
        # The ID of the approved qualification.
        # 
        # > - Before applying for an SMS signature, [apply for a qualification](https://www.alibabacloud.com/help/en/sms/user-guide/new-qualification).
        # > - You can view the qualification ID on the [Qualification Management](https://dysms.console.aliyun.com/domestic/text/qualification) page.
        # 
        # This parameter is required.
        self.qualification_id = qualification_id
        # The scenario description of the SMS signature. This is one of the reference information for signature review. The length cannot exceed 200 characters.
        # >  - You can provide the usage scenarios of launched services and provide website links or app store download links for the actual services.
        # >  - You can provide a complete SMS example to reflect your business scenarios.
        # >  - You can provide the parameter passing content of variables to describe the business usage scenarios and the reasons for selecting the variable attributes in detail.
        # >  - If the signature involves government or enterprise institutions, add a remark with the landline phone number of the institution.
        # 
        # A complete application description improves the review efficiency of signatures and templates. If the description is not filled out according to the specifications or is left blank, the signature review may be affected.
        self.remark = remark
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The SMS signature that has not passed the review. You can view the SMS signatures that failed the review on the [Domestic Message > Signature Management](https://dysms.console.aliyun.com/domestic/text/sign) tab in the console. You can also call the [QuerySmsSignList](~~QuerySmsSignList~~) API operation to view the SMS signatures that failed the review.
        # 
        # This parameter is required.
        self.sign_name = sign_name
        # The signature source. Valid values:
        # 
        # -  **0**: The full name or abbreviation of an enterprise or institution. **(Recommended)**
        # -  **5**: The full name or abbreviation of a trademark.
        # -  **2**: The full name or abbreviation of an app. **(Not recommended)**
        # 
        # For detailed descriptions of signature sources, see [Signature sources](~~108076#section-fow-bfu-wo9~~).
        # 
        # This parameter is required.
        self.sign_source = sign_source
        # The signature type. Valid values:
        # 
        # - **0**: Verification code.
        # - **1**: General (default).
        # 
        # Use the default value: **General**.
        self.sign_type = sign_type
        # The signature usage. Valid values:
        # 
        # - false: Self-use (default). The signature is the enterprise, website, or product name that has passed the real-name verification of the current account.
        # 
        # - true: Third-party use. The signature is an enterprise, website, or product name that has not passed the real-name verification of the current account.
        # >Notice: If the signature is for self-use, select a self-use qualification ID. If the signature is for third-party use, select a third-party use qualification ID.</notice>
        self.third_party = third_party
        # The ID of the trademark entity.
        # > - If SignSource is set to 5, you must pass the trademark entity ID.
        # > - You can obtain the trademark entity ID by calling the [CreateSmsTrademark](~~CreateSmsTrademark~~) API operation.
        self.trademark_id = trademark_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_icp_record_id is not None:
            result['AppIcpRecordId'] = self.app_icp_record_id

        if self.apply_scene_content is not None:
            result['ApplySceneContent'] = self.apply_scene_content

        if self.authorization_letter_id is not None:
            result['AuthorizationLetterId'] = self.authorization_letter_id

        if self.more_data_shrink is not None:
            result['MoreData'] = self.more_data_shrink

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.qualification_id is not None:
            result['QualificationId'] = self.qualification_id

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        if self.sign_source is not None:
            result['SignSource'] = self.sign_source

        if self.sign_type is not None:
            result['SignType'] = self.sign_type

        if self.third_party is not None:
            result['ThirdParty'] = self.third_party

        if self.trademark_id is not None:
            result['TrademarkId'] = self.trademark_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppIcpRecordId') is not None:
            self.app_icp_record_id = m.get('AppIcpRecordId')

        if m.get('ApplySceneContent') is not None:
            self.apply_scene_content = m.get('ApplySceneContent')

        if m.get('AuthorizationLetterId') is not None:
            self.authorization_letter_id = m.get('AuthorizationLetterId')

        if m.get('MoreData') is not None:
            self.more_data_shrink = m.get('MoreData')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('QualificationId') is not None:
            self.qualification_id = m.get('QualificationId')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        if m.get('SignSource') is not None:
            self.sign_source = m.get('SignSource')

        if m.get('SignType') is not None:
            self.sign_type = m.get('SignType')

        if m.get('ThirdParty') is not None:
            self.third_party = m.get('ThirdParty')

        if m.get('TrademarkId') is not None:
            self.trademark_id = m.get('TrademarkId')

        return self

