import unittest

from notice_parser import analyze_notice, contains_date


class NoticeParserTests(unittest.TestCase):
    def test_deadlines_support_requested_date_formats(self):
        for date in ("25 December 2026", "25/12/2026", "2026-12-25"):
            with self.subTest(date=date):
                results = analyze_notice(
                    f"Applications close on {date}. Other information follows."
                )
                self.assertEqual(
                    results["Possible deadlines"],
                    [f"Applications close on {date}."],
                )

    def test_validates_dates_and_extracts_only_eligibility_sentence(self):
        notice = (
            "The program starts next month. Applicants must be eligible. "
            "The event is held downtown."
        )
        results = analyze_notice(notice)
        self.assertEqual(
            results["Possible eligibility requirements"],
            ["Applicants must be eligible."],
        )

    def test_extracts_only_action_sentence_and_removes_duplicates(self):
        notice = (
            "Read the notice carefully. Please upload the signed form. "
            "Please upload the signed form."
        )
        results = analyze_notice(notice)
        self.assertEqual(
            results["Possible actions"],
            ["Please upload the signed form."],
        )

    def test_missing_dates_and_eligibility_return_empty_matches(self):
        results = analyze_notice("This notice contains general information.")
        self.assertEqual(results["Possible deadlines"], [])
        self.assertEqual(results["Possible eligibility requirements"], [])

    def test_rejects_invalid_calendar_date(self):
        self.assertFalse(contains_date("The deadline is 31 February 2026."))


if __name__ == "__main__":
    unittest.main()
