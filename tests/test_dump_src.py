"""Behaviour tests for dump_src.sh, run against a temporary git repository."""

import os
import shutil
import subprocess
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "dump_src.sh"
PROJECT = "project"
# git quotes and octal-escapes this path in plain `git ls-files` output.
UMLAUT_PATH = "docs/Übersicht.md"
ASCII_PATH = "src/main.txt"
REQUIRED_TOOLS = (
    "git", "tar", "bzip2", "sha256sum", "sort", "mktemp", "dirname", "basename", "rm", "awk", "cat",
)
NOT_GNU_TAR = "tar (not GNU tar)"
BASH_MISSING = "bash (on Windows: Git for Windows bash, located via git)"


def isolated_env(config_path, base=None):
    """Return a copy of `base` for the test's subprocesses, isolated from git settings.

    Every variable whose name starts with `GIT_` is dropped. Then
    `GIT_CONFIG_GLOBAL` points to `config_path` and `GIT_CONFIG_NOSYSTEM`
    disables the system config. `base` defaults to `os.environ` and is
    never modified.
    """
    if base is None:
        base = os.environ
    env = {name: value for name, value in base.items() if not name.startswith("GIT_")}
    env["GIT_CONFIG_GLOBAL"] = config_path
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    return env


def with_tool_dir(env, tool_dir):
    """Return a copy of `env` with `tool_dir` as first entry of `PATH`.

    `env` must contain `PATH`. `env` is never modified.
    """
    result = dict(env)
    result["PATH"] = os.pathsep.join([tool_dir, env["PATH"]])
    return result


def unavailable(missing, environ=None):
    """Return the exception to raise when `missing` tools prevent the behaviour tests.

    Locally the tests are skipped (SkipTest). If the variable `CI` in
    `environ` (default `os.environ`) is non-empty, they must fail instead
    (AssertionError). Both carry the same reason naming every missing tool.
    """
    if environ is None:
        environ = os.environ
    reason = "dump_src.sh tests need, but cannot find: " + ", ".join(missing)
    return AssertionError(reason) if environ.get("CI") else unittest.SkipTest(reason)


def find_bash(env):
    """Return the path of a usable bash, or None.

    On Windows, `shutil.which("bash")` may find the WSL launcher in System32,
    so the bash shipped with Git for Windows is used instead. Its installation
    is located via `git --exec-path`, run with `env`.
    """
    if os.name != "nt":
        return shutil.which("bash")
    if shutil.which("git") is None:
        return None
    # The exec path lies inside the Git installation, also when `git` is a shim.
    exec_path = subprocess.run(
        ["git", "--exec-path"], env=env, capture_output=True, check=True
    ).stdout.decode("utf-8").strip()
    for parent in list(Path(exec_path).parents)[:3]:
        for candidate in (parent / "usr/bin/bash.exe", parent / "bin/bash.exe"):
            if candidate.is_file():
                return str(candidate)
    return None


def missing_tools(bash, env, tools=REQUIRED_TOOLS):
    """Return the names of `tools` that `bash` cannot find with `env`, in order.

    Each tool is looked up on its own. A `tar` that is found but is not GNU tar
    is reported as NOT_GNU_TAR, since dump_src.sh uses `--transform`.
    """
    missing = [
        tool
        for tool in tools
        if subprocess.run(
            [bash, "-c", 'command -v -- "$1"', "bash", tool], env=env, capture_output=True
        ).returncode != 0
    ]
    if "tar" in tools and "tar" not in missing:
        version = subprocess.run([bash, "-c", "tar --version"], env=env, capture_output=True)
        if "GNU tar" not in version.stdout.decode("utf-8", "replace"):
            missing.append(NOT_GNU_TAR)
    return missing


def prepare_environment(work_dir):
    """Return `(bash, env)` for running dump_src.sh, or raise `unavailable(...)`.

    Writes an empty global git config into `work_dir`. On Windows, the
    directory of Git's bash (`<Git>/usr/bin`) is put first in PATH, so that
    its GNU tools win over e.g. `tar.exe` and `sort.exe` in System32. Only
    the returned dict is changed, never `os.environ`.
    """
    config = Path(work_dir) / "gitconfig"
    config.write_bytes(b"")
    env = isolated_env(str(config))
    bash = find_bash(env)
    if bash is None:
        raise unavailable([BASH_MISSING])
    if os.name == "nt":
        env = with_tool_dir(env, str(Path(bash).parent))
    missing = missing_tools(bash, env)
    if missing:
        raise unavailable(missing)
    return bash, env


def run(args, cwd, env):
    result = subprocess.run(args, cwd=cwd, env=env, capture_output=True)
    if result.returncode != 0:
        raise AssertionError(
            f"{args} failed with exit code {result.returncode}:\n"
            + result.stdout.decode("utf-8", "replace")
            + result.stderr.decode("utf-8", "replace")
        )
    return result.stdout.decode("utf-8")


class DumpSrcTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        bash, env = prepare_environment(temp.name)
        repo = Path(temp.name) / PROJECT
        repo.mkdir()

        run(["git", "init", "-q"], repo, env)
        run(["git", "config", "core.autocrlf", "false"], repo, env)
        shutil.copyfile(SCRIPT, repo / "dump_src.sh")
        for path in (UMLAUT_PATH, ASCII_PATH):
            (repo / path).parent.mkdir(parents=True, exist_ok=True)
            (repo / path).write_bytes(b"content\n")
        run(["git", "add", "dump_src.sh", UMLAUT_PATH, ASCII_PATH], repo, env)

        cls.dry_run_files = {
            line.strip() for line in run([bash, "dump_src.sh", "--dry-run"], repo, env).splitlines()
        }
        run([bash, "dump_src.sh"], repo, env)
        with tarfile.open(repo / f"{PROJECT}.tar.bz2", "r:bz2", encoding="utf-8") as archive:
            cls.archived_files = set(archive.getnames())

    def test_dry_run_lists_tracked_path_with_umlaut(self):
        self.assertIn(UMLAUT_PATH, self.dry_run_files)

    def test_dry_run_lists_tracked_ascii_path(self):
        self.assertIn(ASCII_PATH, self.dry_run_files)

    def test_archive_contains_tracked_path_with_umlaut(self):
        self.assertIn(f"{PROJECT}/{UMLAUT_PATH}", self.archived_files)

    def test_archive_contains_tracked_ascii_path(self):
        self.assertIn(f"{PROJECT}/{ASCII_PATH}", self.archived_files)


class ToolCheckTest(unittest.TestCase):
    """The tool check itself, run with the same bash and environment."""

    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.work_dir = Path(temp.name)
        cls.bash, cls.env = prepare_environment(temp.name)

    def test_tool_check_reports_each_missing_tool(self):
        # `command -v a b` exits 0 as soon as one name is found, so every tool is checked alone.
        self.assertEqual(
            ["nosuchtool_xyz"], missing_tools(self.bash, self.env, ("git", "nosuchtool_xyz", "sort"))
        )

    def test_tool_check_rejects_tar_that_is_not_gnu_tar(self):
        fake_dir = self.work_dir / "fake_bsdtar"
        fake_dir.mkdir()
        fake_tar = fake_dir / "tar"
        fake_tar.write_bytes(b'#!/bin/sh\necho "bsdtar 3.7.2 - libarchive 3.7.2"\n')
        fake_tar.chmod(0o755)
        env = with_tool_dir(self.env, str(fake_dir))
        self.assertEqual([NOT_GNU_TAR], missing_tools(self.bash, env, ("tar",)))


class TestEnvironmentTest(unittest.TestCase):
    """Environment and skip rules, checked without running bash."""

    def test_isolated_env_drops_inherited_git_variables(self):
        with mock.patch.dict(os.environ, {"GIT_INDEX_FILE": "elsewhere"}):
            env = isolated_env("cfg")
        self.assertNotIn("GIT_INDEX_FILE", env)

    def test_isolated_env_keeps_lowercase_git_names_on_posix(self):
        # POSIX environment names are case-sensitive, git only reads upper-case ones.
        env = isolated_env("cfg", base={"git_dir": "x", "GIT_DIR": "y"})
        self.assertEqual({"git_dir": "x", "GIT_CONFIG_GLOBAL": "cfg", "GIT_CONFIG_NOSYSTEM": "1"}, env)

    def test_isolated_env_does_not_modify_process_environment(self):
        with mock.patch.dict(os.environ, {"GIT_INDEX_FILE": "elsewhere"}):
            before = dict(os.environ)
            isolated_env("cfg")
            self.assertEqual(before, dict(os.environ))

    def test_with_tool_dir_puts_tool_dir_first_in_path(self):
        env = with_tool_dir({"PATH": os.pathsep.join(["a", "b"])}, "tools")
        self.assertEqual(os.pathsep.join(["tools", "a", "b"]), env["PATH"])

    def test_unavailable_skips_locally_and_names_missing_tools(self):
        error = unavailable(["sort", NOT_GNU_TAR], environ={})
        self.assertIsInstance(error, unittest.SkipTest)
        self.assertIn("sort, tar (not GNU tar)", str(error))

    def test_unavailable_skips_when_ci_is_empty(self):
        self.assertIsInstance(unavailable(["bzip2"], environ={"CI": ""}), unittest.SkipTest)

    def test_unavailable_fails_on_ci_with_same_reason(self):
        error = unavailable(["bzip2"], environ={"CI": "true"})
        self.assertIsInstance(error, AssertionError)
        self.assertIn("bzip2", str(error))


if __name__ == "__main__":
    unittest.main()
