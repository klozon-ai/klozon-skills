"""Read-only capability, installation drift and documented CLI syntax checks."""
from pathlib import Path
import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1] / "skills"
CONTRACT = 3
FEATURES = {"modelParameters": 1, "chatCommandChecks": 1, "retrievalModes": 1, "aiChat": 1, "buildJSON": 1, "bundleContentTimes": 1, "dockerSQLiteVolume": 1, "dockerSSR": 1, "frontendDataAccess": 1, "networkDatabaseInit": 1, "viewOutput": 1, "viewPreflight": 1, "workspaceRequirements": 1, "workspaceAgents": 1, "immutableFields": 1, "managedMedia": 1, "runtimeIdentity": 1, "contentRevision": 1, "publishedChecks": 1, "schemaBounds": 1, "viewArrays": 1, "revisionMedia": 1, "dockerModules": 1, "mediaPermissions": 1, "singleLocale": 1, "industryExamples": 1, "recovery": 1, "services": 1, "handoff": 1, "artifacts": 1, "packages": 1, "governance": 1, "discovery": 1, "changes": 1, "host": 1, "impact": 2, "serviceHost": 1, "intake": 2, "preflight": 1, "workflows": 4, "collaboration": 2, "mcp": 2, "modules": 1, "observations": 1, "fleet": 1, "revisions": 1}


# The explicit template extension has a separate contract from the core catalog.
PAYMENT_FLAGS = {
    "setup": {"modes", "guest", "site-auth", "example", "confirm", "dry-run", "env", "format", "help"},
    "doctor": {"probe", "env", "format", "help"},
}
PAYMENT_MODES = {p + "-" + m for p in ("wechat", "alipay") for m in ("qr", "mini", "app")}


def verify():
    parser = argparse.ArgumentParser()
    parser.add_argument("--klz", default="klz")
    parser.add_argument("--require-docker-runtime", action="store_true",
                        help="also require portable Docker workflow and module fixture support")
    parser.add_argument("--shop", help="also verify examples for the optional klz-shop executable")
    parser.add_argument("--installed", type=Path, help="compare with this installed skills directory")
    parser.add_argument("--payment-extension", type=Path, help="run --help and --example with a reviewed absolute cli.mjs path")
    args = parser.parse_args()
    payment_check = "syntax only"
    exe = shutil.which(args.klz)
    shop = shutil.which(args.shop) if args.shop else None
    issues = []
    if args.shop and not shop:
        issues.append("SHOP_MISSING")
    checks = 0
    info = {}
    if not exe:
        issues.append("CLI_MISSING")
    else:
        exe = str(Path(exe).resolve())
        env = {k:v for k,v in os.environ.items() if not k.startswith(("KLZ_", "KLOZON_", "SHOP_"))}
        with tempfile.TemporaryDirectory() as tmp:
            def run(*argv, binary=exe):
                return subprocess.run([binary,*argv], env=env, cwd=tmp, text=True,
                                      capture_output=True, timeout=15, check=True).stdout

            info = json.loads(run("version","--format","json"))["data"]
            if info.get("version", "").removeprefix("v").split("+")[0] != "1.3.4":
                issues.append("CLI_VERSION_MISMATCH expected 1.3.4")
            if info.get("operationContract") != CONTRACT:
                issues.append("CLI_CONTRACT_MISMATCH")
            required = FEATURES.copy()
            if args.require_docker_runtime:
                required.update(dockerRuntimeContracts=1, dockerSSRLoopback=1, moduleFixtureDialects=1)
            for feature, version in required.items():
                if info.get("features",{}).get(feature,0) < version:
                    issues.append("FEATURE_MISSING " + feature)
            commands = {}
            if not issues:
                catalog = json.loads(run("help", "--format", "json"))["data"]
                if catalog.get("version") != 1 or not catalog.get("operations"):
                    issues.append("DISCOVERY_INVALID")
                for op in catalog["operations"]:
                    parts = tuple(op["path"].split())
                    for i, part in enumerate(parts):
                        commands.setdefault(parts[:i], (set(), set()))[0].add(part)
                    commands[parts] = set(), set(op["flags"])
            if args.payment_extension and not issues:
                entry = args.payment_extension
                if not entry.is_absolute() or entry.is_symlink() or not entry.is_file() or entry.name != "cli.mjs":
                    issues.append("PAYMENT_EXTENSION_INVALID")
                else:
                    # Never discover an extension from the workspace or inherit merchant settings.
                    clean = {k: env[k] for k in ("PATH", "SystemRoot", "WINDIR") if k in env}
                    clean.update(KLZ_EXTENSION_PAYMENT=str(entry), HOME=tmp, USERPROFILE=tmp)
                    def payment(*argv):
                        return subprocess.run([exe, "payment", *argv], cwd=tmp, env=clean, text=True,
                                              capture_output=True, check=True, timeout=15).stdout
                    try:
                        help_text = payment("--help")
                        if any("klz payment " + name not in help_text for name in PAYMENT_FLAGS):
                            issues.append("PAYMENT_HELP_INVALID")
                        for mode in sorted(PAYMENT_MODES):
                            example = payment("setup", "--example", "--modes", mode)
                            if "PAY_PUBLIC_ORIGIN=" not in example or not all(
                                re.fullmatch(r"[A-Z0-9_]+=", line) for line in example.splitlines()
                            ):
                                issues.append("PAYMENT_EXAMPLE_INVALID " + mode)
                        payment_check = "help and six blank checklists"
                    except (OSError, subprocess.SubprocessError):
                        issues.append("PAYMENT_EXTENSION_UNAVAILABLE")
            cache = {}

            def help_for(path, binary=exe):
                if binary == exe:
                    return commands[path]
                key = (binary, path)
                if key not in cache:
                    help_text = run(*path, "--help", binary=binary)
                    section = help_text.split("Usage:")[-1].split("Flags:")[0]
                    subs = set(re.findall(r"^  ([a-z][\w-]*) +",section,re.M)) - {"klz", "klz-shop"}
                    flags = set(re.findall(r"--([a-z][\w-]*)",help_text))
                    cache[key] = subs, flags
                return cache[key]

            if not issues:
                for path in ROOT.glob("**/*.md"):
                    for line, text in enumerate(path.read_text().splitlines(), 1):
                        if text.startswith("description:"):
                            continue
                        match = re.match(r"^\s*klz-shop ([a-z][\w-]*)\b(.*)", text)
                        if shop and match:
                            binary = str(Path(shop).resolve())
                            checks += 1
                            if match[1] not in help_for((), binary)[0]:
                                issues.append(f"{path.name}:{line} unknown command klz-shop {match[1]}")
                            else:
                                flags = help_for((match[1],), binary)[1]
                                for flag in re.findall(r"--([a-z][\w-]*)", match[2]):
                                    if flag not in flags:
                                        issues.append(f"{path.name}:{line} unknown flag --{flag}")
                        for hit in re.finditer(r"\bklz ([a-z][\w-]*(?: [a-z][\w-]*){0,3})([^`|&]*)",text):
                            words = hit[1].split()
                            if words[0] == "payment":
                                checks += 1
                                rest = hit[2].split("klz ")[0]
                                if len(words) == 1 and rest.strip() == "--help":
                                    continue
                                if len(words) != 2 or words[1] not in PAYMENT_FLAGS:
                                    issues.append(f"{path.name}:{line} unknown payment subcommand")
                                    continue
                                for flag in re.findall(r"--([a-z][\w-]*)", rest):
                                    if flag not in PAYMENT_FLAGS[words[1]]:
                                        issues.append(f"{path.name}:{line} unknown payment flag --{flag}")
                                for modes in re.findall(r"--modes[= ]+([a-z,-]+)", rest):
                                    if not set(modes.split(",")) <= PAYMENT_MODES:
                                        issues.append(f"{path.name}:{line} invalid payment modes")
                                continue
                            command=()
                            for word in hit[1].split():
                                subs,_=help_for(command)
                                if not subs:
                                    break
                                if word not in subs:
                                    issues.append(f"{path.name}:{line} unknown command {' '.join(command)} {word}")
                                    break
                                command += (word,)
                            if not command:
                                continue
                            checks += 1
                            subs,flags = help_for(command)
                            if not subs:
                                for flag in re.findall(r"--([a-z][\w-]*)",hit[2].split("klz ")[0]):
                                    if flag not in flags:
                                        issues.append(f"{path.name}:{line} unknown flag --{flag}")
    # Role skills can be loaded independently of the router.
    for role in ("klozon", "klozon-fullstack", "klozon-growth", "klozon-orchestrator"):
        entry = ROOT / role / "SKILL.md"
        guide = entry.read_text() if entry.is_file() else ""
        for required in ("SSR", "packaging scripts", "must never connect directly to a database",
                         "read-only", "klz serve", "official SDK"):
            if required not in guide:
                issues.append(f"DATA_ACCESS_RULE_MISSING {role}: {required}")
    for name in ("new-site", "quickstart", "template-sdk", "site-acceptance"):
        path = ROOT / "klozon-fullstack" / "references" / (name + ".md")
        for number, line in enumerate(path.read_text().splitlines(), 1):
            if re.search(r"\bklz new\b[^`]*--from-dir\b", line):
                issues.append(f"NONPORTABLE_STARTER_EXAMPLE {path.name}:{number}")
    # A combined setup request must lead to the preflight checklist even
    # when another part of the prompt mentions payments or business modules.
    fullstack = ROOT / "klozon-fullstack"
    for document in ("SKILL.md", "references/new-site.md"):
        if "site-acceptance.md" not in (fullstack / document).read_text():
            issues.append("SITE_ACCEPTANCE_UNREACHABLE " + document)
    if not issues:
        for command, permission in {"upload": "media:upload", "batch": "media:upload",
                                    "list": "media:read", "delete": "media:delete"}.items():
            if not any(op["path"] == "media " + command and op.get("permission") == permission
                       for op in catalog["operations"]):
                issues.append("MEDIA_PERMISSION_MISMATCH " + command)
    checklist = (fullstack / "references/site-acceptance.md").read_text()
    for marker in ("--locale zh-CN", "--with-examples", "exampleCounts", "media:read", "media:delete"):
        if marker not in checklist:
            issues.append("SITE_ACCEPTANCE_MISSING " + marker)

    for entry in ROOT.glob("*/SKILL.md"):
        if f'operation-contract: "{CONTRACT}"' not in entry.read_text():
            issues.append("SKILL_CONTRACT_MISSING " + entry.parent.name)
        for source in entry.parent.rglob("*.md"):
            for ref in re.findall(r"\]\(([^)]+\.md)(?:#[^)]*)?\)",source.read_text()):
                if not ref.startswith(("https:", "http:")) and not (source.parent/ref).is_file():
                    issues.append(f"REFERENCE_MISSING {source.name} {ref}")
        if args.installed:
            for source in entry.parent.rglob("*.md"):
                dest = args.installed/source.relative_to(ROOT)
                if not dest.is_file() or dest.read_bytes()!=source.read_bytes():
                    issues.append("INSTALLED_DRIFT " + str(source.relative_to(ROOT)))
    print(json.dumps(dict(ok=not issues,executable=exe,version=info.get("version"),commit=info.get("commit"),
                          requiredContract=CONTRACT,installedVerified=bool(args.installed and not issues),checkedExamples=checks,paymentExtension=payment_check,issues=issues),indent=2))
    return int(bool(issues))


if __name__=="__main__":
    raise SystemExit(verify())
