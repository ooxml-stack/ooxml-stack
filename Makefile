.PHONY: evidence-hygiene lint repo-hygiene test workspace-init

workspace-init:
	@python3 -m scripts.workspace_agents --workspace "$$WORKSPACE"

evidence-hygiene:
	@python3 scripts/check_evidence_retention.py

lint:
	python3 scripts/check_action_pins.py
	python3 scripts/check_dependency_notices.py
	python3 scripts/size_report.py --check
	python3 scripts/check_evidence_redaction.py

repo-hygiene: evidence-hygiene
	@python3 scripts/audit_repo_hygiene.py $(if $(STRICT_HISTORY),--strict-history,)

test:
	@PYTHONPATH=. python3 -m pytest
