#!/usr/bin/env python3
"""
Validate Skills - Integration validation script for Arcana domain skills.

Checks:
1. All skills load via SkillMatcher
2. Trigger matching for ERP keywords
3. Trigger matching for CRM+IA keywords
4. Trigger matching for UX+IA keywords
5. All prompt files load correctly (no read errors)
6. ContextAnalyzer detects ERP and CRM regulatory needs
7. RequirementsEngineer detects ERP and CRM entities
8. Summary report with pass/fail for each check
"""

import sys
from pathlib import Path

# Ensure project root is in path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from skills.skill_matcher import SkillMatcher
from arcana_builder.context_analyzer import ContextAnalyzer
from arcana_builder.requirements_engineer import RequirementsEngineer


def run_checks():
    """Run all validation checks and return results."""
    results = []

    # ---------------------------------------------------------------
    # CHECK 1: All skills load via SkillMatcher
    # ---------------------------------------------------------------
    try:
        matcher = SkillMatcher()
        available = matcher.list_available()
        skill_names = [s.name for s in available]
        count = len(available)
        passed = count >= 9
        results.append({
            "name": "All skills load via SkillMatcher",
            "passed": passed,
            "detail": f"{count} skills loaded: {', '.join(skill_names)}",
        })
    except Exception as e:
        results.append({
            "name": "All skills load via SkillMatcher",
            "passed": False,
            "detail": f"Error: {e}",
        })
        # Can't continue without the matcher
        return results

    # ---------------------------------------------------------------
    # CHECK 2: Trigger matching for ERP keywords
    # ---------------------------------------------------------------
    try:
        erp_input = "necesito un sistema erp con modulo contable y planilla"
        erp_matches = matcher.match(erp_input)
        erp_skill_names = [s.config.name for s in erp_matches]
        passed = "ERP Systems" in erp_skill_names
        results.append({
            "name": "ERP skill triggers on ERP keywords",
            "passed": passed,
            "detail": f"Matched skills: {erp_skill_names}",
        })
    except Exception as e:
        results.append({
            "name": "ERP skill triggers on ERP keywords",
            "passed": False,
            "detail": f"Error: {e}",
        })

    # ---------------------------------------------------------------
    # CHECK 3: Trigger matching for CRM+IA keywords
    # ---------------------------------------------------------------
    try:
        crm_input = "sistema crm con gestion de clientes y leads con ia"
        crm_matches = matcher.match(crm_input)
        crm_skill_names = [s.config.name for s in crm_matches]
        passed = "CRM + Inteligencia Artificial" in crm_skill_names
        results.append({
            "name": "CRM+IA skill triggers on CRM keywords",
            "passed": passed,
            "detail": f"Matched skills: {crm_skill_names}",
        })
    except Exception as e:
        results.append({
            "name": "CRM+IA skill triggers on CRM keywords",
            "passed": False,
            "detail": f"Error: {e}",
        })

    # ---------------------------------------------------------------
    # CHECK 4: Trigger matching for UX+IA keywords
    # ---------------------------------------------------------------
    try:
        ux_input = "necesito mejorar la experiencia de usuario con wireframe y test de usabilidad"
        ux_matches = matcher.match(ux_input)
        ux_skill_names = [s.config.name for s in ux_matches]
        passed = "UX + Inteligencia Artificial" in ux_skill_names
        results.append({
            "name": "UX+IA skill triggers on UX keywords",
            "passed": passed,
            "detail": f"Matched skills: {ux_skill_names}",
        })
    except Exception as e:
        results.append({
            "name": "UX+IA skill triggers on UX keywords",
            "passed": False,
            "detail": f"Error: {e}",
        })

    # ---------------------------------------------------------------
    # CHECK 5: All prompt files load correctly
    # ---------------------------------------------------------------
    try:
        all_prompts_ok = True
        prompt_errors = []
        for skill_name in ["erp", "crm_ia", "ux_ia"]:
            skill_dir = project_root / "skills" / skill_name / "prompts"
            if not skill_dir.exists():
                all_prompts_ok = False
                prompt_errors.append(f"{skill_name}: prompts/ directory missing")
                continue
            prompt_files = list(skill_dir.glob("*.md"))
            if not prompt_files:
                all_prompts_ok = False
                prompt_errors.append(f"{skill_name}: no .md files in prompts/")
                continue
            for pf in prompt_files:
                try:
                    content = pf.read_text(encoding="utf-8")
                    if len(content) < 10:
                        all_prompts_ok = False
                        prompt_errors.append(f"{skill_name}/{pf.name}: file too short ({len(content)} chars)")
                except Exception as read_err:
                    all_prompts_ok = False
                    prompt_errors.append(f"{skill_name}/{pf.name}: {read_err}")

        detail = "All prompt files loaded successfully" if all_prompts_ok else "; ".join(prompt_errors)
        results.append({
            "name": "All prompt files load correctly",
            "passed": all_prompts_ok,
            "detail": detail,
        })
    except Exception as e:
        results.append({
            "name": "All prompt files load correctly",
            "passed": False,
            "detail": f"Error: {e}",
        })

    # ---------------------------------------------------------------
    # CHECK 6: ContextAnalyzer detects ERP and CRM regulatory needs
    # ---------------------------------------------------------------
    try:
        analyzer = ContextAnalyzer()

        # Check ERP domain exists
        erp_domain_ok = "erp" in analyzer.REGULATORY_DOMAINS
        # Check CRM domain exists
        crm_domain_ok = "crm" in analyzer.REGULATORY_DOMAINS

        # Test ERP detection
        erp_analysis = analyzer.analyze("sistema erp para gestion empresarial", [], [])
        erp_detected = any(r.domain == "erp" for r in erp_analysis.regulatory_requirements)

        # Test CRM detection
        crm_analysis = analyzer.analyze("crm con gestion de clientes y leads", [], [])
        crm_detected = any(r.domain == "crm" for r in crm_analysis.regulatory_requirements)

        passed = erp_domain_ok and crm_domain_ok and erp_detected and crm_detected
        details = []
        details.append(f"ERP domain in REGULATORY_DOMAINS: {erp_domain_ok}")
        details.append(f"CRM domain in REGULATORY_DOMAINS: {crm_domain_ok}")
        details.append(f"ERP regulatory detected on input: {erp_detected}")
        details.append(f"CRM regulatory detected on input: {crm_detected}")
        results.append({
            "name": "ContextAnalyzer detects ERP and CRM regulatory needs",
            "passed": passed,
            "detail": "; ".join(details),
        })
    except Exception as e:
        results.append({
            "name": "ContextAnalyzer detects ERP and CRM regulatory needs",
            "passed": False,
            "detail": f"Error: {e}",
        })

    # ---------------------------------------------------------------
    # CHECK 7: RequirementsEngineer detects ERP and CRM entities
    # ---------------------------------------------------------------
    try:
        engineer = RequirementsEngineer()

        # Test ERP entities
        erp_result = engineer.analyze("sistema erp con modulo de planilla y orden de compra")
        erp_entity_names = [e["name"] for e in erp_result.proposed_entities]
        erp_entities_found = (
            "ERPModule" in erp_entity_names
            and "Module" in erp_entity_names
            and "Payroll" in erp_entity_names
            and "PurchaseOrder" in erp_entity_names
        )

        # Test CRM entities
        crm_result = engineer.analyze("crm con leads y oportunidad y campana")
        crm_entity_names = [e["name"] for e in crm_result.proposed_entities]
        crm_entities_found = (
            "Lead" in crm_entity_names
            and "Opportunity" in crm_entity_names
        )

        passed = erp_entities_found and crm_entities_found
        details = []
        details.append(f"ERP entities (ERPModule, Module, Payroll, PurchaseOrder): {erp_entities_found}")
        details.append(f"  Found: {erp_entity_names}")
        details.append(f"CRM entities (Lead, Opportunity): {crm_entities_found}")
        details.append(f"  Found: {crm_entity_names}")
        results.append({
            "name": "RequirementsEngineer detects ERP and CRM entities",
            "passed": passed,
            "detail": "; ".join(details),
        })
    except Exception as e:
        results.append({
            "name": "RequirementsEngineer detects ERP and CRM entities",
            "passed": False,
            "detail": f"Error: {e}",
        })

    return results


def print_report(results):
    """Print a formatted summary report."""
    print("=" * 70)
    print("  ARCANA SKILLS VALIDATION REPORT")
    print("=" * 70)
    print()

    total = len(results)
    passed = sum(1 for r in results if r["passed"])
    failed = total - passed

    for i, result in enumerate(results, 1):
        status = "PASS" if result["passed"] else "FAIL"
        icon = "[OK]" if result["passed"] else "[!!]"
        print(f"  {icon} Check {i}: {result['name']}")
        print(f"       Status: {status}")
        print(f"       Detail: {result['detail']}")
        print()

    print("-" * 70)
    print(f"  SUMMARY: {passed}/{total} checks passed, {failed} failed")
    print("-" * 70)

    if failed == 0:
        print("  All checks passed! Skills integration is valid.")
    else:
        print("  Some checks failed. Please review the details above.")

    print("=" * 70)

    return failed == 0


if __name__ == "__main__":
    results = run_checks()
    all_passed = print_report(results)
    sys.exit(0 if all_passed else 1)
