# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_websitebuild20250429 import models as main_models
from darabonba.model import DaraModel

class GetAppTranslateConfigResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: str = None,
        allow_retry: bool = None,
        app_name: str = None,
        dynamic_code: str = None,
        dynamic_message: str = None,
        error_args: List[Any] = None,
        module: main_models.GetAppTranslateConfigResponseBodyModule = None,
        request_id: str = None,
        root_error_code: str = None,
        root_error_msg: str = None,
        synchro: bool = None,
    ):
        # The access denied details.
        self.access_denied_detail = access_denied_detail
        # Indicates whether retries are allowed.
        self.allow_retry = allow_retry
        # The application name.
        self.app_name = app_name
        # The dynamic error code.
        self.dynamic_code = dynamic_code
        # The dynamic error message, which is used to replace `%s` in the **ErrMessage** response parameter.
        # > If **ErrMessage** returns **The Value of Input Parameter %s is not valid** and **DynamicMessage** returns **DtsJobId**, it indicates that the **DtsJobId** request parameter is invalid.
        self.dynamic_message = dynamic_message
        # The error arguments returned.
        self.error_args = error_args
        # The response data.
        self.module = module
        # Id of the request
        self.request_id = request_id
        # The error code.
        self.root_error_code = root_error_code
        # The exception message.
        self.root_error_msg = root_error_msg
        # The reserved parameter.
        self.synchro = synchro

    def validate(self):
        if self.module:
            self.module.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail

        if self.allow_retry is not None:
            result['AllowRetry'] = self.allow_retry

        if self.app_name is not None:
            result['AppName'] = self.app_name

        if self.dynamic_code is not None:
            result['DynamicCode'] = self.dynamic_code

        if self.dynamic_message is not None:
            result['DynamicMessage'] = self.dynamic_message

        if self.error_args is not None:
            result['ErrorArgs'] = self.error_args

        if self.module is not None:
            result['Module'] = self.module.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.root_error_code is not None:
            result['RootErrorCode'] = self.root_error_code

        if self.root_error_msg is not None:
            result['RootErrorMsg'] = self.root_error_msg

        if self.synchro is not None:
            result['Synchro'] = self.synchro

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            self.access_denied_detail = m.get('AccessDeniedDetail')

        if m.get('AllowRetry') is not None:
            self.allow_retry = m.get('AllowRetry')

        if m.get('AppName') is not None:
            self.app_name = m.get('AppName')

        if m.get('DynamicCode') is not None:
            self.dynamic_code = m.get('DynamicCode')

        if m.get('DynamicMessage') is not None:
            self.dynamic_message = m.get('DynamicMessage')

        if m.get('ErrorArgs') is not None:
            self.error_args = m.get('ErrorArgs')

        if m.get('Module') is not None:
            temp_model = main_models.GetAppTranslateConfigResponseBodyModule()
            self.module = temp_model.from_map(m.get('Module'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('RootErrorCode') is not None:
            self.root_error_code = m.get('RootErrorCode')

        if m.get('RootErrorMsg') is not None:
            self.root_error_msg = m.get('RootErrorMsg')

        if m.get('Synchro') is not None:
            self.synchro = m.get('Synchro')

        return self

class GetAppTranslateConfigResponseBodyModule(DaraModel):
    def __init__(
        self,
        billing: main_models.GetAppTranslateConfigResponseBodyModuleBilling = None,
        display_mode: str = None,
        enabled: bool = None,
        languages: List[main_models.GetAppTranslateConfigResponseBodyModuleLanguages] = None,
        skip_bot_translate: bool = None,
        source_language: str = None,
        target_languages: List[str] = None,
        target_selector: str = None,
    ):
        # The translation billing pre-check information.
        self.billing = billing
        # The display mode of the frontend switcher. Valid values: floating, selector, and preset.
        self.display_mode = display_mode
        # Indicates whether the translation feature is enabled.
        self.enabled = enabled
        # The catalog of supported languages.
        self.languages = languages
        # Specifies whether to skip real-time translation when a crawler user agent (UA) is matched.
        self.skip_bot_translate = skip_bot_translate
        # The standard code of the website source language.
        self.source_language = source_language
        # The list of standard codes for enabled target languages.
        self.target_languages = target_languages
        # The target DOM CSS selector when the displayMode is set to selector.
        self.target_selector = target_selector

    def validate(self):
        if self.billing:
            self.billing.validate()
        if self.languages:
            for v1 in self.languages:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.billing is not None:
            result['Billing'] = self.billing.to_map()

        if self.display_mode is not None:
            result['DisplayMode'] = self.display_mode

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        result['Languages'] = []
        if self.languages is not None:
            for k1 in self.languages:
                result['Languages'].append(k1.to_map() if k1 else None)

        if self.skip_bot_translate is not None:
            result['SkipBotTranslate'] = self.skip_bot_translate

        if self.source_language is not None:
            result['SourceLanguage'] = self.source_language

        if self.target_languages is not None:
            result['TargetLanguages'] = self.target_languages

        if self.target_selector is not None:
            result['TargetSelector'] = self.target_selector

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Billing') is not None:
            temp_model = main_models.GetAppTranslateConfigResponseBodyModuleBilling()
            self.billing = temp_model.from_map(m.get('Billing'))

        if m.get('DisplayMode') is not None:
            self.display_mode = m.get('DisplayMode')

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        self.languages = []
        if m.get('Languages') is not None:
            for k1 in m.get('Languages'):
                temp_model = main_models.GetAppTranslateConfigResponseBodyModuleLanguages()
                self.languages.append(temp_model.from_map(k1))

        if m.get('SkipBotTranslate') is not None:
            self.skip_bot_translate = m.get('SkipBotTranslate')

        if m.get('SourceLanguage') is not None:
            self.source_language = m.get('SourceLanguage')

        if m.get('TargetLanguages') is not None:
            self.target_languages = m.get('TargetLanguages')

        if m.get('TargetSelector') is not None:
            self.target_selector = m.get('TargetSelector')

        return self

class GetAppTranslateConfigResponseBodyModuleLanguages(DaraModel):
    def __init__(
        self,
        aliases: List[str] = None,
        code: str = None,
        english_name: str = None,
        is_common: bool = None,
        native_name: str = None,
        zh_name: str = None,
    ):
        # The compatible legacy codes or aliases.
        self.aliases = aliases
        # The standard BCP-47 language code.
        self.code = code
        # The English name of the language.
        self.english_name = english_name
        # Indicates whether the language is commonly used.
        self.is_common = is_common
        # The native name of the language.
        self.native_name = native_name
        # The Chinese name of the language.
        self.zh_name = zh_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aliases is not None:
            result['Aliases'] = self.aliases

        if self.code is not None:
            result['Code'] = self.code

        if self.english_name is not None:
            result['EnglishName'] = self.english_name

        if self.is_common is not None:
            result['IsCommon'] = self.is_common

        if self.native_name is not None:
            result['NativeName'] = self.native_name

        if self.zh_name is not None:
            result['ZhName'] = self.zh_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Aliases') is not None:
            self.aliases = m.get('Aliases')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('EnglishName') is not None:
            self.english_name = m.get('EnglishName')

        if m.get('IsCommon') is not None:
            self.is_common = m.get('IsCommon')

        if m.get('NativeName') is not None:
            self.native_name = m.get('NativeName')

        if m.get('ZhName') is not None:
            self.zh_name = m.get('ZhName')

        return self

class GetAppTranslateConfigResponseBodyModuleBilling(DaraModel):
    def __init__(
        self,
        max_language_count: int = None,
        mode: str = None,
        should_charge: bool = None,
        unlocked_languages: List[str] = None,
    ):
        # The maximum number of languages. A value of null indicates no limit.
        self.max_language_count = max_language_count
        # The billing mode. Valid values: None, PerLanguageInspiration, and PerToken.
        self.mode = mode
        # Specifies whether actual charges apply to newly enabled and unlocked languages in this request.
        self.should_charge = should_charge
        # The list of unlocked or exempted language codes.
        self.unlocked_languages = unlocked_languages

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_language_count is not None:
            result['MaxLanguageCount'] = self.max_language_count

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.should_charge is not None:
            result['ShouldCharge'] = self.should_charge

        if self.unlocked_languages is not None:
            result['UnlockedLanguages'] = self.unlocked_languages

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxLanguageCount') is not None:
            self.max_language_count = m.get('MaxLanguageCount')

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('ShouldCharge') is not None:
            self.should_charge = m.get('ShouldCharge')

        if m.get('UnlockedLanguages') is not None:
            self.unlocked_languages = m.get('UnlockedLanguages')

        return self

