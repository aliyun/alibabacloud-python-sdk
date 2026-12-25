# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BrandKnowledgeWebsitePage(DaraModel):
    def __init__(
        self,
        captured_at: str = None,
        error_message: str = None,
        existing_material_id: str = None,
        final_url: str = None,
        import_error_code: str = None,
        import_error_message: str = None,
        import_status: str = None,
        page_id: str = None,
        status: str = None,
        title: str = None,
        url: str = None,
    ):
        self.captured_at = captured_at
        self.error_message = error_message
        self.existing_material_id = existing_material_id
        self.final_url = final_url
        self.import_error_code = import_error_code
        self.import_error_message = import_error_message
        self.import_status = import_status
        self.page_id = page_id
        self.status = status
        self.title = title
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.captured_at is not None:
            result['CapturedAt'] = self.captured_at

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.existing_material_id is not None:
            result['ExistingMaterialId'] = self.existing_material_id

        if self.final_url is not None:
            result['FinalUrl'] = self.final_url

        if self.import_error_code is not None:
            result['ImportErrorCode'] = self.import_error_code

        if self.import_error_message is not None:
            result['ImportErrorMessage'] = self.import_error_message

        if self.import_status is not None:
            result['ImportStatus'] = self.import_status

        if self.page_id is not None:
            result['PageId'] = self.page_id

        if self.status is not None:
            result['Status'] = self.status

        if self.title is not None:
            result['Title'] = self.title

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CapturedAt') is not None:
            self.captured_at = m.get('CapturedAt')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('ExistingMaterialId') is not None:
            self.existing_material_id = m.get('ExistingMaterialId')

        if m.get('FinalUrl') is not None:
            self.final_url = m.get('FinalUrl')

        if m.get('ImportErrorCode') is not None:
            self.import_error_code = m.get('ImportErrorCode')

        if m.get('ImportErrorMessage') is not None:
            self.import_error_message = m.get('ImportErrorMessage')

        if m.get('ImportStatus') is not None:
            self.import_status = m.get('ImportStatus')

        if m.get('PageId') is not None:
            self.page_id = m.get('PageId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

