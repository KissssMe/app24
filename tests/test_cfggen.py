# Round 58: containment assertion scenario

import pytest
from src.cfggen import gen_config


class TestConfigContains:
    def test_has_host(self):
        cfg = gen_config("prod")
        assert "host" in cfg

    def test_has_port(self):
        cfg = gen_config("prod")
        assert "port" in cfg

    def test_has_timeout(self):
        cfg = gen_config("dev")
        assert "timeout" in cfg

    def test_has_mode(self):
        cfg = gen_config("staging")
        assert "mode" in cfg

    def test_has_ssl(self):
        cfg = gen_config("prod")
        assert "ssl" in cfg

    def test_has_retry(self):
        cfg = gen_config("dev")
        assert "retry" in cfg



