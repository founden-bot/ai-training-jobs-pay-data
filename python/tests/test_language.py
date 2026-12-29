"""Run from python/ with PYTHONPATH=src python3 -m unittest discover -s tests."""
from contextlib import redirect_stdout
from io import StringIO
import json
from unittest import TestCase
from unittest.mock import patch

from aitraining_jobs import cli, client


class LanguageFilters(TestCase):
    @patch.object(client, "_fetch_json")
    def test_scoped_jobs(self, fetch):
        reply = {
            "filters": {"language": "portuguese", "direct": True},
            "roles": [{"title": "Reviewer", "language_match": "Fluent Portuguese",
                       "eligibility": "Open in Brazil", "url": "https://example.org/jobs/test"}],
        }
        fetch.return_value = reply
        for command, path in [("jobs", "developers"), ("experts", "domain-experts")]:
            out = StringIO()
            args = [command, "--language", "pt", "--country", "br", "--platform", "turing", "--direct"]
            with redirect_stdout(out):
                self.assertEqual(cli.main(args), 0)
            fetch.assert_called_with("/feeds/" + path + ".json", params={
                "language": "pt", "country": "BR", "platform": "turing",
                "direct": "true", "source": "github-languages",
            }, timeout=20.0)
            self.assertIn("Fluent Portuguese", out.getvalue())
            self.assertIn("Open in Brazil", out.getvalue())
            self.assertIn("https://example.org/jobs/test", out.getvalue())
            out = StringIO()
            with redirect_stdout(out):
                self.assertEqual(cli.main(args + ["--json"]), 0)
            self.assertEqual(json.loads(out.getvalue()), reply)

    @patch.object(client, "_fetch_json")
    def test_existing_positional_arguments(self, fetch):
        fetch.return_value = {"roles": []}
        client.get_domain_expert_roles("medicine-clinical", "jp", 9.0)
        fetch.assert_called_once_with("/feeds/domain-experts.json",
                                      params={"track": "medicine-clinical", "country": "JP"}, timeout=9.0)

    @patch.object(client, "_fetch_json")
    def test_search_does_not_broaden_when_filters_are_unavailable(self, fetch):
        fetch.return_value = {"roles": [{"title": "Reviewer"}], "filters": {}}
        with self.assertRaises(ValueError):
            client.get_developer_roles(language="ja")
        with self.assertRaises(ValueError):
            client.get_domain_expert_roles(direct=True)
        fetch.return_value["filters"] = {"language": "japanese", "direct": True}
        with self.assertRaises(ValueError):
            client.get_domain_expert_roles(language="ja", direct=True)
        fetch.return_value["roles"] = []
        self.assertEqual(client.get_domain_expert_roles(language="ja", direct=True)["roles"], [])
