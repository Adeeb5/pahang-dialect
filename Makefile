.PHONY: test validate stats export

test:
	python3 -m unittest discover -s tests -v

validate:
	python3 -m pahang_dialect validate

stats:
	python3 -m pahang_dialect stats

export:
	python3 -m pahang_dialect export --out build/pahang_sft.jsonl
