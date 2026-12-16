.PHONY: test demo grafico serve assets check clean

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara198 demo

grafico:
	./bin/ara198 grafico assets/grafico.svg

serve:
	./bin/ara198 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara198 grafico /tmp/ara198-grafico-check.svg
	diff assets/grafico.svg /tmp/ara198-grafico-check.svg
	./bin/ara198 demo > /dev/null
	./bin/ara198 plano exemplo/plano.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
