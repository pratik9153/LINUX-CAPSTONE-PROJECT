
from modules.disk_manager import (
    convert_to_gb,
    get_disk_information,
    get_partition_information,
    get_disk_summary
)


def test_convert_to_gb():

    result = convert_to_gb(1073741824)

    assert result == 1.0


def test_disk_information(capsys):

    get_disk_information()

    output = capsys.readouterr().out

    assert "DISK MONITORING" in output
    assert "Total Space" in output
    assert "Disk Usage" in output


def test_partition_information(capsys):

    get_partition_information()

    output = capsys.readouterr().out

    assert "PARTITION INFORMATION" in output


def test_disk_summary(capsys):

    get_disk_summary()

    output = capsys.readouterr().out

    assert "DISK USAGE SUMMARY" in output
