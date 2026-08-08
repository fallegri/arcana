"""
Tests de integracion para los skills de dominio (ERP, CRM+IA, UX+IA).

Verifica:
- Carga correcta de skills via SkillMatcher
- Activacion de triggers esperados (positivos)
- No activacion en contextos incorrectos (falsos positivos)
- Deteccion de entidades ERP/CRM en RequirementsEngineer
- Deteccion de dominios regulatorios en ContextAnalyzer
- Manejo de caracteres sin tilde (campana -> Campaign)
"""

import sys
from pathlib import Path

import pytest

# Ensure project root is in path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from skills.skill_matcher import SkillMatcher
from arcana_builder.context_analyzer import ContextAnalyzer
from arcana_builder.requirements_engineer import RequirementsEngineer


# ═══════════════════════════════════════════════════════════════
# FIXTURES
# ═══════════════════════════════════════════════════════════════

@pytest.fixture
def matcher():
    """SkillMatcher instance with all skills loaded."""
    return SkillMatcher()


@pytest.fixture
def context_analyzer():
    """ContextAnalyzer instance."""
    return ContextAnalyzer()


@pytest.fixture
def requirements_engineer():
    """RequirementsEngineer instance."""
    return RequirementsEngineer()


# ═══════════════════════════════════════════════════════════════
# TEST: SKILL LOADING
# ═══════════════════════════════════════════════════════════════

class TestSkillLoading:
    """Verifica que todos los skills se cargan correctamente."""

    def test_all_skills_load(self, matcher):
        """Deben cargarse al menos 9 skills (6 existentes + 3 nuevos)."""
        available = matcher.list_available()
        assert len(available) >= 9, f"Expected >= 9 skills, got {len(available)}"

    def test_erp_skill_exists(self, matcher):
        """El skill ERP Systems debe estar disponible."""
        names = [s.name for s in matcher.list_available()]
        assert "ERP Systems" in names

    def test_crm_skill_exists(self, matcher):
        """El skill CRM + Inteligencia Artificial debe estar disponible."""
        names = [s.name for s in matcher.list_available()]
        assert "CRM + Inteligencia Artificial" in names

    def test_ux_skill_exists(self, matcher):
        """El skill UX + Inteligencia Artificial debe estar disponible."""
        names = [s.name for s in matcher.list_available()]
        assert "UX + Inteligencia Artificial" in names


# ═══════════════════════════════════════════════════════════════
# TEST: ERP TRIGGER MATCHING (POSITIVOS)
# ═══════════════════════════════════════════════════════════════

class TestERPTriggers:
    """Verifica que el skill ERP se activa en contextos correctos."""

    def test_erp_activates_on_erp_keyword(self, matcher):
        """El termino 'erp' debe activar el skill ERP."""
        results = matcher.match("necesito un sistema erp para manufactura")
        names = [s.config.name for s in results]
        assert "ERP Systems" in names

    def test_erp_activates_on_sap(self, matcher):
        """El termino 'sap' debe activar el skill ERP."""
        results = matcher.match("migracion desde sap a sistema nuevo")
        names = [s.config.name for s in results]
        assert "ERP Systems" in names

    def test_erp_activates_on_mrp(self, matcher):
        """El termino 'mrp' debe activar el skill ERP."""
        results = matcher.match("necesito planificacion mrp")
        names = [s.config.name for s in results]
        assert "ERP Systems" in names

    def test_erp_activates_on_planificacion_de_recursos(self, matcher):
        """La frase 'planificacion de recursos' debe activar el skill ERP."""
        results = matcher.match("sistema de planificacion de recursos empresariales")
        names = [s.config.name for s in results]
        assert "ERP Systems" in names

    def test_erp_activates_on_odoo(self, matcher):
        """El termino 'odoo' debe activar el skill ERP."""
        results = matcher.match("implementacion de odoo para la empresa")
        names = [s.config.name for s in results]
        assert "ERP Systems" in names


# ═══════════════════════════════════════════════════════════════
# TEST: ERP FALSE POSITIVE PREVENTION
# ═══════════════════════════════════════════════════════════════

class TestERPFalsePositives:
    """Verifica que el skill ERP NO se activa en contextos incorrectos."""

    def test_tienda_online_does_not_trigger_erp(self, matcher):
        """'tienda online con carrito de compras' no debe activar ERP."""
        results = matcher.match("tienda online con carrito de compras")
        names = [s.config.name for s in results]
        assert "ERP Systems" not in names, (
            f"ERP should not activate on e-commerce input. Got: {names}"
        )

    def test_modulo_de_login_does_not_trigger_erp(self, matcher):
        """'modulo de login' no debe activar ERP (modulo es generico)."""
        results = matcher.match("modulo de login con 2FA")
        names = [s.config.name for s in results]
        assert "ERP Systems" not in names, (
            f"ERP should not activate on generic 'modulo' usage. Got: {names}"
        )

    def test_produccion_musical_does_not_trigger_erp(self, matcher):
        """'produccion musical' no debe activar ERP."""
        results = matcher.match("sistema de produccion musical")
        names = [s.config.name for s in results]
        assert "ERP Systems" not in names, (
            f"ERP should not activate on 'produccion musical'. Got: {names}"
        )

    def test_ventas_de_garage_does_not_trigger_erp(self, matcher):
        """'ventas de garage' no debe activar ERP."""
        results = matcher.match("app de ventas de garage con inventario")
        names = [s.config.name for s in results]
        assert "ERP Systems" not in names, (
            f"ERP should not activate on casual 'ventas' usage. Got: {names}"
        )

    def test_generic_compras_does_not_trigger_erp(self, matcher):
        """'compras online' no debe activar ERP."""
        results = matcher.match("quiero hacer compras online de ropa")
        names = [s.config.name for s in results]
        assert "ERP Systems" not in names, (
            f"ERP should not activate on casual 'compras'. Got: {names}"
        )

    def test_interprete_does_not_trigger_erp(self, matcher):
        """'interprete de comandos' no debe activar ERP (erp es subcadena de interprete)."""
        results = matcher.match("interprete de comandos")
        names = [s.config.name for s in results]
        assert "ERP Systems" not in names, (
            f"ERP should not activate on 'interprete' (substring 'erp'). Got: {names}"
        )

    def test_interpolation_does_not_trigger_erp(self, matcher):
        """'interpolation engine' no debe activar ERP (erp es subcadena de interpolation)."""
        results = matcher.match("interpolation engine for data processing")
        names = [s.config.name for s in results]
        assert "ERP Systems" not in names, (
            f"ERP should not activate on 'interpolation' (substring 'erp'). Got: {names}"
        )

    def test_excerpt_does_not_trigger_erp(self, matcher):
        """'excerpt from document' no debe activar ERP."""
        results = matcher.match("show an excerpt from the document")
        names = [s.config.name for s in results]
        assert "ERP Systems" not in names, (
            f"ERP should not activate on 'excerpt' (substring 'erp'). Got: {names}"
        )


# ═══════════════════════════════════════════════════════════════
# TEST: CRM TRIGGER MATCHING
# ═══════════════════════════════════════════════════════════════

class TestCRMTriggers:
    """Verifica activacion correcta del skill CRM+IA."""

    def test_crm_activates_on_crm_keyword(self, matcher):
        """El termino 'crm' debe activar el skill CRM+IA."""
        results = matcher.match("sistema crm con inteligencia artificial")
        names = [s.config.name for s in results]
        assert "CRM + Inteligencia Artificial" in names

    def test_crm_activates_on_lead(self, matcher):
        """El termino 'lead' debe activar el skill CRM+IA."""
        results = matcher.match("necesito gestionar leads de marketing")
        names = [s.config.name for s in results]
        assert "CRM + Inteligencia Artificial" in names

    def test_crm_activates_on_gestion_de_clientes(self, matcher):
        """La frase 'gestion de clientes' debe activar CRM+IA."""
        results = matcher.match("plataforma de gestion de clientes")
        names = [s.config.name for s in results]
        assert "CRM + Inteligencia Artificial" in names

    def test_contactos_alone_does_not_trigger_crm(self, matcher):
        """'contactos' sola no debe activar CRM+IA (demasiado generico)."""
        results = matcher.match("app de contactos personal")
        names = [s.config.name for s in results]
        assert "CRM + Inteligencia Artificial" not in names, (
            f"CRM should not activate on generic 'contactos'. Got: {names}"
        )

    def test_leadership_does_not_trigger_crm(self, matcher):
        """'leadership' no debe activar CRM+IA (lead es subcadena de leadership)."""
        results = matcher.match("leadership training platform")
        names = [s.config.name for s in results]
        assert "CRM + Inteligencia Artificial" not in names, (
            f"CRM should not activate on 'leadership' (substring 'lead'). Got: {names}"
        )

    def test_misleading_does_not_trigger_crm(self, matcher):
        """'misleading' no debe activar CRM+IA (lead es subcadena de misleading)."""
        results = matcher.match("misleading content detector")
        names = [s.config.name for s in results]
        assert "CRM + Inteligencia Artificial" not in names, (
            f"CRM should not activate on 'misleading' (substring 'lead'). Got: {names}"
        )


# ═══════════════════════════════════════════════════════════════
# TEST: UX+IA TRIGGER MATCHING
# ═══════════════════════════════════════════════════════════════

class TestUXTriggers:
    """Verifica activacion correcta del skill UX+IA."""

    def test_ux_activates_on_experiencia_de_usuario(self, matcher):
        """'experiencia de usuario' debe activar UX+IA."""
        results = matcher.match("mejorar la experiencia de usuario")
        names = [s.config.name for s in results]
        assert "UX + Inteligencia Artificial" in names

    def test_ux_activates_on_wireframe(self, matcher):
        """'wireframe' debe activar UX+IA."""
        results = matcher.match("crear wireframe de la aplicacion")
        names = [s.config.name for s in results]
        assert "UX + Inteligencia Artificial" in names

    def test_ux_activates_on_usabilidad(self, matcher):
        """'usabilidad' debe activar UX+IA."""
        results = matcher.match("test de usabilidad del sistema")
        names = [s.config.name for s in results]
        assert "UX + Inteligencia Artificial" in names

    def test_ui_alone_does_not_trigger_ux(self, matcher):
        """'ui' sola como substring no debe activar UX+IA."""
        results = matcher.match("requisito del circuito")
        names = [s.config.name for s in results]
        assert "UX + Inteligencia Artificial" not in names, (
            f"UX should not activate on substring 'ui' in other words. Got: {names}"
        )

    def test_prototipo_alone_does_not_trigger_ux(self, matcher):
        """'prototipo' generico no debe activar UX+IA."""
        results = matcher.match("prototipo de cohete")
        names = [s.config.name for s in results]
        assert "UX + Inteligencia Artificial" not in names, (
            f"UX should not activate on generic 'prototipo'. Got: {names}"
        )

    def test_personalizacion_alone_does_not_trigger_ux(self, matcher):
        """'personalizacion' generica no debe activar UX+IA."""
        results = matcher.match("quiero personalizar mi perfil con personalizacion de colores")
        names = [s.config.name for s in results]
        assert "UX + Inteligencia Artificial" not in names, (
            f"UX should not activate on generic 'personalizacion'. Got: {names}"
        )

    def test_luxury_does_not_trigger_ux(self, matcher):
        """'luxury' no debe activar UX+IA (ux es subcadena de luxury)."""
        results = matcher.match("luxury hotel booking app")
        names = [s.config.name for s in results]
        assert "UX + Inteligencia Artificial" not in names, (
            f"UX should not activate on 'luxury' (substring 'ux'). Got: {names}"
        )

    def test_tuxedo_does_not_trigger_ux(self, matcher):
        """'tuxedo' no debe activar UX+IA (ux es subcadena de tuxedo)."""
        results = matcher.match("tuxedo rental management system")
        names = [s.config.name for s in results]
        assert "UX + Inteligencia Artificial" not in names, (
            f"UX should not activate on 'tuxedo' (substring 'ux'). Got: {names}"
        )

    def test_redux_does_not_trigger_ux(self, matcher):
        """'redux' no debe activar UX+IA (ux es subcadena de redux)."""
        results = matcher.match("redux state management library")
        names = [s.config.name for s in results]
        assert "UX + Inteligencia Artificial" not in names, (
            f"UX should not activate on 'redux' (substring 'ux'). Got: {names}"
        )


# ═══════════════════════════════════════════════════════════════
# TEST: ENTITY DETECTION (RequirementsEngineer)
# ═══════════════════════════════════════════════════════════════

class TestEntityDetection:
    """Verifica deteccion de entidades ERP/CRM."""

    def test_erp_entities_detected(self, requirements_engineer):
        """Debe detectar entidades ERP: ERPModule, Payroll, PurchaseOrder."""
        result = requirements_engineer.analyze("sistema erp con planilla y orden de compra")
        entity_names = [e["name"] for e in result.proposed_entities]
        assert "ERPModule" in entity_names
        assert "Payroll" in entity_names
        assert "PurchaseOrder" in entity_names

    def test_crm_lead_entity_detected(self, requirements_engineer):
        """Debe detectar la entidad Lead."""
        result = requirements_engineer.analyze("crm con leads de marketing")
        entity_names = [e["name"] for e in result.proposed_entities]
        assert "Lead" in entity_names

    def test_crm_opportunity_entity_detected(self, requirements_engineer):
        """Debe detectar la entidad Opportunity."""
        result = requirements_engineer.analyze("gestion de oportunidad de venta")
        entity_names = [e["name"] for e in result.proposed_entities]
        assert "Opportunity" in entity_names

    def test_campaign_detected_without_tilde(self, requirements_engineer):
        """'campana' (sin tilde) debe detectar la entidad Campaign."""
        result = requirements_engineer.analyze("campana de marketing para leads")
        entity_names = [e["name"] for e in result.proposed_entities]
        assert "Campaign" in entity_names, (
            f"Campaign should be detected from 'campana' (without tilde). Got: {entity_names}"
        )

    def test_campaign_detected_with_tilde(self, requirements_engineer):
        """'campaña' (con tilde) debe detectar la entidad Campaign."""
        result = requirements_engineer.analyze("campaña de marketing para leads")
        entity_names = [e["name"] for e in result.proposed_entities]
        assert "Campaign" in entity_names, (
            f"Campaign should be detected from 'campaña' (with tilde). Got: {entity_names}"
        )


# ═══════════════════════════════════════════════════════════════
# TEST: CONTEXT ANALYZER - REGULATORY DOMAINS
# ═══════════════════════════════════════════════════════════════

class TestContextAnalyzer:
    """Verifica deteccion de dominios regulatorios."""

    def test_erp_regulatory_domain_exists(self, context_analyzer):
        """El dominio regulatorio 'erp' debe existir."""
        assert "erp" in context_analyzer.REGULATORY_DOMAINS

    def test_crm_regulatory_domain_exists(self, context_analyzer):
        """El dominio regulatorio 'crm' debe existir."""
        assert "crm" in context_analyzer.REGULATORY_DOMAINS

    def test_erp_regulatory_detected(self, context_analyzer):
        """El ContextAnalyzer debe detectar necesidad regulatoria ERP."""
        analysis = context_analyzer.analyze("sistema erp para gestion empresarial", [], [])
        assert analysis.needs_regulatory_context
        domains = [r.domain for r in analysis.regulatory_requirements]
        assert "erp" in domains

    def test_crm_regulatory_detected(self, context_analyzer):
        """El ContextAnalyzer debe detectar necesidad regulatoria CRM."""
        analysis = context_analyzer.analyze("crm con gestion de clientes", [], [])
        assert analysis.needs_regulatory_context
        domains = [r.domain for r in analysis.regulatory_requirements]
        assert "crm" in domains

    def test_inventario_does_not_double_trigger_erp_ecommerce(self, context_analyzer):
        """'tienda con inventario' no debe activar dominio regulatorio ERP."""
        analysis = context_analyzer.analyze("tienda online con inventario de productos", [], [])
        domains = [r.domain for r in analysis.regulatory_requirements]
        # ecommerce should trigger (via 'tienda')
        assert "comercio electrónico" in domains
        # ERP should NOT trigger just from 'inventario'
        assert "erp" not in domains, (
            f"ERP regulatory should not trigger on 'inventario' alone. Got domains: {domains}"
        )

    def test_cicd_pipeline_does_not_trigger_crm_regulatory(self, context_analyzer):
        """'ci/cd pipeline automatizado' no debe activar dominio regulatorio CRM."""
        analysis = context_analyzer.analyze("ci/cd pipeline automatizado para deploy", [], [])
        domains = [r.domain for r in analysis.regulatory_requirements]
        assert "crm" not in domains, (
            f"CRM regulatory should not trigger on generic 'pipeline'. Got domains: {domains}"
        )

    def test_data_pipeline_does_not_trigger_crm_regulatory(self, context_analyzer):
        """'pipeline de datos' no debe activar dominio regulatorio CRM."""
        analysis = context_analyzer.analyze("pipeline de datos para machine learning", [], [])
        domains = [r.domain for r in analysis.regulatory_requirements]
        assert "crm" not in domains, (
            f"CRM regulatory should not trigger on 'pipeline de datos'. Got domains: {domains}"
        )

    def test_pipeline_de_ventas_triggers_crm_regulatory(self, context_analyzer):
        """'pipeline de ventas' SI debe activar dominio regulatorio CRM."""
        analysis = context_analyzer.analyze("gestionar pipeline de ventas y clientes", [], [])
        domains = [r.domain for r in analysis.regulatory_requirements]
        assert "crm" in domains, (
            f"CRM regulatory should trigger on 'pipeline de ventas'. Got domains: {domains}"
        )


# ═══════════════════════════════════════════════════════════════
# TEST: PROMPT FILES EXIST AND LOAD
# ═══════════════════════════════════════════════════════════════

class TestPromptFiles:
    """Verifica que los archivos de prompts existen y se cargan."""

    @pytest.mark.parametrize("skill_name,expected_prompts", [
        ("erp", ["modules", "architectures", "implementation", "questionnaire"]),
        ("crm_ia", ["fundamentals", "ai_integration", "implementation", "questionnaire"]),
        ("ux_ia", ["methodology", "ai_techniques", "evaluation", "questionnaire"]),
    ])
    def test_prompt_files_exist_and_load(self, matcher, skill_name, expected_prompts):
        """Cada skill debe tener sus archivos de prompt cargados."""
        # Use specific trigger phrases that activate each skill
        match_inputs = {
            "erp": "sistema erp empresarial",
            "crm_ia": "sistema crm para clientes",
            "ux_ia": "experiencia de usuario",
        }
        results = matcher.match(match_inputs[skill_name])
        skill = next((s for s in results if skill_name in s.config.name.lower() or
                      (skill_name == "erp" and s.config.name == "ERP Systems") or
                      (skill_name == "crm_ia" and "CRM" in s.config.name) or
                      (skill_name == "ux_ia" and "UX" in s.config.name)), None)
        assert skill is not None, f"Skill {skill_name} not found in match results"
        for prompt_name in expected_prompts:
            assert prompt_name in skill.prompts, (
                f"Prompt '{prompt_name}' missing from skill {skill_name}. "
                f"Available: {list(skill.prompts.keys())}"
            )
            assert len(skill.prompts[prompt_name]) > 10, (
                f"Prompt '{prompt_name}' in skill {skill_name} is too short"
            )


# Allow running as standalone script
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
