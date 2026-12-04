# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDigitalSignOrderShrinkRequest(DaraModel):
    def __init__(
        self,
        extend_message: str = None,
        order_context_shrink: str = None,
        order_type: str = None,
        owner_id: int = None,
        qualification_id: int = None,
        qualification_version: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        sign_id: int = None,
        sign_industry: int = None,
        sign_name: str = None,
        sign_source: int = None,
        submitter: str = None,
    ):
        # Optional.
        self.extend_message = extend_message
        # The qualification information. This parameter is required when you create a signature. It is also required when you update a signature and change the qualification information.
        # - qualificationCompanyName: the enterprise name. Only the middle dot (·), Chinese brackets (【】 and （）), English parentheses (()), and spaces are supported. Other symbols or number-only names are not allowed. The length cannot exceed 150 characters.
        # - qualificationOrganizationCode: the unified social credit code of the enterprise. Only an 18-character unified social credit code consisting of digits and uppercase or lowercase English letters is supported.
        # - qualificationAdminName: the name of the handler (in Chinese) or the legal representative.
        # - qualificationAdminIDCard: the ID card number of the handler. Only 18-character ID card numbers consisting of digits and letters are supported.
        # - qualificationLegalPersonName: the name of the legal representative or the handler.
        # - qualificationLegalPersonIDCard: the ID card number of the legal representative. Only 18-character ID card numbers consisting of digits and letters are supported.
        self.order_context_shrink = order_context_shrink
        # Required. The request type. Specifies the signature management operation to perform based on the enumerated values: create, update, or delete.
        # - UPDATE_DIGITALSMS_SIGN (Update)
        # - DELETE_DIGITALSMS_SIGN (Delete)
        # - CREATE_DIGITALSMS_SIGN (Create)
        self.order_type = order_type
        self.owner_id = owner_id
        # Optional.
        self.qualification_id = qualification_id
        # Optional.
        self.qualification_version = qualification_version
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The signature ID. The unique identifier of the signature in the system.
        self.sign_id = sign_id
        # The industry type. Valid values:
        # - 0: General.
        # - 1: E-commerce retail.
        # This parameter is required when you create or update a signature. It is optional when you delete a signature.
        self.sign_industry = sign_industry
        # The signature name. This parameter is required when you create, update, or delete a signature.
        # 1. The signature name can contain only Chinese characters, a combination of Chinese and English characters, a combination of Chinese characters and numbers, or a combination of English characters and numbers. The length must be 2 to 16 characters.
        # 2. Input limits:
        # - Special characters are not allowed, including but not limited to $, &, %, #, @, !, ^, *, (, ), _, +, -, =, {, }, [, ], |, ;, :, \", ", <, >, ,, ., /, ?, ~, and `.
        # - Names containing only English letters are not supported.
        # - Names containing only numbers are not supported. Spaces are strictly prohibited, including single or multiple consecutive spaces.
        # - Emojis are not allowed.
        self.sign_name = sign_name
        # The signature source. Valid values:
        # - 0: Enterprise or institution.
        # - 2: App.
        # - 4: E-commerce or flagship store.
        # - 5: Trademark name.
        # This parameter is required when you create or update a signature. It is optional when you delete a signature.
        self.sign_source = sign_source
        # Optional.
        self.submitter = submitter

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.extend_message is not None:
            result['ExtendMessage'] = self.extend_message

        if self.order_context_shrink is not None:
            result['OrderContext'] = self.order_context_shrink

        if self.order_type is not None:
            result['OrderType'] = self.order_type

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.qualification_id is not None:
            result['QualificationId'] = self.qualification_id

        if self.qualification_version is not None:
            result['QualificationVersion'] = self.qualification_version

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.sign_id is not None:
            result['SignId'] = self.sign_id

        if self.sign_industry is not None:
            result['SignIndustry'] = self.sign_industry

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        if self.sign_source is not None:
            result['SignSource'] = self.sign_source

        if self.submitter is not None:
            result['Submitter'] = self.submitter

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExtendMessage') is not None:
            self.extend_message = m.get('ExtendMessage')

        if m.get('OrderContext') is not None:
            self.order_context_shrink = m.get('OrderContext')

        if m.get('OrderType') is not None:
            self.order_type = m.get('OrderType')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('QualificationId') is not None:
            self.qualification_id = m.get('QualificationId')

        if m.get('QualificationVersion') is not None:
            self.qualification_version = m.get('QualificationVersion')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SignId') is not None:
            self.sign_id = m.get('SignId')

        if m.get('SignIndustry') is not None:
            self.sign_industry = m.get('SignIndustry')

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        if m.get('SignSource') is not None:
            self.sign_source = m.get('SignSource')

        if m.get('Submitter') is not None:
            self.submitter = m.get('Submitter')

        return self

