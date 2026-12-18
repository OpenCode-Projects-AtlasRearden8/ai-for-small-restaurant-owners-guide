.PHONY: html serve clean test

html: docs/*.md build.py
	python3 build.py

serve: html
	python3 -m http.server --directory site 8000

clean:
	rm -rf site

test:
	python3 -c "import markdown; print('markdown import OK')"
	python3 build.py && ls site/*.html | wc -l | grep -q '^6$$' && echo "HTML files OK: 6 generated"