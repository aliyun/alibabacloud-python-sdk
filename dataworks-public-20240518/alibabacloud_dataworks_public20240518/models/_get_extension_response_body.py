# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class GetExtensionResponseBody(DaraModel):
    def __init__(
        self,
        extension: main_models.GetExtensionResponseBodyExtension = None,
        request_id: str = None,
    ):
        # The detailed information about the extension. This object may not be returned if the specified code does not exist.
        self.extension = extension
        # The unique identifier of the request. Provide this value when you troubleshoot issues.
        self.request_id = request_id

    def validate(self):
        if self.extension:
            self.extension.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.extension is not None:
            result['Extension'] = self.extension.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Extension') is not None:
            temp_model = main_models.GetExtensionResponseBodyExtension()
            self.extension = temp_model.from_map(m.get('Extension'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetExtensionResponseBodyExtension(DaraModel):
    def __init__(
        self,
        bind_event_list: List[main_models.GetExtensionResponseBodyExtensionBindEventList] = None,
        detail_url: str = None,
        event_category_list: List[main_models.GetExtensionResponseBodyExtensionEventCategoryList] = None,
        extension_code: str = None,
        extension_desc: str = None,
        extension_name: str = None,
        help_doc_url: str = None,
        option_setting: str = None,
        parameter_setting: str = None,
        project_testing: int = None,
        status: int = None,
    ):
        # The list of extension point events bound to the extension.
        self.bind_event_list = bind_event_list
        # The URL of the details page configured by the extension developer to view check details.
        self.detail_url = detail_url
        # The list of categories to which the events bound to the extension belong.
        self.event_category_list = event_category_list
        # The unique code of the extension. You can use this code to query details, or enable or disable the extension in a workspace.
        self.extension_code = extension_code
        # The feature description of the extension.
        self.extension_desc = extension_desc
        # The name of the extension.
        self.extension_name = extension_name
        # The URL of the help documentation for the extension.
        self.help_doc_url = help_doc_url
        # The extension options defined by the developer, represented as a JSON string. For more information, see [Define options for an extension](https://www.alibabacloud.com/help/en/dataworks/user-guide/define-options-for-an-extension).
        self.option_setting = option_setting
        # The parameter settings of the extension, which can be used to limit the scope of application. For more information, see [Configure extension parameters](https://www.alibabacloud.com/help/en/dataworks/user-guide/configure-extension-parameters).
        self.parameter_setting = parameter_setting
        # The ID of the test workspace specified when the extension is registered. To query the actual effective status, use the ID of the target workspace that you want to check.
        self.project_testing = project_testing
        # The status of the extension. Valid values:
        # - 0: Testing.
        # - 1: Online.
        # - 2: Disabled.
        # - 3: Invalid.
        # - 4: Pending approval.
        # - 5: Approved.
        # - 6: Rejected.
        # To check the effective status of the extension in a workspace, call ListEnabledExtensionsForProject.
        self.status = status

    def validate(self):
        if self.bind_event_list:
            for v1 in self.bind_event_list:
                 if v1:
                    v1.validate()
        if self.event_category_list:
            for v1 in self.event_category_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['BindEventList'] = []
        if self.bind_event_list is not None:
            for k1 in self.bind_event_list:
                result['BindEventList'].append(k1.to_map() if k1 else None)

        if self.detail_url is not None:
            result['DetailUrl'] = self.detail_url

        result['EventCategoryList'] = []
        if self.event_category_list is not None:
            for k1 in self.event_category_list:
                result['EventCategoryList'].append(k1.to_map() if k1 else None)

        if self.extension_code is not None:
            result['ExtensionCode'] = self.extension_code

        if self.extension_desc is not None:
            result['ExtensionDesc'] = self.extension_desc

        if self.extension_name is not None:
            result['ExtensionName'] = self.extension_name

        if self.help_doc_url is not None:
            result['HelpDocUrl'] = self.help_doc_url

        if self.option_setting is not None:
            result['OptionSetting'] = self.option_setting

        if self.parameter_setting is not None:
            result['ParameterSetting'] = self.parameter_setting

        if self.project_testing is not None:
            result['ProjectTesting'] = self.project_testing

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.bind_event_list = []
        if m.get('BindEventList') is not None:
            for k1 in m.get('BindEventList'):
                temp_model = main_models.GetExtensionResponseBodyExtensionBindEventList()
                self.bind_event_list.append(temp_model.from_map(k1))

        if m.get('DetailUrl') is not None:
            self.detail_url = m.get('DetailUrl')

        self.event_category_list = []
        if m.get('EventCategoryList') is not None:
            for k1 in m.get('EventCategoryList'):
                temp_model = main_models.GetExtensionResponseBodyExtensionEventCategoryList()
                self.event_category_list.append(temp_model.from_map(k1))

        if m.get('ExtensionCode') is not None:
            self.extension_code = m.get('ExtensionCode')

        if m.get('ExtensionDesc') is not None:
            self.extension_desc = m.get('ExtensionDesc')

        if m.get('ExtensionName') is not None:
            self.extension_name = m.get('ExtensionName')

        if m.get('HelpDocUrl') is not None:
            self.help_doc_url = m.get('HelpDocUrl')

        if m.get('OptionSetting') is not None:
            self.option_setting = m.get('OptionSetting')

        if m.get('ParameterSetting') is not None:
            self.parameter_setting = m.get('ParameterSetting')

        if m.get('ProjectTesting') is not None:
            self.project_testing = m.get('ProjectTesting')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class GetExtensionResponseBodyExtensionEventCategoryList(DaraModel):
    def __init__(
        self,
        category_code: str = None,
        category_name: str = None,
    ):
        # The code of the event category. A single category can contain multiple extension point events.
        self.category_code = category_code
        # The name of the event category.
        self.category_name = category_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category_code is not None:
            result['CategoryCode'] = self.category_code

        if self.category_name is not None:
            result['CategoryName'] = self.category_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CategoryCode') is not None:
            self.category_code = m.get('CategoryCode')

        if m.get('CategoryName') is not None:
            self.category_name = m.get('CategoryName')

        return self

class GetExtensionResponseBodyExtensionBindEventList(DaraModel):
    def __init__(
        self,
        event_code: str = None,
        event_name: str = None,
    ):
        # The code of the extension point event. You can use this value as the EventCode parameter for ListEnabledExtensionsForProject.
        self.event_code = event_code
        # The name of the extension point event.
        self.event_name = event_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_code is not None:
            result['EventCode'] = self.event_code

        if self.event_name is not None:
            result['EventName'] = self.event_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EventCode') is not None:
            self.event_code = m.get('EventCode')

        if m.get('EventName') is not None:
            self.event_name = m.get('EventName')

        return self

