/**
 * The student kit, pulse: the assignments it names exist, its own tests pass
 * with the planted bug still in place, and the practice agent of assignment 2
 * matches the files it rewrites, keeps every check green, and still carries
 * the defects that students are asked to find. The Python checks are skipped
 * where Python 3.10 or later with pytest is not installed; CI has both.
 */
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { cpSync, existsSync, mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { describe, it } from "node:test";
import { unzipSync } from "fflate";
import {
  SITE_DIR,
  STARTER_KIT_DIR,
  STARTER_KIT_FOLDER_IN_ZIP,
  STARTER_KIT_ZIP,
  posixRelative,
  walk,
} from "../scripts/site-files.ts";

const ASSIGNMENTS = ["a1-issue-to-merge", "a2-gates-and-review", "a3-agent-opens-the-prs"] as const;
const GENERATED = /(^|\/)(out|__pycache__|\.pytest_cache|\.venv)\/|\.pyc$/u;
const kitFiles = walk(STARTER_KIT_DIR)
  .map((file) => ({ file, name: posixRelative(STARTER_KIT_DIR, file) }))
  .filter(({ name }) => !GENERATED.test(name));

function findPython(): string | undefined {
  for (const candidate of [process.env["PYTHON"], "python3", "python"]) {
    if (candidate === undefined || candidate === "") {
      continue;
    }
    const probe = spawnSync(candidate, ["-c", "import sys, pytest; print(sys.version_info >= (3, 10))"], {
      encoding: "utf8",
    });
    if (probe.status === 0 && probe.stdout.trim() === "True") {
      return candidate;
    }
  }
  return undefined;
}

const python = findPython();
// In CI a missing Python is a failure, not a skip: the kit's own tests are the point of this file.
if (python === undefined && process.env["CI"] === "true") {
  throw new Error("CI must provide Python 3.10 or later with pytest (see .github/workflows/ci.yml)");
}
const needsPython = python === undefined ? "Python 3.10 or later with pytest was not found" : false;

/** Run Python in `cwd` without leaving caches behind. `-E -s` rather than `-I`, so that `-m pulse` finds the package. */
function runPython(cwd: string, args: string[]): { status: number | null; output: string } {
  const result = spawnSync(python ?? "python", ["-E", "-s", "-X", "utf8", ...args], {
    cwd,
    encoding: "utf8",
    env: { ...process.env, PYTHONDONTWRITEBYTECODE: "1" },
  });
  return { status: result.status, output: `${result.stdout}${result.stderr}` };
}

/** A copy of the kit in a temporary folder, so that a test can change files freely. */
function withKitCopy(test: (folder: string) => void): void {
  const folder = mkdtempSync(join(tmpdir(), "pulse-kit-"));
  try {
    cpSync(STARTER_KIT_DIR, folder, {
      recursive: true,
      filter: (source) => {
        const name = posixRelative(STARTER_KIT_DIR, source);
        return !GENERATED.test(name) && !GENERATED.test(`${name}/`);
      },
    });
    test(folder);
  } finally {
    rmSync(folder, { recursive: true, force: true });
  }
}

/** The same hash as normalised_sha256() in tools/open_agent_pr.py: line endings as LF. */
function normalisedSha256(file: string): string {
  const text = readFileSync(file, "utf8").replace(/\r\n/gu, "\n");
  return createHash("sha256").update(text, "utf8").digest("hex");
}

const PRACTICE_AGENT_SETUP = `
import runpy, sys
from pathlib import Path
agent = runpy.run_path("tools/open_agent_pr.py", run_name="kit_test")
Path("pulse/report.py").write_text(agent["REPORT_PY"], encoding="utf-8", newline="\\n")
Path("tests/test_report.py").write_text(agent["TEST_REPORT_PY"], encoding="utf-8", newline="\\n")
`;

const EXACTLY_THIRTY = `
import sys
from datetime import date
from pulse.report import weekly_report
from pulse.survey import Response
day = date(2026, 11, 23)
responses = [Response(day, "Harbour St", 10, "") for _ in range(30)]
responses += [Response(day, "Mill Lane", 10, "") for _ in range(31)]
report = weekly_report(responses, ["Harbour St", "Mill Lane"], "test.csv")
lines = {line.split("NPS")[0].strip(): line for line in report.splitlines() if "NPS" in line}
print("thirty flagged:", "too few" in lines["Harbour St"])
print("thirty-one flagged:", "too few" in lines["Mill Lane"])
`;

describe("the student kit", () => {
  it("has the three assignments, each with instructions and a rubric worth 100 points", () => {
    for (const folder of ASSIGNMENTS) {
      const base = join(STARTER_KIT_DIR, "assignments", folder);
      assert.ok(existsSync(join(base, "README.md")), `${folder}/README.md is missing`);
      const rubric = readFileSync(join(base, "RUBRIC.md"), "utf8");
      const points = [...rubric.matchAll(/^\| \*\*(.+?)\*\* \| (\d+) \|/gmu)].map((match) => Number(match[2]));
      assert.ok(points.length >= 5, `${folder}/RUBRIC.md: could not read the criteria`);
      assert.equal(points.reduce((sum, value) => sum + value, 0), 100, `${folder}/RUBRIC.md should total 100`);
    }
  });

  it("says that the case is invented, in its README, its company page and every message", () => {
    const pages = kitFiles.filter(({ name }) => name === "README.md" || name === "world/company.md" || name.startsWith("world/inbox/"));
    assert.ok(pages.length >= 6, "expected the README, the company page and the inbox");
    for (const { file, name } of pages) {
      assert.match(readFileSync(file, "utf8"), /invented/iu, `${name} should say that the case is invented`);
    }
  });

  it("ships the workflow, issue forms and pull request template that the assignments use", () => {
    for (const name of [
      ".github/workflows/tests.yml",
      ".github/ISSUE_TEMPLATE/bug.yml",
      ".github/ISSUE_TEMPLATE/request.yml",
      ".github/ISSUE_TEMPLATE/config.yml",
      ".github/pull_request_template.md",
      ".gitattributes",
      ".gitignore",
      "CLAUDE.md",
    ]) {
      assert.ok(existsSync(join(STARTER_KIT_DIR, name)), `${name} is missing`);
    }
    const workflow = readFileSync(join(STARTER_KIT_DIR, ".github/workflows/tests.yml"), "utf8");
    assert.match(workflow, /^ {2}tests:\s*$/mu, "the check that the assignments require is named after a job called tests");
    assert.doesNotMatch(workflow, /^\s+paths(-ignore)?:/mu, "a path filter would leave a required check waiting for ever");
  });

  it("ships nothing from the instructor's folder and no solutions", () => {
    for (const { name } of kitFiles) {
      assert.doesNotMatch(name, /(^|\/)(solutions?|instructor|transcripts)(\/|$)/iu, `${name} does not belong in the kit`);
    }
  });

  it("names, in each assignment's instructions, the checker it is marked with", () => {
    for (const folder of ASSIGNMENTS) {
      const readme = readFileSync(join(STARTER_KIT_DIR, "assignments", folder, "README.md"), "utf8");
      assert.ok(readme.includes(`python tools/check.py ${folder.slice(0, 2)}`), `${folder} should tell students to run its check`);
    }
    assert.ok(existsSync(join(STARTER_KIT_DIR, "tools", "check.py")));
    assert.ok(existsSync(join(STARTER_KIT_DIR, "tools", "open_agent_pr.py")));
  });

  it("keeps the practice agent in step with the files it rewrites", () => {
    const agent = readFileSync(join(STARTER_KIT_DIR, "tools", "open_agent_pr.py"), "utf8");
    for (const name of ["pulse/report.py", "tests/test_report.py"]) {
      const expected = new RegExp(`"${name.replace(/[./]/gu, "\\$&")}":\\s*"([0-9a-f]{64})"`, "u").exec(agent)?.[1];
      assert.ok(expected, `open_agent_pr.py has no hash for ${name}`);
      assert.equal(
        normalisedSha256(join(STARTER_KIT_DIR, name)),
        expected,
        `${name} changed: update KIT_SHA256 in tools/open_agent_pr.py, or the agent will refuse to run`,
      );
    }
  });

  it("is zipped with its hidden files and without anything generated", { skip: existsSync(join(SITE_DIR, STARTER_KIT_ZIP)) ? false : "run npm run build first" }, () => {
    const entries = Object.keys(unzipSync(new Uint8Array(readFileSync(join(SITE_DIR, STARTER_KIT_ZIP)))));
    for (const name of [".github/workflows/tests.yml", ".github/ISSUE_TEMPLATE/bug.yml", ".gitattributes", ".gitignore", "tools/open_agent_pr.py"]) {
      assert.ok(entries.includes(`${STARTER_KIT_FOLDER_IN_ZIP}/${name}`), `the zip is missing ${name}`);
    }
    for (const entry of entries) {
      assert.doesNotMatch(entry, GENERATED, `the zip should not contain ${entry}`);
    }
    assert.equal(entries.length, kitFiles.length, "the zip and the kit folder should hold the same files");
  });
});

describe("the kit's Python", { skip: needsPython }, () => {
  it("parses: the checker and the practice agent have no syntax errors", () => {
    const { status, output } = runPython(STARTER_KIT_DIR, [
      "-c",
      "import ast, sys\nfor f in sys.argv[1:]:\n    ast.parse(open(f, encoding='utf-8').read(), f)",
      "tools/check.py",
      "tools/open_agent_pr.py",
    ]);
    assert.equal(status, 0, output);
  });

  it("passes its own tests with the planted bug still in place", () => {
    withKitCopy((folder) => {
      const { status, output } = runPython(folder, ["-m", "pytest", "-q", "-p", "no:cacheprovider"]);
      assert.equal(status, 0, output);
      assert.match(output, /\b15 passed\b/u);
    });
  });

  it("shows the wrong score that Kofi reports in assignment 1", () => {
    const { status, output } = runPython(STARTER_KIT_DIR, ["-m", "pulse", "data/2026-w48.csv"]);
    assert.equal(status, 0, output);
    assert.match(output, /^Harbour St\s+NPS \+1$/mu);
    assert.match(output, /^All cafés\s+NPS -4\b/mu);
  });

  it("assignment 2: the practice agent's change keeps every test green", () => {
    withKitCopy((folder) => {
      const setup = runPython(folder, ["-c", PRACTICE_AGENT_SETUP]);
      assert.equal(setup.status, 0, setup.output);
      const { status, output } = runPython(folder, ["-m", "pytest", "-q", "-p", "no:cacheprovider"]);
      assert.equal(status, 0, output);
      assert.match(output, /\b17 passed\b/u);
    });
  });

  it("assignment 2: the practice agent still flags a café with exactly 30 responses", () => {
    withKitCopy((folder) => {
      const setup = runPython(folder, ["-c", PRACTICE_AGENT_SETUP]);
      assert.equal(setup.status, 0, setup.output);
      const { status, output } = runPython(folder, ["-c", EXACTLY_THIRTY]);
      assert.equal(status, 0, output);
      assert.match(output, /thirty flagged: True/u, "the off-by-one at 30 is the review's main finding");
      assert.match(output, /thirty-one flagged: False/u);
    });
  });
});
