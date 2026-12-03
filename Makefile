.PHONY: docker-build build build-full build-pdf build-epub epub clean serve open

docker-build: ## Build the Docker image
	docker compose build

build: docker-build ## Build the site (Docker)
	docker compose run --rm antora npm run build

build-full: docker-build ## Build site + PDF + EPUB (Docker)
	docker compose run --rm antora npm run build:full

build-pdf: docker-build ## Build site + PDF (Docker)
	docker compose run --rm antora npm run build:pdf

build-epub: docker-build ## Build site + EPUB (Docker)
	docker compose run --rm antora npm run build:epub

epub: ## Build the e-reader EPUBs (English, English | Portuguese) -> dist/ (local: Node, Python + Pillow, Chrome)
	npm run build
	python3 scripts/build_epub.py --bilingual $(EPUB_ARGS)

clean: ## Remove build output
	rm -rf build

serve: build ## Build and serve locally on port 8000
	@echo "Serving at http://localhost:8000"
	@cd build/site && python3 -m http.server 8000

open: build ## Build and open in browser
	xdg-open build/site/index.html 2>/dev/null || open build/site/index.html

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}'

.DEFAULT_GOAL := help
