# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import BinaryIO

from darabonba.model import DaraModel

class ImportCertificateAdvanceRequest(DaraModel):
    def __init__(
        self,
        certificate_file_object: BinaryIO = None,
        description: str = None,
        name: str = None,
        project_id: int = None,
    ):
        # The OSS object URL in the HTTP request. When you use the SDK for Java to import a local certificate, pass the file stream to `ImportCertificateAdvanceRequest.setCertificateFileObject` and then call `importCertificateAdvance`. The SDK applies for an upload location, uploads the certificate to the OSS location specified by the platform, and automatically populates `CertificateFile`. You do not need to prepare a bucket or a public URL. The following example value shows only the format of the object URL after the upload.
        # 
        # This parameter is required.
        self.certificate_file_object = certificate_file_object
        # The description.
        self.description = description
        # The name of the certificate file. The name must be unique within a project.
        # 
        # This parameter is required.
        self.name = name
        # The ID of the project to which the certificate file belongs.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.certificate_file_object is not None:
            result['CertificateFile'] = self.certificate_file_object

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CertificateFile') is not None:
            self.certificate_file_object = m.get('CertificateFile')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

