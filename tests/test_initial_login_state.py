import unittest

from troTHU import runtime_context as ctx
from troTHU import auth_runtime


class InitialLoginStateTest(unittest.TestCase):
    def test_monitor_started_outside_schedule_still_auto_logs_in(self):
        # A monitor that starts outside class hours never logs in at startup.
        # When class hours begin it must still try to log in automatically
        # instead of waiting for someone to edit config.yaml.
        original = ctx.LAST_LOGIN_RESULT
        try:
            ctx.LAST_LOGIN_RESULT = ctx.LoginResult(status="not_attempted", credential_source="none")
            self.assertTrue(auth_runtime.should_auto_login_without_session())
        finally:
            ctx.LAST_LOGIN_RESULT = original

    def test_default_login_result_allows_auto_login(self):
        # Read the module-level default from source so other tests that
        # mutate ctx.LAST_LOGIN_RESULT cannot hide a regression.
        import inspect
        import re
        source = inspect.getsource(ctx)
        match = re.search(r'^LAST_LOGIN_RESULT = LoginResult\(status="([^"]+)"', source, re.M)
        self.assertIsNotNone(match)
        self.assertNotIn(match.group(1), {"manual_cookie_required", "missing_credentials", "rejected"})

if __name__ == "__main__":
    unittest.main()
