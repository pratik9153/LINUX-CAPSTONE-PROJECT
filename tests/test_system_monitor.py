
import pytest

from modules.system_monitor import (
    get_system_information,
    get_cpu_information,
    get_memory_information
)


def test_system_information(capsys):

    get_system_information()

    output = capsys.readouterr().out

    assert "SYSTEM INFORMATION" in output
    assert "Operating System" in output
    assert "OS Version" in output


def test_cpu_information(capsys):

    get_cpu_information()

    output = capsys.readouterr().out

    assert "CPU MONITORING" in output
    assert "CPU Usage" in output
    assert "CPU Cores" in output


def test_memory_information(capsys):

    get_memory_information()

    output = capsys.readouterr().out

    assert "MEMORY MONITORING" in output
    assert "RAM Usage" in output
    assert "Total RAM" in output
    assert "Available RAM" in output
