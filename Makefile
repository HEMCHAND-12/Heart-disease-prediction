PYTHON ?= .venv/bin/python
QUEUE_ARGS ?=

.PHONY: all baseline experiments report status test heart-split heart-paper heart-final paper-protocol
.PHONY: queue queue-list queue-status

all: baseline experiments

baseline:
	$(PYTHON) -m scripts.baseline_parsel

experiments:
	mkdir -p results
	nohup sh -c '$(PYTHON) -m scripts.run_experiments --phase1-priority --split both --include-tuned && $(PYTHON) -m scripts.report_results' >> results/phase1.log 2>&1 & echo $$! > results/phase1.pid

report:
	$(PYTHON) -m scripts.report_results

status:
	$(PYTHON) -m scripts.status

test:
	$(PYTHON) -m pytest -q

heart-split:
	$(PYTHON) -m scripts.heart_track split

heart-paper:
	$(PYTHON) -m scripts.heart_track paper

heart-final:
	$(PYTHON) -m scripts.heart_track final

paper-protocol:
	$(PYTHON) -m scripts.paper_protocol_replication both

queue:
	$(PYTHON) -m scripts.run_queue --run $(QUEUE_ARGS)

queue-list:
	$(PYTHON) -m scripts.run_queue --list

queue-status:
	$(PYTHON) -m scripts.run_queue --status
