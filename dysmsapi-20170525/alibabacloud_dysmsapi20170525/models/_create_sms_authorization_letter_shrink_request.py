# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSmsAuthorizationLetterShrinkRequest(DaraModel):
    def __init__(
        self,
        authorization: str = None,
        authorization_letter_exp_date: str = None,
        authorization_letter_name: str = None,
        authorization_letter_pic: str = None,
        organization_code: str = None,
        owner_id: int = None,
        proxy_authorization: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        sign_list_shrink: str = None,
    ):
        # The authorizer, which is the signature owner. Only the middle dot `·`, Chinese brackets `【】（）`, English parentheses `()`, and spaces are supported as symbols. Other symbols or pure numeric input is not allowed. The maximum length is 150 characters.
        # 
        # This parameter is required.
        self.authorization = authorization
        # The validity period of the authorization letter. Format: `YYYY-MM-DD~YYYY-MM-DD`.
        # 
        # > The recommended validity period is 1 to 3 years. Set a reasonable time period to avoid an excessively long or short validity period.
        # 
        # This parameter is required.
        self.authorization_letter_exp_date = authorization_letter_exp_date
        # The name of the authorization letter. The name cannot be the same as any of your other authorization letters. Only Chinese characters, English letters, or combinations with numbers are supported. Symbols or pure numeric input is not allowed. The maximum length is 100 characters.
        # 
        # This parameter is required.
        self.authorization_letter_name = authorization_letter_name
        # The fileKey of the authorization letter.
        # 
        # 1. The file information of the authorization letter uploaded to OSS. Download the [authorization letter template](https://help-static-aliyun-doc.aliyuncs.com/file-manage-files/zh-CN/20250414/bvpcmo/%E6%8E%88%E6%9D%83%E5%A7%94%E6%89%98%E4%B9%A6%E6%A8%A1%E7%89%88.doc), fill in the template according to the [specifications](https://help.aliyun.com/document_detail/56741.html), stamp it, and upload it. File upload requirements:
        # - The file name cannot contain Chinese characters or special characters.
        # - Only images in jpg, png, gif, or jpeg format are supported. The image size cannot exceed 5 MB.
        # 
        # 2. For information about how to obtain the fileKey, see [Upload a file through OSS](https://help.aliyun.com/document_detail/2833114.html).
        # 
        # This parameter is required.
        self.authorization_letter_pic = authorization_letter_pic
        # The unified social credit code of the authorizer. The maximum length is 150 characters. The credit code must be consistent with the unified social credit code field in the qualification information bound to the signature. Otherwise, the signature creation fails.
        # 
        # This parameter is required.
        self.organization_code = organization_code
        self.owner_id = owner_id
        # The authorized party, which is the signature applicant. Only the middle dot `·`, Chinese brackets `【】（）`, English parentheses `()`, and spaces are supported as symbols. Other symbols or pure numeric input is not allowed. The maximum length is 150 characters.
        # 
        # This parameter is required.
        self.proxy_authorization = proxy_authorization
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The list of authorized signatures. The number of signatures cannot exceed 100.
        # 
        # > We recommend that you authorize all signatures that you may need in the authorization letter at one time. This prevents signature applications from being rejected because the signature is not within the scope of the authorization letter, which would require you to create a new authorization letter.
        # 
        # This parameter is required.
        self.sign_list_shrink = sign_list_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorization is not None:
            result['Authorization'] = self.authorization

        if self.authorization_letter_exp_date is not None:
            result['AuthorizationLetterExpDate'] = self.authorization_letter_exp_date

        if self.authorization_letter_name is not None:
            result['AuthorizationLetterName'] = self.authorization_letter_name

        if self.authorization_letter_pic is not None:
            result['AuthorizationLetterPic'] = self.authorization_letter_pic

        if self.organization_code is not None:
            result['OrganizationCode'] = self.organization_code

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.proxy_authorization is not None:
            result['ProxyAuthorization'] = self.proxy_authorization

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.sign_list_shrink is not None:
            result['SignList'] = self.sign_list_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Authorization') is not None:
            self.authorization = m.get('Authorization')

        if m.get('AuthorizationLetterExpDate') is not None:
            self.authorization_letter_exp_date = m.get('AuthorizationLetterExpDate')

        if m.get('AuthorizationLetterName') is not None:
            self.authorization_letter_name = m.get('AuthorizationLetterName')

        if m.get('AuthorizationLetterPic') is not None:
            self.authorization_letter_pic = m.get('AuthorizationLetterPic')

        if m.get('OrganizationCode') is not None:
            self.organization_code = m.get('OrganizationCode')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ProxyAuthorization') is not None:
            self.proxy_authorization = m.get('ProxyAuthorization')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SignList') is not None:
            self.sign_list_shrink = m.get('SignList')

        return self

