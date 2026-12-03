MANIFEST_FILES = .github/workflows/verify-suffix-profiles.yml Makefile \
                 audit/check_paper.py audit/verify_minima.py audit/verify_suffix_profiles.cpp \
                 paper/paper_en.pdf paper/paper_en.tex

.PHONY: all paper check-paper refresh-manifest clean
all: paper refresh-manifest

paper:
	cd paper && latexmk -pdf -halt-on-error -interaction=nonstopmode paper_en.tex

refresh-manifest: paper
	sha256sum $(MANIFEST_FILES) > SHA256SUMS

check-paper:
	sha256sum -c SHA256SUMS
	python3 audit/check_paper.py

clean:
	cd paper && latexmk -c paper_en.tex
