# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_alb20200616 import models as main_models
from darabonba.model import DaraModel

class CreateRuleRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        direction: str = None,
        dry_run: bool = None,
        listener_id: str = None,
        priority: int = None,
        rule_actions: List[main_models.CreateRuleRequestRuleActions] = None,
        rule_conditions: List[main_models.CreateRuleRequestRuleConditions] = None,
        rule_name: str = None,
        tag: List[main_models.CreateRuleRequestTag] = None,
    ):
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the value, but you must make sure that the value is unique among different requests. The client token can contain only ASCII characters.
        # 
        # > If you do not set this parameter, the system automatically uses the **RequestId** of the API request as the **ClientToken**. The **RequestId** of each API request is different.
        self.client_token = client_token
        # The direction of the forwarding rule. Valid values:
        # 
        # - **Request** (default): matches and processes packets sent from clients to ALB.
        # 
        # - **Response**: matches and processes packets returned from backend server groups to ALB.
        # 
        # > ALB instances of Basic Edition do not support the **Response** type.
        self.direction = direction
        # Specifies whether to perform only a dry run. Valid values:
        # 
        # - **true**: performs only a dry run and does not create the forwarding rule. The system checks whether the required parameters are set, and validates the request format and service limits. If the request fails the dry run, an error message is returned. If the request passes the dry run, the `DryRunOperation` error code is returned.
        # 
        # - **false** (default): performs a dry run and sends the request. If the request passes the dry run, an `HTTP 2xx` status code is returned and the operation is performed.
        self.dry_run = dry_run
        # The ID of the listener on the Application Load Balancing (ALB) instance.
        # 
        # This parameter is required.
        self.listener_id = listener_id
        # The priority of the rule. Valid values: **1** to **10000**. A smaller value indicates a higher priority.
        # 
        # > The priority of each rule within the same listener must be unique.
        # 
        # This parameter is required.
        self.priority = priority
        # The list of forwarding rule actions.
        # 
        # This parameter is required.
        self.rule_actions = rule_actions
        # The list of forwarding rule conditions.
        # 
        # This parameter is required.
        self.rule_conditions = rule_conditions
        # The forwarding rule name. 
        # - Must be 2 to 128 characters in length.
        # - Must start with a letter, Chinese character, or digit. Can contain digits, periods (.), underscores (_), hyphens (-), and spaces.
        # 
        # This parameter is required.
        self.rule_name = rule_name
        # The list of tags.
        self.tag = tag

    def validate(self):
        if self.rule_actions:
            for v1 in self.rule_actions:
                 if v1:
                    v1.validate()
        if self.rule_conditions:
            for v1 in self.rule_conditions:
                 if v1:
                    v1.validate()
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.direction is not None:
            result['Direction'] = self.direction

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.listener_id is not None:
            result['ListenerId'] = self.listener_id

        if self.priority is not None:
            result['Priority'] = self.priority

        result['RuleActions'] = []
        if self.rule_actions is not None:
            for k1 in self.rule_actions:
                result['RuleActions'].append(k1.to_map() if k1 else None)

        result['RuleConditions'] = []
        if self.rule_conditions is not None:
            for k1 in self.rule_conditions:
                result['RuleConditions'].append(k1.to_map() if k1 else None)

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('ListenerId') is not None:
            self.listener_id = m.get('ListenerId')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        self.rule_actions = []
        if m.get('RuleActions') is not None:
            for k1 in m.get('RuleActions'):
                temp_model = main_models.CreateRuleRequestRuleActions()
                self.rule_actions.append(temp_model.from_map(k1))

        self.rule_conditions = []
        if m.get('RuleConditions') is not None:
            for k1 in m.get('RuleConditions'):
                temp_model = main_models.CreateRuleRequestRuleConditions()
                self.rule_conditions.append(temp_model.from_map(k1))

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.CreateRuleRequestTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class CreateRuleRequestTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. Can be up to 128 characters in length. Cannot start with `aliyun` or `acs:`. Cannot contain `http://` or `https://`.
        self.key = key
        # The tag value. Can be up to 128 characters in length. Cannot start with `aliyun` or `acs:`. Cannot contain `http://` or `https://`.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class CreateRuleRequestRuleConditions(DaraModel):
    def __init__(
        self,
        cookie_config: main_models.CreateRuleRequestRuleConditionsCookieConfig = None,
        header_config: main_models.CreateRuleRequestRuleConditionsHeaderConfig = None,
        host_config: main_models.CreateRuleRequestRuleConditionsHostConfig = None,
        method_config: main_models.CreateRuleRequestRuleConditionsMethodConfig = None,
        path_config: main_models.CreateRuleRequestRuleConditionsPathConfig = None,
        query_string_config: main_models.CreateRuleRequestRuleConditionsQueryStringConfig = None,
        response_header_config: main_models.CreateRuleRequestRuleConditionsResponseHeaderConfig = None,
        response_status_code_config: main_models.CreateRuleRequestRuleConditionsResponseStatusCodeConfig = None,
        source_ip_config: main_models.CreateRuleRequestRuleConditionsSourceIpConfig = None,
        type: str = None,
    ):
        # The cookie configuration.
        self.cookie_config = cookie_config
        # The header field configuration.
        self.header_config = header_config
        # The host configuration.
        self.host_config = host_config
        # The request method configuration.
        self.method_config = method_config
        # The forwarding path configuration.
        self.path_config = path_config
        # The query string configuration.
        self.query_string_config = query_string_config
        # The header condition configuration.
        self.response_header_config = response_header_config
        # The response status code configuration.
        self.response_status_code_config = response_status_code_config
        # The source IP-based service traffic matching configuration. Required and valid only when **Type** is set to **SourceIP**.
        self.source_ip_config = source_ip_config
        # The forwarding rule type. Valid values:
        # 
        # - **Host**: Host.
        # 
        # - **Path**: Path.
        # 
        # - **Header**: HTTP header fields.
        # 
        # - **QueryString**: Query string.
        # 
        # - **Method**: Request method.
        # 
        # - **Cookie**: Cookie.
        # 
        # - **SourceIp**: Source IP address.
        # 
        # - **ResponseHeader**: Response HTTP header fields.
        # 
        # - **ResponseStatusCode**: Response status code.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        if self.cookie_config:
            self.cookie_config.validate()
        if self.header_config:
            self.header_config.validate()
        if self.host_config:
            self.host_config.validate()
        if self.method_config:
            self.method_config.validate()
        if self.path_config:
            self.path_config.validate()
        if self.query_string_config:
            self.query_string_config.validate()
        if self.response_header_config:
            self.response_header_config.validate()
        if self.response_status_code_config:
            self.response_status_code_config.validate()
        if self.source_ip_config:
            self.source_ip_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cookie_config is not None:
            result['CookieConfig'] = self.cookie_config.to_map()

        if self.header_config is not None:
            result['HeaderConfig'] = self.header_config.to_map()

        if self.host_config is not None:
            result['HostConfig'] = self.host_config.to_map()

        if self.method_config is not None:
            result['MethodConfig'] = self.method_config.to_map()

        if self.path_config is not None:
            result['PathConfig'] = self.path_config.to_map()

        if self.query_string_config is not None:
            result['QueryStringConfig'] = self.query_string_config.to_map()

        if self.response_header_config is not None:
            result['ResponseHeaderConfig'] = self.response_header_config.to_map()

        if self.response_status_code_config is not None:
            result['ResponseStatusCodeConfig'] = self.response_status_code_config.to_map()

        if self.source_ip_config is not None:
            result['SourceIpConfig'] = self.source_ip_config.to_map()

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CookieConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleConditionsCookieConfig()
            self.cookie_config = temp_model.from_map(m.get('CookieConfig'))

        if m.get('HeaderConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleConditionsHeaderConfig()
            self.header_config = temp_model.from_map(m.get('HeaderConfig'))

        if m.get('HostConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleConditionsHostConfig()
            self.host_config = temp_model.from_map(m.get('HostConfig'))

        if m.get('MethodConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleConditionsMethodConfig()
            self.method_config = temp_model.from_map(m.get('MethodConfig'))

        if m.get('PathConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleConditionsPathConfig()
            self.path_config = temp_model.from_map(m.get('PathConfig'))

        if m.get('QueryStringConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleConditionsQueryStringConfig()
            self.query_string_config = temp_model.from_map(m.get('QueryStringConfig'))

        if m.get('ResponseHeaderConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleConditionsResponseHeaderConfig()
            self.response_header_config = temp_model.from_map(m.get('ResponseHeaderConfig'))

        if m.get('ResponseStatusCodeConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleConditionsResponseStatusCodeConfig()
            self.response_status_code_config = temp_model.from_map(m.get('ResponseStatusCodeConfig'))

        if m.get('SourceIpConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleConditionsSourceIpConfig()
            self.source_ip_config = temp_model.from_map(m.get('SourceIpConfig'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class CreateRuleRequestRuleConditionsSourceIpConfig(DaraModel):
    def __init__(
        self,
        values: List[str] = None,
    ):
        # The list of source IP-based service traffic matching conditions.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

class CreateRuleRequestRuleConditionsResponseStatusCodeConfig(DaraModel):
    def __init__(
        self,
        values: List[str] = None,
    ):
        # The list of response status codes.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

class CreateRuleRequestRuleConditionsResponseHeaderConfig(DaraModel):
    def __init__(
        self,
        key: str = None,
        values: List[str] = None,
    ):
        # The header field key.
        # - Must be 1 to 40 characters in length.
        # - Supports lowercase letters a to z, digits, hyphens (-), and underscores (_).
        # - Does not support Cookie and Host.
        self.key = key
        # The list of header field values.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

class CreateRuleRequestRuleConditionsQueryStringConfig(DaraModel):
    def __init__(
        self,
        values: List[main_models.CreateRuleRequestRuleConditionsQueryStringConfigValues] = None,
    ):
        # The list of query strings.
        self.values = values

    def validate(self):
        if self.values:
            for v1 in self.values:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Values'] = []
        if self.values is not None:
            for k1 in self.values:
                result['Values'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.values = []
        if m.get('Values') is not None:
            for k1 in m.get('Values'):
                temp_model = main_models.CreateRuleRequestRuleConditionsQueryStringConfigValues()
                self.values.append(temp_model.from_map(k1))

        return self

class CreateRuleRequestRuleConditionsQueryStringConfigValues(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The query string key.
        # 
        # - Must be 1 to 100 characters in length.
        # - Supports visible characters, wildcard asterisks (*), and half-width question marks (?). Letters must be lowercase. Does not support spaces or the following characters: `#[]{}\|<>&"`.
        self.key = key
        # The query string value.
        # 
        # - Must be 1 to 128 characters in length.
        # - Supports lowercase letters, visible characters, wildcard asterisks (*), and half-width question marks (?). Does not support spaces or the following characters: `#[]{}\|<>&"`.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class CreateRuleRequestRuleConditionsPathConfig(DaraModel):
    def __init__(
        self,
        values: List[str] = None,
    ):
        # The list of forwarding paths.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

class CreateRuleRequestRuleConditionsMethodConfig(DaraModel):
    def __init__(
        self,
        values: List[str] = None,
    ):
        # The list of request methods.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

class CreateRuleRequestRuleConditionsHostConfig(DaraModel):
    def __init__(
        self,
        values: List[str] = None,
    ):
        # The list of hostnames.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

class CreateRuleRequestRuleConditionsHeaderConfig(DaraModel):
    def __init__(
        self,
        key: str = None,
        values: List[str] = None,
    ):
        # The header field key.
        # 
        # - Supports 1 to 40 characters.
        # - Supports lowercase letters a to z, digits, hyphens (-), and underscores (_).
        # - Does not support Cookie and Host.
        self.key = key
        # The list of header field values.
        self.values = values

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

class CreateRuleRequestRuleConditionsCookieConfig(DaraModel):
    def __init__(
        self,
        values: List[main_models.CreateRuleRequestRuleConditionsCookieConfigValues] = None,
    ):
        # The list of cookie values.
        self.values = values

    def validate(self):
        if self.values:
            for v1 in self.values:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Values'] = []
        if self.values is not None:
            for k1 in self.values:
                result['Values'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.values = []
        if m.get('Values') is not None:
            for k1 in m.get('Values'):
                temp_model = main_models.CreateRuleRequestRuleConditionsCookieConfigValues()
                self.values.append(temp_model.from_map(k1))

        return self

class CreateRuleRequestRuleConditionsCookieConfigValues(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The cookie key.
        # - Must be 1 to 100 characters in length.
        # - Supports visible characters, the asterisk (*) wildcard, and the half-width question mark (?). Letters must be lowercase.
        # - Does not support spaces or the following characters: `;#[]{}\|<>&"`.
        self.key = key
        # The cookie value.
        # - Must be 1 to 100 characters in length.
        # - Supports visible characters, the asterisk (*) wildcard, and the half-width question mark (?). Letters must be lowercase.
        # - Does not support spaces or the following characters: `;#[]{}\|<>&"`.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class CreateRuleRequestRuleActions(DaraModel):
    def __init__(
        self,
        cors_config: main_models.CreateRuleRequestRuleActionsCorsConfig = None,
        fixed_response_config: main_models.CreateRuleRequestRuleActionsFixedResponseConfig = None,
        forward_group_config: main_models.CreateRuleRequestRuleActionsForwardGroupConfig = None,
        insert_header_config: main_models.CreateRuleRequestRuleActionsInsertHeaderConfig = None,
        order: int = None,
        redirect_config: main_models.CreateRuleRequestRuleActionsRedirectConfig = None,
        remove_header_config: main_models.CreateRuleRequestRuleActionsRemoveHeaderConfig = None,
        rewrite_config: main_models.CreateRuleRequestRuleActionsRewriteConfig = None,
        traffic_limit_config: main_models.CreateRuleRequestRuleActionsTrafficLimitConfig = None,
        traffic_mirror_config: main_models.CreateRuleRequestRuleActionsTrafficMirrorConfig = None,
        type: str = None,
    ):
        # The CORS configuration.
        self.cors_config = cors_config
        # The fixed response content configuration.
        self.fixed_response_config = fixed_response_config
        # The list of destination server groups to which requests are forwarded. You can add up to five destination server groups in a forwarding rule.
        self.forward_group_config = forward_group_config
        # The configuration for inserting an HTTP header.
        self.insert_header_config = insert_header_config
        # The execution order of the forwarding rule action. Valid values: **1** to **50000**. Actions are executed in ascending order of their values. The value cannot be empty and must be unique.
        # 
        # This parameter is required.
        self.order = order
        # The redirect configuration.
        # > For the parameters in **RedirectConfig**, you cannot use default values for all parameters except **HttpCode**.
        self.redirect_config = redirect_config
        # The configuration for removing an HTTP header.
        self.remove_header_config = remove_header_config
        # The rewrite configuration.
        # > If multiple actions are configured in the same forwarding rule, the **RewriteConfig** action must be used together with the **ForwardGroup** action type.
        self.rewrite_config = rewrite_config
        # The traffic throttling configuration.
        self.traffic_limit_config = traffic_limit_config
        # The traffic mirroring configuration.
        self.traffic_mirror_config = traffic_mirror_config
        # The action type. Valid values:
        # 
        # - **ForwardGroup**: forward requests to multiple virtual services.
        # 
        # - **Redirect**: redirect requests.
        # 
        # - **FixedResponse**: return a fixed response.
        # 
        # - **Rewrite**: rewrite requests.
        # 
        # - **InsertHeader**: insert an HTTP header.
        # 
        # - **RemoveHeader**: delete an HTTP header.
        # 
        # - **TrafficLimit**: limit traffic.
        # 
        # - **TrafficMirror**: mirror traffic.
        # 
        # - **Cors**: configure cross-origin resource sharing (CORS).
        # 
        # > A forwarding rule must contain at least one **ForwardGroup**, **Redirect**, or **FixedResponse** action. If it is used together with other action types, it must be executed last.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        if self.cors_config:
            self.cors_config.validate()
        if self.fixed_response_config:
            self.fixed_response_config.validate()
        if self.forward_group_config:
            self.forward_group_config.validate()
        if self.insert_header_config:
            self.insert_header_config.validate()
        if self.redirect_config:
            self.redirect_config.validate()
        if self.remove_header_config:
            self.remove_header_config.validate()
        if self.rewrite_config:
            self.rewrite_config.validate()
        if self.traffic_limit_config:
            self.traffic_limit_config.validate()
        if self.traffic_mirror_config:
            self.traffic_mirror_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cors_config is not None:
            result['CorsConfig'] = self.cors_config.to_map()

        if self.fixed_response_config is not None:
            result['FixedResponseConfig'] = self.fixed_response_config.to_map()

        if self.forward_group_config is not None:
            result['ForwardGroupConfig'] = self.forward_group_config.to_map()

        if self.insert_header_config is not None:
            result['InsertHeaderConfig'] = self.insert_header_config.to_map()

        if self.order is not None:
            result['Order'] = self.order

        if self.redirect_config is not None:
            result['RedirectConfig'] = self.redirect_config.to_map()

        if self.remove_header_config is not None:
            result['RemoveHeaderConfig'] = self.remove_header_config.to_map()

        if self.rewrite_config is not None:
            result['RewriteConfig'] = self.rewrite_config.to_map()

        if self.traffic_limit_config is not None:
            result['TrafficLimitConfig'] = self.traffic_limit_config.to_map()

        if self.traffic_mirror_config is not None:
            result['TrafficMirrorConfig'] = self.traffic_mirror_config.to_map()

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CorsConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleActionsCorsConfig()
            self.cors_config = temp_model.from_map(m.get('CorsConfig'))

        if m.get('FixedResponseConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleActionsFixedResponseConfig()
            self.fixed_response_config = temp_model.from_map(m.get('FixedResponseConfig'))

        if m.get('ForwardGroupConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleActionsForwardGroupConfig()
            self.forward_group_config = temp_model.from_map(m.get('ForwardGroupConfig'))

        if m.get('InsertHeaderConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleActionsInsertHeaderConfig()
            self.insert_header_config = temp_model.from_map(m.get('InsertHeaderConfig'))

        if m.get('Order') is not None:
            self.order = m.get('Order')

        if m.get('RedirectConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleActionsRedirectConfig()
            self.redirect_config = temp_model.from_map(m.get('RedirectConfig'))

        if m.get('RemoveHeaderConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleActionsRemoveHeaderConfig()
            self.remove_header_config = temp_model.from_map(m.get('RemoveHeaderConfig'))

        if m.get('RewriteConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleActionsRewriteConfig()
            self.rewrite_config = temp_model.from_map(m.get('RewriteConfig'))

        if m.get('TrafficLimitConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleActionsTrafficLimitConfig()
            self.traffic_limit_config = temp_model.from_map(m.get('TrafficLimitConfig'))

        if m.get('TrafficMirrorConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleActionsTrafficMirrorConfig()
            self.traffic_mirror_config = temp_model.from_map(m.get('TrafficMirrorConfig'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class CreateRuleRequestRuleActionsTrafficMirrorConfig(DaraModel):
    def __init__(
        self,
        mirror_group_config: main_models.CreateRuleRequestRuleActionsTrafficMirrorConfigMirrorGroupConfig = None,
        target_type: str = None,
    ):
        # The configuration for mirroring traffic to a server group.
        self.mirror_group_config = mirror_group_config
        # The target type for traffic mirroring. Valid values:
        # - **ForwardGroupMirror**: mirrors traffic to a server group.
        self.target_type = target_type

    def validate(self):
        if self.mirror_group_config:
            self.mirror_group_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mirror_group_config is not None:
            result['MirrorGroupConfig'] = self.mirror_group_config.to_map()

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MirrorGroupConfig') is not None:
            temp_model = main_models.CreateRuleRequestRuleActionsTrafficMirrorConfigMirrorGroupConfig()
            self.mirror_group_config = temp_model.from_map(m.get('MirrorGroupConfig'))

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        return self

class CreateRuleRequestRuleActionsTrafficMirrorConfigMirrorGroupConfig(DaraModel):
    def __init__(
        self,
        server_group_tuples: List[main_models.CreateRuleRequestRuleActionsTrafficMirrorConfigMirrorGroupConfigServerGroupTuples] = None,
    ):
        # The configuration for mirroring traffic to a server group.
        self.server_group_tuples = server_group_tuples

    def validate(self):
        if self.server_group_tuples:
            for v1 in self.server_group_tuples:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ServerGroupTuples'] = []
        if self.server_group_tuples is not None:
            for k1 in self.server_group_tuples:
                result['ServerGroupTuples'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.server_group_tuples = []
        if m.get('ServerGroupTuples') is not None:
            for k1 in m.get('ServerGroupTuples'):
                temp_model = main_models.CreateRuleRequestRuleActionsTrafficMirrorConfigMirrorGroupConfigServerGroupTuples()
                self.server_group_tuples.append(temp_model.from_map(k1))

        return self

class CreateRuleRequestRuleActionsTrafficMirrorConfigMirrorGroupConfigServerGroupTuples(DaraModel):
    def __init__(
        self,
        server_group_id: str = None,
    ):
        # The ID of the server group.
        self.server_group_id = server_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.server_group_id is not None:
            result['ServerGroupId'] = self.server_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ServerGroupId') is not None:
            self.server_group_id = m.get('ServerGroupId')

        return self

class CreateRuleRequestRuleActionsTrafficLimitConfig(DaraModel):
    def __init__(
        self,
        per_ip_qps: int = None,
        qps: int = None,
    ):
        # The number of queries per second from a single IP address. Valid values: **1** to **1000000**.
        # > If the **QPS** parameter is also configured, the value of **PerIpQps** must be less than the value of **QPS**.
        self.per_ip_qps = per_ip_qps
        # The number of queries per second (QPS). Valid values: **1** to **1000000**.
        self.qps = qps

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.per_ip_qps is not None:
            result['PerIpQps'] = self.per_ip_qps

        if self.qps is not None:
            result['QPS'] = self.qps

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PerIpQps') is not None:
            self.per_ip_qps = m.get('PerIpQps')

        if m.get('QPS') is not None:
            self.qps = m.get('QPS')

        return self

class CreateRuleRequestRuleActionsRewriteConfig(DaraModel):
    def __init__(
        self,
        host: str = None,
        path: str = None,
        query: str = None,
    ):
        # The destination host for the internal rewrite. Valid values:
        # - **${host}** (default): This value cannot be concatenated with other characters.
        # - Other values: The character format requirements are as follows:
        #     - The hostname must be 3 to 256 characters in length and can contain lowercase letters, digits, hyphens (-), periods (.), asterisks (*), equal signs (=), tildes (~), underscores (_), plus signs (+), backslashes (\), carets (^), exclamation marks (!), dollar signs ($), ampersands (&), vertical bars (|), parentheses (()), square brackets ([]), and question marks (?).
        #     - The hostname must contain at least one period (.), and the period (.) cannot be at the beginning or end.
        #     - The rightmost domain label can contain only letters and wildcards, and cannot contain digits or hyphens (-). The leftmost `domainlabel` can be an asterisk (*).
        #     - A hyphen (-) cannot be at the beginning or end of other domain labels. Asterisks (*) and question marks (?) can appear anywhere in a domain label.
        self.host = host
        # The path to which requests are redirected. Valid values:
        # - **${path}** (default): You can reference **${host}**, **${protocol}**, and **${port}**. Each variable can appear at most once. These variables can be used together or concatenated with strings within the allowed character set listed below.
        # - Other values: The character set and format requirements are as follows:
        #     - The path must be 1 to 256 characters in length and is case-sensitive. Asterisks (*) and question marks (?) are supported as wildcards.
        #     - The path must start with a forward slash (/) and can contain letters, digits, and the following special characters: `$-_.+/&~@:\"*?`. The following characters are not supported: `"`, `%`, `#`, `;`, `!`, `(`, `)`, `[`, `]`, `^`, `,`, and `\`. Asterisks (*) and question marks (?) are also supported.
        self.path = path
        # The query string for the internal rewrite. Valid values:
        # - **${query}** (default): You can reference **${host}**, **${protocol}**, and **${port}**. Each variable can appear at most once. These variables can be used together or concatenated with strings within the allowed character set listed below.
        # - Other values: The character set and format requirements are as follows:
        #     - The query string must be 1 to 128 characters in length.
        #     - Visible characters are supported. Spaces and ``#[]{}\|<>"`` are not supported. Letters must be lowercase.
        self.query = query

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.host is not None:
            result['Host'] = self.host

        if self.path is not None:
            result['Path'] = self.path

        if self.query is not None:
            result['Query'] = self.query

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Host') is not None:
            self.host = m.get('Host')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        return self

class CreateRuleRequestRuleActionsRemoveHeaderConfig(DaraModel):
    def __init__(
        self,
        key: str = None,
    ):
        # The name of the header to remove. The name must be 1 to 40 characters in length and can contain letters, digits, underscores (_), and hyphens (-). Header names in RemoveHeader must be unique.
        # - Request direction (when Direction is set to Request): You cannot set the header name to any of the following fields (case-insensitive): `slb-id`, `slb-ip`, `x-forwarded-for`, `x-forwarded-proto`, `x-forwarded-eip`, `x-forwarded-port`, `x-forwarded-client-srcport`, `connection`, `upgrade`, `content-length`, `transfer-encoding`, `keep-alive`, `te`, `host`, `cookie`, `remoteip`, `authority`, and `x-forwarded-host`.
        # - Response direction (when Direction is set to Response): You cannot set the header name to any of the following fields (case-insensitive): `connection`, `upgrade`, `content-length`, and `transfer-encoding`.
        self.key = key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        return self

class CreateRuleRequestRuleActionsRedirectConfig(DaraModel):
    def __init__(
        self,
        host: str = None,
        http_code: str = None,
        path: str = None,
        port: str = None,
        protocol: str = None,
        query: str = None,
    ):
        # The host to which requests are redirected. Valid values:
        # - **${host}** (default): If this value is used, it cannot be concatenated with other characters.
        # - Other values: The character set and format requirements are as follows:
        #     - The hostname must be 3 to 256 characters in length and can contain lowercase letters, digits, hyphens (-), periods (.), asterisks (*), equal signs (=), tildes (~), underscores (_), plus signs (+), backslashes (\), carets (^), exclamation marks (!), dollar signs ($), ampersands (&), vertical bars (|), parentheses (()), square brackets ([]), and question marks (?).
        #     - The hostname must contain at least one period (.), and the period (.) cannot be at the beginning or end.
        #     - The rightmost domain label can contain only letters and wildcards, and cannot contain digits or hyphens (-). The leftmost `domainlabel` can be an asterisk (*).
        #     - A hyphen (-) cannot be at the beginning or end of other domain labels.
        #     - Asterisks (*) and question marks (?) can appear anywhere in a domain label.
        self.host = host
        # The HTTP status code for the redirect. Valid values: **301**, **302**, **303**, **307**, and **308**.
        self.http_code = http_code
        # The path to which requests are redirected. Valid values:
        # - **${path}** (default): You can reference **${host}**, **${protocol}**, and **${port}**. Each variable can appear at most once. These variables can be used together or concatenated with strings within the allowed character set listed below.
        # - Other values: The character set and format requirements are as follows:
        #     - The path must be 1 to 256 characters in length and is case-sensitive. Asterisks (*) and question marks (?) are supported as wildcards.
        #     - The path must start with a forward slash (/) and can contain letters, digits, and the following special characters: `$-_.+/&~@:\"*?`. The following characters are not supported: `"`, `%`, `#`, `;`, `!`, `(`, `)`, `[`, `]`, `^`, `,`, and `\`. Asterisks (*) and question marks (?) are also supported.
        self.path = path
        # The port to which requests are redirected. Valid values:
        # - **${port}** (default): This value cannot be used together with other characters.
        # - Other values: **1** to **63335**.
        self.port = port
        # The protocol to which requests are redirected. Valid values:
        # - **${protocol}** (default): This value can only be used independently and cannot be modified or concatenated with other characters.
        # - **HTTP**
        # - **HTTPS**
        # > 
        # > - HTTPS listeners support redirection only to the HTTPS protocol.
        # > - HTTP listeners support redirection to both HTTP and HTTPS protocols.
        self.protocol = protocol
        # The query string to which requests are redirected. Valid values:
        # - **${query}** (default): You can reference **${host}**, **${protocol}**, and **${port}**. Each variable can appear at most once. These variables can be used together or concatenated with strings within the allowed character set listed below.
        # - Other values: The character set and format requirements are as follows:
        #     - The query string must be 1 to 128 characters in length.
        #     - Visible characters are supported. Spaces and ``#[]{}\|<>"`` are not supported. Letters must be lowercase.
        self.query = query

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.host is not None:
            result['Host'] = self.host

        if self.http_code is not None:
            result['HttpCode'] = self.http_code

        if self.path is not None:
            result['Path'] = self.path

        if self.port is not None:
            result['Port'] = self.port

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.query is not None:
            result['Query'] = self.query

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Host') is not None:
            self.host = m.get('Host')

        if m.get('HttpCode') is not None:
            self.http_code = m.get('HttpCode')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        return self

class CreateRuleRequestRuleActionsInsertHeaderConfig(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
        value_type: str = None,
    ):
        # The name of the header to insert. The name must be 1 to 40 characters in length and can contain letters, digits, underscores (_), and hyphens (-). Header names in **InsertHeaderConfig** must be unique.
        # > You cannot set the header name to any of the following fields (case-insensitive): `slb-id`, `slb-ip`, `x-forwarded-for`, `x-forwarded-proto`, `x-forwarded-eip`, `x-forwarded-port`, `x-forwarded-client-srcport`, `connection`, `upgrade`, `content-length`, `transfer-encoding`, `keep-alive`, `te`, `host`, `cookie`, `remoteip`, `authority`, and `x-forwarded-host`.
        self.key = key
        # The value of the header to insert.
        # - If **ValueType** is set to **SystemDefined**, valid values are:
        #     - **ClientSrcPort**: the client port.
        #     - **ClientSrcIp**: the client IP address.
        #     - **Protocol**: the protocol used by the client request (HTTP or HTTPS).
        #     - **SLBId**: the instance ID of the application load balancing instance.
        #     - **SLBPort**: the listener port of the application load balancing instance.
        # - If **ValueType** is set to **UserDefined**, you can customize the header value. The value must be 1 to 128 characters in length and can contain asterisks (*), question marks (?), and printable ASCII characters whose ASCII values are `ch >= 32 && ch < 127`. Double quotation marks (") are not supported. The value cannot start or end with a space, and cannot end with a backslash (\).
        # - If **ValueType** is set to **ReferenceHeader**, you can reference a field in the request header. The value must be 1 to 128 characters in length and can contain lowercase letters, digits, hyphens (-), and underscores (_).
        self.value = value
        # The content type of the header field. Valid values:
        # - **UserDefined**: a custom header value.
        # - **ReferenceHeader**: a referenced value from a field in the request header.
        # - **SystemDefined**: a system-defined header value.
        self.value_type = value_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        if self.value_type is not None:
            result['ValueType'] = self.value_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        if m.get('ValueType') is not None:
            self.value_type = m.get('ValueType')

        return self

class CreateRuleRequestRuleActionsForwardGroupConfig(DaraModel):
    def __init__(
        self,
        server_group_sticky_session: main_models.CreateRuleRequestRuleActionsForwardGroupConfigServerGroupStickySession = None,
        server_group_tuples: List[main_models.CreateRuleRequestRuleActionsForwardGroupConfigServerGroupTuples] = None,
    ):
        # The session persistence configuration across server groups.
        self.server_group_sticky_session = server_group_sticky_session
        # The list of destination server groups to which requests are forwarded. You can add up to five destination server groups in a forwarding rule.
        self.server_group_tuples = server_group_tuples

    def validate(self):
        if self.server_group_sticky_session:
            self.server_group_sticky_session.validate()
        if self.server_group_tuples:
            for v1 in self.server_group_tuples:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.server_group_sticky_session is not None:
            result['ServerGroupStickySession'] = self.server_group_sticky_session.to_map()

        result['ServerGroupTuples'] = []
        if self.server_group_tuples is not None:
            for k1 in self.server_group_tuples:
                result['ServerGroupTuples'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ServerGroupStickySession') is not None:
            temp_model = main_models.CreateRuleRequestRuleActionsForwardGroupConfigServerGroupStickySession()
            self.server_group_sticky_session = temp_model.from_map(m.get('ServerGroupStickySession'))

        self.server_group_tuples = []
        if m.get('ServerGroupTuples') is not None:
            for k1 in m.get('ServerGroupTuples'):
                temp_model = main_models.CreateRuleRequestRuleActionsForwardGroupConfigServerGroupTuples()
                self.server_group_tuples.append(temp_model.from_map(k1))

        return self

class CreateRuleRequestRuleActionsForwardGroupConfigServerGroupTuples(DaraModel):
    def __init__(
        self,
        server_group_id: str = None,
        weight: int = None,
    ):
        # The destination server group to which requests are forwarded.
        self.server_group_id = server_group_id
        # The weight. A greater value indicates a higher weight, which means that more requests are forwarded to the server group. Valid values: **0** to **100**.
        # - If only one destination server group is specified and the weight is not specified, the default value is **100**.
        # - If more than one destination server group is specified, you must specify the weight for each server group.
        self.weight = weight

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.server_group_id is not None:
            result['ServerGroupId'] = self.server_group_id

        if self.weight is not None:
            result['Weight'] = self.weight

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ServerGroupId') is not None:
            self.server_group_id = m.get('ServerGroupId')

        if m.get('Weight') is not None:
            self.weight = m.get('Weight')

        return self

class CreateRuleRequestRuleActionsForwardGroupConfigServerGroupStickySession(DaraModel):
    def __init__(
        self,
        enabled: bool = None,
        timeout: int = None,
    ):
        # Specifies whether to enable session persistence. Valid values:
        # - **true**: enables session persistence.
        # - **false** (default): disables session persistence.
        self.enabled = enabled
        # The timeout period. Unit: seconds. Valid values: **1** to **86400**. Default value: **1000**.
        self.timeout = timeout

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.timeout is not None:
            result['Timeout'] = self.timeout

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('Timeout') is not None:
            self.timeout = m.get('Timeout')

        return self

class CreateRuleRequestRuleActionsFixedResponseConfig(DaraModel):
    def __init__(
        self,
        content: str = None,
        content_type: str = None,
        http_code: str = None,
    ):
        # The fixed content to return. The maximum size is 1 KB. Only ASCII characters are supported.
        self.content = content
        # The format of the fixed content to return. Valid values: **text/plain**, **text/css**, **text/html**, **application/javascript**, and **application/json**.
        self.content_type = content_type
        # The HTTP status code to return. Only numeric strings in the format of **2xx**, **4xx**, or **5xx** are supported, where **x** represents any digit.
        self.http_code = http_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.content_type is not None:
            result['ContentType'] = self.content_type

        if self.http_code is not None:
            result['HttpCode'] = self.http_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('ContentType') is not None:
            self.content_type = m.get('ContentType')

        if m.get('HttpCode') is not None:
            self.http_code = m.get('HttpCode')

        return self

class CreateRuleRequestRuleActionsCorsConfig(DaraModel):
    def __init__(
        self,
        allow_credentials: str = None,
        allow_headers: List[str] = None,
        allow_methods: List[str] = None,
        allow_origin: List[str] = None,
        expose_headers: List[str] = None,
        max_age: int = None,
    ):
        # Specifies whether to allow credentials. Valid values:
        # 
        # - **on**: yes.
        # - **off**: no.
        self.allow_credentials = allow_credentials
        # The list of allowed cross-origin headers.
        self.allow_headers = allow_headers
        # The allowed HTTP methods for cross-origin requests.
        self.allow_methods = allow_methods
        # The list of allowed origins. You can specify a single asterisk (`*`) or one or more values.
        # - Each value must start with `http://` or `https://`, followed by a valid domain name or a first-level wildcard domain name (example: `http://*.test.abc.example.com`).
        # - You can omit the port or specify a port in the range of **1** to **65535**.
        self.allow_origin = allow_origin
        # The list of exposed headers.
        self.expose_headers = expose_headers
        # The maximum cache time for preflight requests in the browser. Unit: seconds.
        # 
        # Valid values: **-1** to **172800**.
        self.max_age = max_age

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_credentials is not None:
            result['AllowCredentials'] = self.allow_credentials

        if self.allow_headers is not None:
            result['AllowHeaders'] = self.allow_headers

        if self.allow_methods is not None:
            result['AllowMethods'] = self.allow_methods

        if self.allow_origin is not None:
            result['AllowOrigin'] = self.allow_origin

        if self.expose_headers is not None:
            result['ExposeHeaders'] = self.expose_headers

        if self.max_age is not None:
            result['MaxAge'] = self.max_age

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowCredentials') is not None:
            self.allow_credentials = m.get('AllowCredentials')

        if m.get('AllowHeaders') is not None:
            self.allow_headers = m.get('AllowHeaders')

        if m.get('AllowMethods') is not None:
            self.allow_methods = m.get('AllowMethods')

        if m.get('AllowOrigin') is not None:
            self.allow_origin = m.get('AllowOrigin')

        if m.get('ExposeHeaders') is not None:
            self.expose_headers = m.get('ExposeHeaders')

        if m.get('MaxAge') is not None:
            self.max_age = m.get('MaxAge')

        return self

