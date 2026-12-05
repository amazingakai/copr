.PHONY: srpm

ifndef spec
$(error spec is required)
endif

ifndef outdir
$(error outdir is required)
endif

SPEC_PATH := $(abspath $(spec))
SPEC_DIR := $(dir $(SPEC_PATH))
SPEC_FILE := $(notdir $(SPEC_PATH))

srpm:
	(command -v rpmbuild >/dev/null 2>&1 && command -v spectool >/dev/null 2>&1) || dnf install -y --setopt=install_weak_deps=False rpm-build rpmdevtools spectool
	rm -rf /tmp/copr-srpm
	mkdir -p /tmp/copr-srpm/SOURCES /tmp/copr-srpm/SPECS "$(outdir)"
	cp -a $(SPEC_DIR)* /tmp/copr-srpm/SOURCES/
	cp -a $(SPEC_PATH) /tmp/copr-srpm/SPECS/
	spectool -g -C /tmp/copr-srpm/SOURCES /tmp/copr-srpm/SPECS/$(SPEC_FILE)
	rpmbuild -bs \
		--define "_topdir /tmp/copr-srpm" \
		--define "_sourcedir /tmp/copr-srpm/SOURCES" \
		--define "_specdir /tmp/copr-srpm/SPECS" \
		--define "_srcrpmdir $(outdir)" \
		/tmp/copr-srpm/SPECS/$(SPEC_FILE)
