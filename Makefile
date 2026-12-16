.PHONY: test demo grafico serve assets check clean

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara884 demo

grafico:
	./bin/ara884 grafico assets/grafico.svg

serve:
	./bin/ara884 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara884 demo
	./bin/ara884 projetar exemplo/piramide.json --svg /tmp/vistas-884.svg
	./bin/ara884 grafico /tmp/grafico-884.svg
	diff assets/grafico.svg /tmp/grafico-884.svg

clean:
	find . -name __pycache__ -type d -exec rm -rf {} + 2>/dev/null || true
