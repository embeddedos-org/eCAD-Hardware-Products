"""Regression tests for the repository CI workflow and test entry point."""

import io
import subprocess
import sys
import unittest
from pathlib import Path
from typing import Any, Dict
from unittest import mock

import run_all_tests


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
CI_WORKFLOW = REPOSITORY_ROOT / ".github" / "workflows" / "ci.yml"


def _job(workflow: str, name: str) -> Dict[str, Any]:
    """One job of the workflow, read strictly in the layout ci.yml uses.

    No YAML parser is installed, so this reads the two-space layout itself:
    job keys at four spaces, env entries at six, steps at six ("- ") with
    their keys at eight, and anything deeper (a block scalar's lines, the
    entries of with: or env:) appended to the key above it. A line in any
    other place fails the test rather than being skipped.

    Returns:
        {"keys": job keys and their values, "env": the job's env entries,
        "steps": each step's keys and values, "text": the job's lines}.
    """
    lines = workflow.split("\n")
    start = lines.index(f"  {name}:")
    body = []
    for line in lines[start + 1:]:
        if line.strip() and not line.startswith("    "):
            break
        body.append(line)
    keys: Dict[str, str] = {}
    env: Dict[str, str] = {}
    steps: list = []
    section, current = "", ""
    for line in body:
        text = line.strip()
        if not text or text.startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        if indent == 4:
            section, _, value = text.partition(":")
            keys[section] = value.strip()
        elif section == "env" and indent == 6:
            key, _, value = text.partition(":")
            env[key] = value.strip()
        elif section == "steps" and indent == 6 and text.startswith("- "):
            current, _, value = text[2:].partition(":")
            steps.append({current: value.strip()})
        elif section == "steps" and indent == 8 and steps:
            current, _, value = text.partition(":")
            steps[-1][current] = value.strip()
        elif section == "steps" and indent >= 10 and steps:
            steps[-1][current] = f"{steps[-1][current]}\n{text}"
        else:
            raise AssertionError(f"job {name}: a line this reader does not place: {line!r}")
    return {"keys": keys, "env": env, "steps": steps, "text": "\n".join(body)}


class TestCIWorkflow(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workflow = CI_WORKFLOW.read_text(encoding="utf-8")

    def test_targets_repository_default_branch(self):
        self.assertIn("branches: [master, develop]", self.workflow)
        self.assertIn("branches: [master]", self.workflow)
        self.assertNotIn("branches: [main", self.workflow)

    def test_installs_checked_in_requirements(self):
        self.assertIn("cache-dependency-path: tools/requirements.txt", self.workflow)
        self.assertIn(
            "python -m pip install -r tools/requirements.txt",
            self.workflow,
        )

    def test_runs_complete_suite_through_repository_runner(self):
        self.assertIn("run: python run_all_tests.py --tb=short", self.workflow)
        for incomplete_path in (
            "tests/unit/",
            "tests/functional/",
            "tests/performance/",
            "tests/simulation/",
        ):
            self.assertNotIn(incomplete_path, self.workflow)

    def test_executes_and_verifies_complete_inventory_evidence(self):
        self.assertIn("validation-evidence:", self.workflow)
        self.assertIn("validate --all", self.workflow)
        self.assertIn("--mode evidence", self.workflow)
        self.assertIn("verify-bundle", self.workflow)
        self.assertIn("uses: actions/upload-artifact@v4", self.workflow)
        self.assertIn("needs: [test, validation-evidence]", self.workflow)

    def test_windows_long_paths_are_enabled_before_checkout(self):
        """The longest path here only fits on Windows with core.longpaths.

        The longest tracked path is 198 characters. The runner workspace is
        `D:\\a\\<repo>\\<repo>\\`, so the repository name is counted twice:
        under `eCAD-Hardware-Products` that prefix was 51 characters and the
        total 249, inside Windows' 260-character MAX_PATH. Renaming the
        repository to `ePhysicalAI-PCB-Hardware-Designs` made the prefix 71
        and the total 269, and every `windows-2022` leg began failing inside
        `actions/checkout` with "Filename too long" before a test ran. Read
        out of the logs, not reconstructed: run 48913540406 used the old
        prefix and was green, run 48950514246 used the new one and was red,
        with no file changed between them.

        So the ordering is the fix and the ordering is what rots: moving the
        step after `actions/checkout`, or dropping it, restores the failure
        silently -- the workflow still parses and every non-Windows leg stays
        green. MODES.md requires a defect to be fixed with a regression test;
        this is it.
        """
        # Read as lines rather than through _job(): that reader refuses any
        # line it cannot place, and it cannot place a `strategy:` block --
        # `fail-fast: false` sits at six spaces under a section that is not
        # `env`. So _job() has never been callable on the matrix jobs, which
        # is a limitation of the reader rather than of this workflow.
        body = self._job_lines("test")

        # Only real lines. The step carries a comment explaining the
        # arithmetic, and matching that would let a commented-out fix pass.
        longpaths = [
            i for i, line in enumerate(body)
            if "core.longpaths" in line and not line.strip().startswith("#")
        ]
        self.assertTrue(
            longpaths,
            "no step enables core.longpaths, so a Windows checkout of this "
            "repository fails on its longest path before any test runs",
        )

        checkouts = [
            i for i, line in enumerate(body)
            if line.strip().startswith("- uses: actions/checkout")
        ]
        self.assertTrue(checkouts, "the test job does not check out the repository")

        self.assertLess(
            min(longpaths), min(checkouts),
            "core.longpaths is set after actions/checkout, which is the step "
            "that fails -- git has already refused the long paths by then",
        )

        # The enclosing step: back up to its `- ` line, skipping the comment
        # block above it.
        first = min(longpaths)
        begin = first
        while begin > 0 and not body[begin].strip().startswith("- "):
            begin -= 1
        step = "\n".join(body[begin:first + 1])
        # The whole command, including `true`. Matching only the
        # `core.longpaths` substring accepted `--system core.longpaths false`,
        # which keeps the ordering, the scope and the Windows guard intact and
        # reinstates the bug -- raised in review on this pull request, and it
        # was a real hole: none of the four mutations I checked flipped the
        # value. `--system` because the failing git call is the checkout
        # action's own, which runs before any repository-level config exists
        # for `--local` to apply to.
        self.assertIn(
            "git config --system core.longpaths true", step,
            "the step must enable long paths for the whole machine: "
            "`git config --system core.longpaths true`",
        )
        self.assertIn(
            "if: runner.os == 'Windows'", step,
            "guard the step to Windows; on Linux and macOS it is a no-op "
            "that quietly suggests the limit applies there too",
        )

    def _job_lines(self, name: str) -> list:
        """The lines of one job, without _job()'s strict placement."""
        lines = self.workflow.split("\n")
        start = lines.index(f"  {name}:")
        body = []
        for line in lines[start + 1:]:
            if line.strip() and not line.startswith("    "):
                break
            body.append(line)
        return body

    def test_the_longest_path_is_the_one_the_fix_was_sized_for(self):
        """If a longer path is added, the arithmetic above stops holding.

        `core.longpaths` lifts git's limit, so this is not a hard ceiling --
        but tooling that is not git still breaks around MAX_PATH, and a path
        growing past the point where the fix was measured should be a
        deliberate act rather than a surprise on a Windows runner.
        """
        # Tracked paths only. `rglob("*")` also walks `build/`, `.venv/` and
        # `node_modules/`, so a deep directory of local build output would
        # fail this test on a developer's machine while nothing tracked had
        # changed -- raised in review on this pull request. What a Windows
        # runner checks out is exactly the tracked set.
        tracked = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=REPOSITORY_ROOT, capture_output=True, text=True, check=True,
        ).stdout.split("\0")
        paths = [t for t in tracked if t]
        self.assertTrue(paths, "git ls-files returned nothing")
        longest = max(paths, key=len)
        length = len(longest)
        self.assertLessEqual(
            length, 240,
            f"{longest} is {length} characters. "
            f"The Windows workspace prefix D:\\a\\<repo>\\<repo>\\ adds 71 "
            f"for this repository name, and tooling other than git still "
            f"breaks around MAX_PATH (260). Shorten it, or move this ceiling "
            f"deliberately.",
        )

    def test_does_not_attempt_to_build_absent_python_package(self):
        self.assertNotIn("python -m build", self.workflow)
        self.assertNotIn("dist/*.whl", self.workflow)

    def assert_the_suite_runs_whole_and_required(self, name: str, variable: str) -> None:
        """The job runs, unconditionally, the whole suite with the variable set to 1.

        Each of these read as green with the simulation tests skipped, and
        the substring checks of the tests below let every one through: an
        `if:` on the job, `|| true` after the suite, `--ignore`, `--deselect`
        or `-k` on it, and the variable set to 0 in a step's own env. So did
        `if: false` on the check or the validate step (review HT-8): no step
        runs conditionally except the evidence upload, and that one always.
        """
        job = _job(self.workflow, name)
        self.assertEqual(set(job["keys"]), {"name", "runs-on", "env", "steps"}, "no if:, continue-on-error or matrix")
        self.assertEqual(job["env"], {variable: '"1"'})
        self.assertEqual(job["text"].count(variable), 1, "set once, for the whole job, and never overridden")
        suite = [step for step in job["steps"] if "run_all_tests.py" in step.get("run", "")]
        self.assertEqual(len(suite), 1)
        self.assertEqual(set(suite[0]), {"name", "run"}, "the suite step has no if:, env or continue-on-error")
        self.assertEqual(suite[0]["run"], "python run_all_tests.py --tb=short")
        for step in job["steps"]:
            if "if" in step:
                self.assertEqual((step["if"], step.get("uses", "").partition("@")[0]),
                                 ("always()", "actions/upload-artifact"), f"only the upload runs conditionally: {step}")
            self.assertNotIn("continue-on-error", step)
            self.assertNotIn(variable, step.get("env", ""))
            for flag in ("||", "--ignore", "--deselect", " -k ", " -k="):
                self.assertNotIn(flag, step.get("run", ""))

    def test_the_job_reader_refuses_a_line_it_cannot_place(self):
        with self.assertRaisesRegex(AssertionError, "a line this reader does not place"):
            _job("jobs:\n  spice:\n    steps:\n     - run: x\n", "spice")
        job = _job("jobs:\n  spice:\n    if: false\n    env:\n      A: \"1\"\n    steps:\n      - name: s\n"
                   "        run: |\n          a\n          b\n  next:\n", "spice")
        self.assertEqual((job["keys"]["if"], job["env"], job["steps"]), ("false", {"A": '"1"'}, [{"name": "s", "run": "|\na\nb"}]))

    def test_cad_dataset_job_cannot_skip_silently(self):
        """The dataset tests skip without the CAD kernel. The one job that installs
        it must turn a skip into a failure, or a broken install reads as green."""
        self.assert_the_suite_runs_whole_and_required("cad-dataset", "ECAD_REQUIRE_CAD_TOOLS")
        start = self.workflow.index("\n  cad-dataset:\n")
        following = self.workflow.find("\n  release:\n", start)
        job = self.workflow[start:following]
        self.assertIn('ECAD_REQUIRE_CAD_TOOLS: "1"', job)
        self.assertIn("-r tools/requirements-cad.txt", job)
        # Every transitive CAD dependency is pinned (SECURITY-STANDARDS.md).
        self.assertIn("-c tools/constraints-cad.txt", job)
        self.assertIn("apt-get install -y libgl1", job)  # the CAD kernel links libGL
        self.assertIn("run: python run_all_tests.py --tb=short", job)  # the whole suite, not a subset
        self.assertIn("python tools/cad_dataset.py check datasets/cad/robotic_joint_001", job)
        self.assertNotIn("continue-on-error", job)

    def test_spice_job_cannot_skip_silently(self):
        """The electrical simulation tests skip without ngspice. The one job that
        installs it must turn a skip into a failure, or a missing simulator reads as green."""
        self.assert_the_suite_runs_whole_and_required("spice", "ECAD_REQUIRE_SPICE_TOOLS")
        start = self.workflow.index("\n  spice:\n")
        # Before cad-dataset, so the slice of the test above still ends at release.
        self.assertLess(self.workflow.index("\n  validation-evidence:\n"), start)
        following = self.workflow.index("\n  cad-dataset:\n", start)
        job = self.workflow[start:following]
        self.assertIn('ECAD_REQUIRE_SPICE_TOOLS: "1"', job)
        self.assertIn("sudo apt-get install -y ngspice", job)  # a system package, not on PyPI
        self.assertIn("ngspice --version", job)  # the version every receipt records, in the job's log
        self.assertIn("python -m pip install -r tools/requirements.txt pytest", job)
        self.assertIn("run: python run_all_tests.py --tb=short", job)  # the whole suite, not a subset
        self.assertIn("python tools/cad_dataset.py check datasets/cad/servo_supply_001", job)
        self.assertIn("python tools/cad_dataset.py validate datasets/cad/servo_supply_001", job)
        self.assertIn("--output electrical-validation", job)
        self.assertIn("uses: actions/upload-artifact@v4", job)
        self.assertIn("path: electrical-validation/", job)
        self.assertIn("if-no-files-found: error", job)
        self.assertNotIn("continue-on-error", job)


    def test_hdl_job_cannot_skip_silently(self):
        """The HDL simulation tests skip without Icarus Verilog. The one job that
        installs it must turn a skip into a failure, or a missing simulator reads as green."""
        self.assert_the_suite_runs_whole_and_required("hdl", "ECAD_REQUIRE_HDL_TOOLS")
        start = self.workflow.index("\n  hdl:\n")
        # Before spice, so the spice job's slice below still ends at cad-dataset.
        self.assertLess(self.workflow.index("\n  validation-evidence:\n"), start)
        following = self.workflow.index("\n  spice:\n", start)
        job = self.workflow[start:following]
        self.assertIn('ECAD_REQUIRE_HDL_TOOLS: "1"', job)
        self.assertIn("sudo apt-get install -y iverilog", job)  # a system package, not on PyPI
        self.assertIn("iverilog -V", job)  # the version every receipt records, in the job's log
        self.assertIn("python -m pip install -r tools/requirements.txt pytest", job)
        self.assertIn("run: python run_all_tests.py --tb=short", job)  # the whole suite, not a subset
        self.assertIn("python tools/cad_dataset.py check datasets/cad/uart_loopback_001", job)
        self.assertIn("python tools/cad_dataset.py validate datasets/cad/uart_loopback_001", job)
        self.assertIn("--output digital-validation", job)
        self.assertIn("uses: actions/upload-artifact@v4", job)
        self.assertIn("path: digital-validation/", job)
        self.assertIn("if-no-files-found: error", job)
        self.assertNotIn("continue-on-error", job)

class TestTestRunner(unittest.TestCase):
    @mock.patch("run_all_tests.subprocess.run")
    def test_runs_entire_tests_tree_with_current_python(self, run):
        run.return_value = subprocess.CompletedProcess(args=[], returncode=7)
        stdout = io.StringIO()

        with mock.patch("sys.stdout", stdout):
            returncode = run_all_tests.main(["--tb=short"])

        run.assert_called_once_with(
            [sys.executable, "-m", "pytest", "tests", "-v", "--tb=short"],
            check=False,
        )
        self.assertEqual(returncode, 7)
        self.assertIn("complete test suite", stdout.getvalue())
        self.assertNotIn("production-ready", stdout.getvalue())


if __name__ == "__main__":
    unittest.main()
