import os
import shutil
import subprocess
import sys
import unittest


class IntegrationE2ETests(unittest.TestCase):
    """Simple end-to-end test that runs the project's runner as a subprocess
    and verifies artifacts are created. Running the runner in a subprocess
    avoids recursive test discovery when executed as part of the test suite.
    """

    def setUp(self):
        if os.path.exists('reports'):
            shutil.rmtree('reports')

    def test_runner_creates_reports(self):
        # Run the script as a subprocess using the current Python executable
        proc = subprocess.run([sys.executable, 'run_insurance_tests.py'], check=False)
        self.assertEqual(proc.returncode, 0)

        # Check artifacts were produced
        self.assertTrue(os.path.isdir('reports'))
        self.assertTrue(os.path.isfile(os.path.join('reports', 'test_execution_log.txt')))
        self.assertTrue(os.path.isfile(os.path.join('reports', 'junit-results.xml')))


if __name__ == '__main__':
    unittest.main()
