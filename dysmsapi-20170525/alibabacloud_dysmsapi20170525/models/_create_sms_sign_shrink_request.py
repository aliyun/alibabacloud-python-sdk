# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSmsSignShrinkRequest(DaraModel):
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
        # > - When SignSource is 2, the ICP filing entity ID is required.
        # > - You can obtain the ICP filing entity ID by calling the [Create an ICP filing entity](~~CreateSmsAppIcpRecord~~) API operation.
        self.app_icp_record_id = app_icp_record_id
        # >Notice: Signatures from launched apps are no longer supported.
        # The app store link. If the signature source is "Launched App", which means the value of SignSource is 2, enter an app store link starting with http:// or https://, and ensure that the app is launched.
        self.apply_scene_content = apply_scene_content
        # The ID of the letter of authorization. When the signature is for third-party use, the letter of authorization ID cannot be empty, otherwise the signature review will fail. The unified social credit code in the letter of authorization must be consistent with the unified social credit code field in the qualification information bound to the signature, otherwise the signature creation fails.
        self.authorization_letter_id = authorization_letter_id
        # Additional materials. Upload supplementary business proof documents or business screenshots to help reviewers understand your business details. For more information, see [Signature application materials](~~108076#section-xup-k46-yi4~~) to upload relevant materials.
        self.more_data_shrink = more_data_shrink
        self.owner_id = owner_id
        # The ID of the approved qualification.
        # 
        # > - Before applying for a text message signature, [apply for a qualification](https://help.aliyun.com/document_detail/2539801.html) first.
        # > - You can view the qualification ID on the [Qualification Management](https://dysms.console.aliyun.com/domestic/text/qualification) page.
        # 
        # This parameter is required.
        self.qualification_id = qualification_id
        # The scenario description of the text message signature. This is one of the reference information for signature review. The length cannot exceed 200 characters.
        # >  - You can provide the usage scenarios of launched services and provide website links or app store download links of the actual services.
        # >  - You can provide a complete text message example to reflect your business scenario.
        # >  - You can provide the parameter passing content of variables to describe the business usage scenarios and the reasons for choosing this variable attribute in detail.
        # >  - If the signature involves government or enterprise institutions, note the fixed telephone number of the institution.
        # 
        # Complete application descriptions improve the review efficiency of signatures and templates. Failure to fill in or filling in incorrectly according to the specifications may affect the approval of your signature review.
        self.remark = remark
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The name of the signature. The signature name must comply with the [Signature specifications](~~108076#section-0p8-qn8-mmy~~):
        # 
        # - The length is limited to 2 to 18 characters. Words such as "test" are not supported.
        # 
        # - Symbols such as [], (), and [] are not supported. Special characters such as enumeration commas, commas, periods, and spaces are not supported.
        # 
        # > - The signature name is case-sensitive. For example, [Aliyun Communication] and [aliyun Communication] are considered two different signatures.
        # > - If your verification code signature and general signature have the same name, the system uses the general signature to send text messages by default.
        # 
        # This parameter is required.
        self.sign_name = sign_name
        # The source of the signature. Valid values:
        # 
        # -  **0**: The full name or abbreviation of an enterprise or institution. **(Recommended)**
        # -  **5**: The full name or abbreviation of a trademark.
        # -  **2**: The full name or abbreviation of an app. **(Not recommended)**
        # 
        # For detailed descriptions of signature sources, see [Signature sources](~~108076#section-fow-bfu-wo9~~).
        # 
        # This parameter is required.
        self.sign_source = sign_source
        # The type of the signature. Valid values:
        # 
        # - **0**: Verification code.
        # 
        # - **1**: General (default).
        # 
        # Use the default value: **General**.
        self.sign_type = sign_type
        # The purpose of the signature. Valid values:
        # 
        # - false: Self-use (default). The signature is the enterprise, website, or product name verified under the current account.
        # 
        # - true: Third-party use. The signature is an enterprise, website, or product name not verified under the current account.
        # >Notice: When the signature is for self-use, select a self-use qualification ID. When the signature is for third-party use, select a third-party qualification ID.
        self.third_party = third_party
        # The ID of the trademark entity.
        # > - 1. When SignSource is 5, the trademark entity ID is required.
        # > - 2. You can obtain the trademark entity ID by calling the [Create a trademark entity](~~CreateSmsTrademark~~) API operation.
        # > - 3. According to the real-name registration and reporting regulatory requirements of operators, you must transmit the relevant field information. Otherwise, the probability of review failure or operator reporting failure will significantly increase.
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

