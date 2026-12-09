"""Preparation-only safety checks. No price case or finance engine is run."""
import json,tempfile,unittest
from datetime import datetime,timezone
from pathlib import Path
from unittest.mock import patch
import run_locked_price_test as runner

class LockedPreparationTests(unittest.TestCase):
    def test_blank_template_refuses_and_does_not_touch_git(self):
        p=json.loads((runner.ROOT/runner.PREDICTION).read_text())
        # Blank synthetic fixture; never require or modify the completed human prediction.
        p['new_value']=None
        for key in ['expected_output_direction','expected_decision_effect','finance_reasoning']:p[key]=''
        self.assertIsNone(p['new_value'])
        for key in ['expected_output_direction','expected_decision_effect','finance_reasoning']:
            self.assertEqual(p[key],'')
        with patch.object(runner,'git') as git:
            with self.assertRaisesRegex(ValueError,'Student must supply'):runner.preflight(p,None,False)
            git.assert_not_called()
    def test_execution_attestation_required_before_git(self):
        with patch.object(runner,'validate_prediction',return_value=datetime.now(timezone.utc)),patch.object(runner,'git') as git:
            with self.assertRaisesRegex(ValueError,'AI closed'):runner.preflight({},'a'*40,False)
            git.assert_not_called()
    def test_no_repository_blocks_before_any_remote_operation(self):
        with tempfile.TemporaryDirectory() as d,patch.object(runner,'ROOT',Path(d)),patch.object(runner,'validate_prediction',return_value=datetime.now(timezone.utc)),patch.object(runner,'git') as git:
            with self.assertRaisesRegex(ValueError,'No Capstone Git repository'):runner.preflight({},'a'*40,True)
            git.assert_not_called()
    def test_existing_attempt_prevents_repetition(self):
        with tempfile.TemporaryDirectory() as d,patch.object(runner,'ROOT',Path(d)),patch.object(runner,'validate_prediction',return_value=datetime.now(timezone.utc)),patch.object(runner,'git') as git:
            target=Path(d)/runner.ATTEMPT;target.parent.mkdir();target.write_text('test marker')
            with self.assertRaisesRegex(ValueError,'will not repeat'):runner.preflight({},'a'*40,True)
            self.assertEqual(target.read_text(),'test marker');git.assert_not_called()

if __name__=='__main__':unittest.main()
