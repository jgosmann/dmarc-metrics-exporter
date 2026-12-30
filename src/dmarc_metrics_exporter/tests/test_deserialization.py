from dataclasses import replace
from ipaddress import ip_network

import pytest

from dmarc_metrics_exporter.deserialization import (
    ReportExtractionError,
    convert_to_events,
    get_aggregate_report_from_email,
)
from dmarc_metrics_exporter.dmarc_event import (
    Disposition,
    DmarcEvent,
    DmarcResult,
    Meta,
)
from dmarc_metrics_exporter.model.tests.sample_data_0_1 import SAMPLE_DATACLASS_0_1
from dmarc_metrics_exporter.model.tests.sample_data_2_0 import SAMPLE_DATACLASS_2_0
from dmarc_metrics_exporter.tests.sample_emails import (
    create_email_with_attachment,
    create_gzip_report,
    create_minimal_email,
    create_xml_report,
    create_xml_report_2_0,
    create_zip_report,
)


def test_extracts_plain_xml_from_email():
    msg = create_email_with_attachment(create_xml_report())
    assert list(get_aggregate_report_from_email(msg)) == [SAMPLE_DATACLASS_0_1]


def test_extracts_2_0_report_from_email():
    msg = create_email_with_attachment(create_xml_report_2_0())
    assert list(get_aggregate_report_from_email(msg)) == [SAMPLE_DATACLASS_2_0]


def test_extracts_zipped_xml_from_email():
    msg = create_email_with_attachment(create_zip_report())
    assert list(get_aggregate_report_from_email(msg)) == [SAMPLE_DATACLASS_0_1]


def test_extracts_gzipped_xml_from_email():
    msg = create_email_with_attachment(create_gzip_report())
    assert list(get_aggregate_report_from_email(msg)) == [SAMPLE_DATACLASS_0_1]


def test_extracts_zipped_xml_from_email_with_octet_stream_content_type():
    msg = create_email_with_attachment(create_zip_report(subtype="octet-stream"))
    assert list(get_aggregate_report_from_email(msg)) == [SAMPLE_DATACLASS_0_1]


def test_extracts_gzipped_xml_from_email_with_octet_stream_content_type():
    msg = create_email_with_attachment(create_gzip_report(subtype="octet-stream"))
    assert list(get_aggregate_report_from_email(msg)) == [SAMPLE_DATACLASS_0_1]


def test_returns_err_if_no_report_can_be_extracted():
    msg = create_minimal_email()
    with pytest.raises(ReportExtractionError) as err:
        list(get_aggregate_report_from_email(msg))
    assert err.value.msg is msg


@pytest.mark.parametrize("sample", [SAMPLE_DATACLASS_0_1, SAMPLE_DATACLASS_2_0])
def test_filter_individual_records_by_source_ip(sample):
    record = sample.record[0]
    report = replace(
        sample,
        record=[
            replace(record, row=replace(record.row, source_ip=ip, count=count))
            for count, ip in enumerate(
                [None, "invalid", "192.0.3.1", "192.0.2.42", "2001:db8::1"], start=1
            )
        ],
    )
    networks = [ip_network("192.0.2.0/24"), ip_network("2001:db8::/32")]
    assert [e.count for e in convert_to_events(report, networks)] == [4, 5]
    assert [e.count for e in convert_to_events(report)] == [1, 2, 3, 4, 5]


def test_convert_to_events():
    assert list(convert_to_events(SAMPLE_DATACLASS_0_1)) == [
        DmarcEvent(
            count=1,
            meta=Meta(
                reporter="google.com",
                from_domain="mydomain.de",
                dkim_domain="mydomain.de",
                spf_domain="my-spf-domain.de",
            ),
            result=DmarcResult(
                disposition=Disposition.NONE_VALUE,
                dkim_pass=True,
                dkim_aligned=True,
                spf_pass=True,
                spf_aligned=False,
            ),
        )
    ]
    assert list(convert_to_events(SAMPLE_DATACLASS_2_0)) == [
        DmarcEvent(
            count=1,
            meta=Meta(
                reporter="google.com",
                from_domain="mydomain.de",
                dkim_domain="mydomain.de",
                spf_domain="my-spf-domain.de",
            ),
            result=DmarcResult(
                disposition=Disposition.NONE_VALUE,
                dkim_pass=True,
                dkim_aligned=True,
                spf_pass=True,
                spf_aligned=False,
            ),
        )
    ]
