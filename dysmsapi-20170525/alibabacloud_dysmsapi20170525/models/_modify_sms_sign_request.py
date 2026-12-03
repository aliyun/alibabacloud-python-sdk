# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dysmsapi20170525 import models as main_models
from darabonba.model import DaraModel

class ModifySmsSignRequest(DaraModel):
    def __init__(
        self,
        owner_id: int = None,
        remark: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        sign_file_list: List[main_models.ModifySmsSignRequestSignFileList] = None,
        sign_name: str = None,
        sign_source: int = None,
        sign_type: int = None,
    ):
        self.owner_id = owner_id
        # The description of the SMS signature application. The description cannot exceed 200 characters in length.
        # 
        # This description provides reference information for the signature review. A comprehensive application description helps reviewers understand your business scenarios and improves review efficiency. Guidelines:
        # 
        # - You can provide the usage scenarios of your launched business.
        # - You can provide SMS message examples in real scenarios to demonstrate your business scenarios.
        # - You can provide the parameter values of variables to describe the business usage scenarios in detail and explain the reasons for choosing the variable attributes.
        # - You can provide the website URL of your actual business, the filed domain name address, the download URL in the app marketplace, and more.
        # - For logon scenarios, you can provide a test account and password.
        # 
        # This parameter is required.
        self.remark = remark
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The list of signature files.
        # 
        # This parameter is required.
        self.sign_file_list = sign_file_list
        # The name of the signature.
        # 
        # > You can modify approved signatures, but you cannot modify the signature name. A modified signature must pass the review again before it can be used. Before the review of the modified signature is complete, the original signature cannot be used normally.
        # 
        # This parameter is required.
        self.sign_name = sign_name
        # The source of the signature. Valid values:
        # 
        # - **0**: the full name or abbreviation of an enterprise or institution
        # - **1**: the full name or abbreviation of a website that has an ICP filing from the MIIT
        # - **2**: the full name or abbreviation of an app
        # - **3**: the full name or abbreviation of a WeChat official account or mini program
        # - **4**: the full name or abbreviation of an e-commerce platform store name
        # - **5**: the full name or abbreviation of a trademark name
        # 
        # This parameter is required.
        self.sign_source = sign_source
        # The type of the signature. Valid values:
        # 
        # - **0**: verification code
        # 
        # - **1**: general
        self.sign_type = sign_type

    def validate(self):
        if self.sign_file_list:
            for v1 in self.sign_file_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        result['SignFileList'] = []
        if self.sign_file_list is not None:
            for k1 in self.sign_file_list:
                result['SignFileList'].append(k1.to_map() if k1 else None)

        if self.sign_name is not None:
            result['SignName'] = self.sign_name

        if self.sign_source is not None:
            result['SignSource'] = self.sign_source

        if self.sign_type is not None:
            result['SignType'] = self.sign_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        self.sign_file_list = []
        if m.get('SignFileList') is not None:
            for k1 in m.get('SignFileList'):
                temp_model = main_models.ModifySmsSignRequestSignFileList()
                self.sign_file_list.append(temp_model.from_map(k1))

        if m.get('SignName') is not None:
            self.sign_name = m.get('SignName')

        if m.get('SignSource') is not None:
            self.sign_source = m.get('SignSource')

        if m.get('SignType') is not None:
            self.sign_type = m.get('SignType')

        return self

class ModifySmsSignRequestSignFileList(DaraModel):
    def __init__(
        self,
        file_contents: str = None,
        file_suffix: str = None,
    ):
        # The string of character data obtained after Base64 encoding of the plaintext certificate file for the signature. The image size cannot exceed 2 MB.
        # 
        # In some scenarios, you must upload a certificate file when you apply for a signature. For more information, see [SMS signature specifications](https://help.aliyun.com/document_detail/108076.html).
        # 
        # This parameter is required.
        self.file_contents = file_contents
        # The format of the supporting documents for the signature. You can upload multiple images. Supported image formats include JPG, PNG, GIF, and JPEG.
        # 
        # In some scenarios, you must upload supporting documents when applying for a signature. For more information, see [SMS signature specifications](https://help.aliyun.com/document_detail/108076.html).
        # > If the signature is intended for use by third parties, or if the source of a signature for personal use by an individually authenticated user is an enterprise or institution name, you must also upload supporting documents and a letter of authorization. For more information, see [Supporting documents](https://help.aliyun.com/document_detail/108076.html) and [Letter of authorization](https://help.aliyun.com/document_detail/56741.html).
        # 
        # This parameter is required.
        self.file_suffix = file_suffix

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_contents is not None:
            result['FileContents'] = self.file_contents

        if self.file_suffix is not None:
            result['FileSuffix'] = self.file_suffix

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileContents') is not None:
            self.file_contents = m.get('FileContents')

        if m.get('FileSuffix') is not None:
            self.file_suffix = m.get('FileSuffix')

        return self

