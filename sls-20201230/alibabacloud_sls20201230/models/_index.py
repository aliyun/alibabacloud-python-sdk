# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, List

from alibabacloud_sls20201230 import models as main_models
from darabonba.model import DaraModel

class Index(DaraModel):
    def __init__(
        self,
        keys: Dict[str, main_models.IndexKey] = None,
        line: main_models.IndexLine = None,
        log_reduce: bool = None,
        log_reduce_black_list: List[str] = None,
        log_reduce_white_list: List[str] = None,
        max_text_len: int = None,
        scan_index: bool = None,
    ):
        # The field index configuration. The key is the field name, and the value is the field index configuration. At least one of the full-text index, field index, or scan index must be specified. Field index example:
        # ```
        # {
        #     "region": {
        #       "doc_value": true,
        #       "alias": "",
        #       "type": "text",
        #       "caseSensitive": false,
        #       "chn": false,
        #       "token": [","," ","\"","\"",";","=","(",")","[","]","{","}","?","@","<","&","/",":","\n","\t","\r"]
        #     },
        #     "end_time": {
        #       "doc_value": true,
        #       "alias": "",
        #       "type": "long"
        #     },
        #     "request_time": {
        #       "doc_value": true,
        #       "alias": "",
        #       "type": "double"
        #     }
        #   }
        # ```
        self.keys = keys
        # The full-text index configuration. At least one of the full-text index, field index, or scan index must be specified. Full-text index example:
        # ```
        # {
        #     "chn": false,
        #     "caseSensitive": false,
        #     "token":[","," ","\"","\"",";","=","(",")","[","]","{","}","?","@","<","&","/",":","\n","\t","\r"]
        # }
        # ```
        self.line = line
        # Specifies whether to enable LogReduce. After this feature is enabled, at most one of the whitelist and blacklist takes effect. Valid values:
        # - true: enables LogReduce.
        # - false: disables LogReduce. This is the default value.
        self.log_reduce = log_reduce
        # The blacklist for filtering LogReduce fields. This parameter takes effect only when LogReduce is enabled.
        self.log_reduce_black_list = log_reduce_black_list
        # The whitelist for filtering LogReduce fields. This parameter takes effect only when LogReduce is enabled.
        self.log_reduce_white_list = log_reduce_white_list
        # By default, the maximum length of a field value in Simple Log Service is 2,048 bytes (2 KB). To modify the maximum length of a field value, you can set the maximum length of a text field for analytics. Valid values: 64 to 16384. Unit: bytes.
        self.max_text_len = max_text_len
        # Specifies whether to enable the scan index. At least one of the full-text index, field index, or scan index must be specified.
        self.scan_index = scan_index

    def validate(self):
        if self.keys:
            for v1 in self.keys.values():
                 if v1:
                    v1.validate()
        if self.line:
            self.line.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['keys'] = {}
        if self.keys is not None:
            for k1, v1 in self.keys.items():
                result['keys'][k1] = v1.to_map() if v1 else None

        if self.line is not None:
            result['line'] = self.line.to_map()

        if self.log_reduce is not None:
            result['log_reduce'] = self.log_reduce

        if self.log_reduce_black_list is not None:
            result['log_reduce_black_list'] = self.log_reduce_black_list

        if self.log_reduce_white_list is not None:
            result['log_reduce_white_list'] = self.log_reduce_white_list

        if self.max_text_len is not None:
            result['max_text_len'] = self.max_text_len

        if self.scan_index is not None:
            result['scan_index'] = self.scan_index

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.keys = {}
        if m.get('keys') is not None:
            for k1, v1 in m.get('keys').items():
                temp_model = main_models.IndexKey()
                self.keys[k1] = temp_model.from_map(v1)

        if m.get('line') is not None:
            temp_model = main_models.IndexLine()
            self.line = temp_model.from_map(m.get('line'))

        if m.get('log_reduce') is not None:
            self.log_reduce = m.get('log_reduce')

        if m.get('log_reduce_black_list') is not None:
            self.log_reduce_black_list = m.get('log_reduce_black_list')

        if m.get('log_reduce_white_list') is not None:
            self.log_reduce_white_list = m.get('log_reduce_white_list')

        if m.get('max_text_len') is not None:
            self.max_text_len = m.get('max_text_len')

        if m.get('scan_index') is not None:
            self.scan_index = m.get('scan_index')

        return self

class IndexLine(DaraModel):
    def __init__(
        self,
        auto_key_detect: bool = None,
        auto_text_keys: List[str] = None,
        case_sensitive: bool = None,
        chn: bool = None,
        exclude_keys: List[str] = None,
        include_keys: List[str] = None,
        token: List[str] = None,
    ):
        # Specifies whether to enable automatic index discovery. After this feature is enabled, fields without indexes in logs are automatically discovered and added to auto_text_keys (automatically discovered indexed fields). The automatically discovered indexed fields are of the text type, have the statistical analysis feature enabled, and inherit the case sensitivity and token configurations from the full-text index.
        self.auto_key_detect = auto_key_detect
        # The automatically discovered indexed fields. The automatically discovered indexed fields are of the text type, have the statistical analysis feature enabled, and inherit the case sensitivity and token configurations from the full-text index. After automatic index discovery is disabled, the previously discovered indexes are retained unless this field is explicitly cleared.
        self.auto_text_keys = auto_text_keys
        # Specifies whether the index is case-sensitive. Default value: false.
        self.case_sensitive = case_sensitive
        # Specifies whether logs contain Chinese characters. Default value: false. After this feature is enabled, the write performance may decrease.
        self.chn = chn
        # The list of excluded fields. This parameter cannot be specified at the same time as include_keys.
        self.exclude_keys = exclude_keys
        # The list of included fields. This parameter cannot be specified at the same time as exclude_keys.
        self.include_keys = include_keys
        # The list of tokens. You can configure a token to specify the tokenization method for the field.
        # 
        # This parameter is required.
        self.token = token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_key_detect is not None:
            result['auto_key_detect'] = self.auto_key_detect

        if self.auto_text_keys is not None:
            result['auto_text_keys'] = self.auto_text_keys

        if self.case_sensitive is not None:
            result['caseSensitive'] = self.case_sensitive

        if self.chn is not None:
            result['chn'] = self.chn

        if self.exclude_keys is not None:
            result['exclude_keys'] = self.exclude_keys

        if self.include_keys is not None:
            result['include_keys'] = self.include_keys

        if self.token is not None:
            result['token'] = self.token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('auto_key_detect') is not None:
            self.auto_key_detect = m.get('auto_key_detect')

        if m.get('auto_text_keys') is not None:
            self.auto_text_keys = m.get('auto_text_keys')

        if m.get('caseSensitive') is not None:
            self.case_sensitive = m.get('caseSensitive')

        if m.get('chn') is not None:
            self.chn = m.get('chn')

        if m.get('exclude_keys') is not None:
            self.exclude_keys = m.get('exclude_keys')

        if m.get('include_keys') is not None:
            self.include_keys = m.get('include_keys')

        if m.get('token') is not None:
            self.token = m.get('token')

        return self

