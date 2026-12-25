# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BindAxbRequest(DaraModel):
    def __init__(
        self,
        asrmodel_id: str = None,
        asrstatus: bool = None,
        call_display_type: int = None,
        call_restrict: str = None,
        call_timeout: int = None,
        dtmf_config: str = None,
        expect_city: str = None,
        expiration: str = None,
        is_recording_enabled: bool = None,
        out_id: str = None,
        out_order_id: str = None,
        owner_id: int = None,
        phone_no_a: str = None,
        phone_no_b: str = None,
        phone_no_x: str = None,
        pool_key: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        ring_config: str = None,
    ):
        # The ID of the ASR model. Valid values:
        # 
        # - 7ee372834d2f4cc7ac0d0ab2d0ae1aac: General-Telephone-Mandarin Chinese model ID.
        # 
        # - 9b4afe3d224e4fa3bf963697113e2f77: General-Telephone-Cantonese model ID.
        # 
        # - 3655a6cb94764145a1f9a38a3c3b3b4b: General-Telephone-Regional Accent model ID.
        self.asrmodel_id = asrmodel_id
        # Specifies whether to enable the Automatic Speech Recognition (ASR) feature. Valid values:
        # 
        # - **false**: Disables the ASR feature. This is the default value.
        # - **true**: Enables the ASR feature.
        # 
        # > After you enable this feature, speech in a call can be converted to text. You can obtain the text content along with the recording file. You can download the speech-to-text results in the call records. The text results are billed at CNY 0.060 per minute.
        self.asrstatus = asrstatus
        # The number display logic in the binding relationship. Set the value to **1**, which indicates that both the caller and the callee see the intermediate Number X.
        # 
        # > Due to carrier regulatory restrictions, the setting to display the real number during a call does not take effect.
        self.call_display_type = call_display_type
        # The status of the single call restriction. Valid values:
        # 
        # - **CONTROL_AX_DISABLE**: Number A cannot call Number X.
        # - **CONTROL_BX_DISABLE**: Number B cannot call Number X.
        self.call_restrict = call_restrict
        # The ringback duration. Unit: seconds. Valid values: 5 to 20.
        self.call_timeout = call_timeout
        # The Dual-Tone Multi-Frequency (DTMF) key configuration. This parameter is used when binding an AXB intermediate number. You can configure the following items:
        # - endCallIvrPhoneNo: The playback target, Number A or Number B.
        # - waitingDtmfTime: The maximum waiting duration after the first audio file is played. The maximum duration is 30 seconds.
        # - maxLoop  dtmf: The maximum number of times the first audio file is looped when the key press does not match. The maximum number of loops is 5.
        # - step1File: The name of the first audio file.
        # - step2File: The name of the second audio file.
        # - validKey: The valid key values. For example, 1,2 allows only two valid key values, separated by a comma (,).
        # - waitingEndCall: The carrier hang-up waiting duration. The maximum waiting duration is 10 seconds.
        self.dtmf_config = dtmf_config
        # The specified city for selecting Number X.
        # 
        # > - If the specified number pool does not have a Number X in the specified city, or if the **ExpectCity** parameter is not specified, the system randomly assigns a number from another city in the specified number pool as Number X.
        # > - If the Number X allocation mode is set to **strict match mode**, the system assigns a number from the city to which Number A belongs by default. If no number is available in that city, the binding fails. For more information about the number allocation mode, see [Configure a number pool](https://www.alibabacloud.com/help/en/pnp/user-guide/manage-phone-number-pools#section-st9-xl1-l3c).
        self.expect_city = expect_city
        # The expiration time of the number binding.
        # 
        # > - The expiration time must be at least 1 minute later than the current binding time, accurate to seconds.
        # >- You can manually unbind the numbers at any time before the binding expires.
        # >- If you unbind the numbers during an active call, the current call is not affected.
        # 
        # This parameter is required.
        self.expiration = expiration
        # Specifies whether to enable the call recording feature. Valid values:
        # 
        # - **true**: Enables call recording.
        # - **false**: Disables call recording. This is the default value.
        # 
        # > After you enable the call recording feature, you can play and download voice files in the call records. Recording files are billed at CNY 0.010 per minute.
        self.is_recording_enabled = is_recording_enabled
        # The external business extension field. This parameter is returned in the receipt message of the call record.
        self.out_id = out_id
        # The external business ID.
        self.out_order_id = out_order_id
        self.owner_id = owner_id
        # Number A of the AXB intermediate number.
        # 
        # >- Number A can be a **mobile phone number** or a **landline number**. For a landline number, include the area code without a hyphen between the area code and the landline number.
        # >- If your business requires modifying a bound number, you can call the [UpdateSubscription](https://help.aliyun.com/document_detail/110253.html) operation. You can bind or unbind numbers in the console, but modifying bound numbers is not supported in the console.
        # 
        # This parameter is required.
        self.phone_no_a = phone_no_a
        # Number B of the AXB intermediate number.
        # 
        # >- Number B can be a **mobile phone number** or a **landline number**. For a landline number, include the area code without a hyphen between the area code and the landline number.
        # > - If your business requires modifying a bound number, you can call the [UpdateSubscription](https://help.aliyun.com/document_detail/110253.html) operation. You can bind or unbind numbers in the console, but modifying bound numbers is not supported in the console.
        self.phone_no_b = phone_no_b
        # Number X of the AXB intermediate number.
        # 
        # Number X is a [private number that you have purchased](https://dyplsnext.console.aliyun.com/numberbuy) in the console.
        # 
        # > - If you do not specify Number X, the system randomly selects a number from the specified number pool based on the **ExpectCity** parameter value as Number X.
        # > - If the specified number pool does not have a Number X in the specified city, or if the **ExpectCity** parameter is not specified, the system randomly assigns a number from another city in the specified number pool as Number X.
        # > - If the Number X allocation mode is set to **strict match mode**, the system assigns a number from the city to which Number A belongs by default. If no number is available in that city, the binding fails. For more information about the number allocation mode, see [Configure a number pool](https://www.alibabacloud.com/help/en/pnp/user-guide/manage-phone-number-pools#section-st9-xl1-l3c).
        self.phone_no_x = phone_no_x
        # The key of the number pool.
        # 
        # > You can obtain the **number pool key** on the [Number Pool Management](https://dyplsnext.console.aliyun.com/number-pool) page in the Phone Number privacy protection console.
        self.pool_key = pool_key
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The color ringtone configuration. After the AXB intermediate number is attached, this parameter specifies the enterprise color ringtone played when Number X is called. You must specify the **ringtone field** and the **color ringtone encoding** for this parameter.
        # 
        # **Ringtone fields**:
        # - AXBRing_A: The ringtone Settings before Number A calls Number X and the call is connected.
        # - AXBRing_B: The ringtone Settings before Number B calls Number X and the call is connected.
        # - AXBRing_A_PICKUP: The ringtone Settings after Number A calls Number X and the call is connected.
        # - AXBRing_B_PICKUP: The ringtone Settings after Number B calls Number X and the call is connected.
        # 
        # **Color ringtone encoding**: You can obtain the enterprise color ringtone encoding on the [Enterprise Color Ringtone Management](https://dyplsnext.console.aliyun.com/number-pool/ringtone?resType=1) page in the Phone Number privacy protection console.
        # 
        # **Example**: To set the ringtone before Number B calls Number X and the call is connected, enter "AXBRing_B": "1000****1".
        # 
        # > The enterprise color ringtone configured at the attachment level takes precedence. If it is not configured or does not take effect, the color ringtone configured at the number pool level is used.
        self.ring_config = ring_config

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asrmodel_id is not None:
            result['ASRModelId'] = self.asrmodel_id

        if self.asrstatus is not None:
            result['ASRStatus'] = self.asrstatus

        if self.call_display_type is not None:
            result['CallDisplayType'] = self.call_display_type

        if self.call_restrict is not None:
            result['CallRestrict'] = self.call_restrict

        if self.call_timeout is not None:
            result['CallTimeout'] = self.call_timeout

        if self.dtmf_config is not None:
            result['DtmfConfig'] = self.dtmf_config

        if self.expect_city is not None:
            result['ExpectCity'] = self.expect_city

        if self.expiration is not None:
            result['Expiration'] = self.expiration

        if self.is_recording_enabled is not None:
            result['IsRecordingEnabled'] = self.is_recording_enabled

        if self.out_id is not None:
            result['OutId'] = self.out_id

        if self.out_order_id is not None:
            result['OutOrderId'] = self.out_order_id

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.phone_no_a is not None:
            result['PhoneNoA'] = self.phone_no_a

        if self.phone_no_b is not None:
            result['PhoneNoB'] = self.phone_no_b

        if self.phone_no_x is not None:
            result['PhoneNoX'] = self.phone_no_x

        if self.pool_key is not None:
            result['PoolKey'] = self.pool_key

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.ring_config is not None:
            result['RingConfig'] = self.ring_config

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ASRModelId') is not None:
            self.asrmodel_id = m.get('ASRModelId')

        if m.get('ASRStatus') is not None:
            self.asrstatus = m.get('ASRStatus')

        if m.get('CallDisplayType') is not None:
            self.call_display_type = m.get('CallDisplayType')

        if m.get('CallRestrict') is not None:
            self.call_restrict = m.get('CallRestrict')

        if m.get('CallTimeout') is not None:
            self.call_timeout = m.get('CallTimeout')

        if m.get('DtmfConfig') is not None:
            self.dtmf_config = m.get('DtmfConfig')

        if m.get('ExpectCity') is not None:
            self.expect_city = m.get('ExpectCity')

        if m.get('Expiration') is not None:
            self.expiration = m.get('Expiration')

        if m.get('IsRecordingEnabled') is not None:
            self.is_recording_enabled = m.get('IsRecordingEnabled')

        if m.get('OutId') is not None:
            self.out_id = m.get('OutId')

        if m.get('OutOrderId') is not None:
            self.out_order_id = m.get('OutOrderId')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PhoneNoA') is not None:
            self.phone_no_a = m.get('PhoneNoA')

        if m.get('PhoneNoB') is not None:
            self.phone_no_b = m.get('PhoneNoB')

        if m.get('PhoneNoX') is not None:
            self.phone_no_x = m.get('PhoneNoX')

        if m.get('PoolKey') is not None:
            self.pool_key = m.get('PoolKey')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('RingConfig') is not None:
            self.ring_config = m.get('RingConfig')

        return self

