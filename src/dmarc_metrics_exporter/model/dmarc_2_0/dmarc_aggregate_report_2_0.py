from dataclasses import dataclass, field
from decimal import Decimal
from enum import Enum

__NAMESPACE__ = "urn:ietf:params:xml:ns:dmarc-2.0"


class ActionDispositionType(Enum):
    NONE = "none"
    PASS = "pass"
    QUARANTINE = "quarantine"
    REJECT = "reject"


class AlignmentType(Enum):
    R = "r"
    S = "s"


class DkimresultType(Enum):
    NONE = "none"
    PASS = "pass"
    FAIL = "fail"
    POLICY = "policy"
    NEUTRAL = "neutral"
    TEMPERROR = "temperror"
    PERMERROR = "permerror"


class DmarcresultType(Enum):
    PASS = "pass"
    FAIL = "fail"


@dataclass
class DateRangeType:
    begin: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    end: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )


class DiscoveryType(Enum):
    PSL = "psl"
    TREEWALK = "treewalk"


class DispositionType(Enum):
    NONE = "none"
    QUARANTINE = "quarantine"
    REJECT = "reject"


@dataclass
class ExtensionType:
    any_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )


@dataclass
class IdentifierType:
    header_from: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    envelope_from: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )
    envelope_to: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )


class PolicyOverrideType(Enum):
    LOCAL_POLICY = "local_policy"
    MAILING_LIST = "mailing_list"
    OTHER = "other"
    POLICY_TEST_MODE = "policy_test_mode"
    TRUSTED_FORWARDER = "trusted_forwarder"


class SpfdomainScope(Enum):
    MFROM = "mfrom"


class SpfresultType(Enum):
    NONE = "none"
    PASS = "pass"
    FAIL = "fail"
    SOFTFAIL = "softfail"
    POLICY = "policy"
    NEUTRAL = "neutral"
    TEMPERROR = "temperror"
    PERMERROR = "permerror"


class TestingType(Enum):
    N = "n"
    Y = "y"


@dataclass
class LangAttrString:
    class Meta:
        name = "langAttrString"

    value: str = field(
        default="",
        metadata={
            "required": True,
        },
    )
    lang: str = field(
        default="en",
        metadata={
            "type": "Attribute",
        },
    )


@dataclass
class DkimauthResultType:
    class Meta:
        name = "DKIMAuthResultType"

    domain: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    selector: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    result: DkimresultType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    human_result: LangAttrString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )


@dataclass
class PolicyOverrideReason:
    type_value: PolicyOverrideType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    comment: LangAttrString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )


@dataclass
class PolicyPublishedType:
    domain: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    p: DispositionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    sp: DispositionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )
    np: DispositionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )
    adkim: AlignmentType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )
    aspf: AlignmentType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )
    discovery_method: DiscoveryType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )
    fo: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )
    testing: TestingType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )


@dataclass
class ReportMetadataType:
    org_name: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    email: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    extra_contact_info: LangAttrString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )
    report_id: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    date_range: DateRangeType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    error: LangAttrString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )
    generator: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )


@dataclass
class SpfauthResultType:
    class Meta:
        name = "SPFAuthResultType"

    domain: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    scope: SpfdomainScope | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )
    result: SpfresultType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    human_result: LangAttrString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )


@dataclass
class AuthResultType:
    dkim: list[DkimauthResultType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )
    spf: SpfauthResultType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )


@dataclass
class PolicyEvaluatedType:
    disposition: ActionDispositionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    dkim: DmarcresultType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    spf: DmarcresultType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    reason: list[PolicyOverrideReason] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
        },
    )


@dataclass
class RowType:
    source_ip: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    policy_evaluated: PolicyEvaluatedType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )


@dataclass
class RecordType:
    row: RowType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    identifiers: IdentifierType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    auth_results: AuthResultType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:ietf:params:xml:ns:dmarc-2.0",
            "required": True,
        },
    )
    any_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )


@dataclass
class Feedback:
    class Meta:
        name = "feedback"
        namespace = "urn:ietf:params:xml:ns:dmarc-2.0"

    version: Decimal | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    report_metadata: ReportMetadataType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    policy_published: PolicyPublishedType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "required": True,
        },
    )
    extension: ExtensionType | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    record: list[RecordType] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
