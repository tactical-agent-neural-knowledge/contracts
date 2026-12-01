BUF ?= npx --yes @bufbuild/buf

PROTOC_VERSION := 29.3
PROTOC_OS := $(shell uname -s | sed -e 's/Darwin/osx/' -e 's/Linux/linux/')
PROTOC_ARCH := $(shell uname -m | sed -e 's/arm64/aarch_64/' -e 's/aarch64/aarch_64/')

# protoc is one file, the same bytes on Maven Central and in the GitHub release zip (checked
# 2026-12-01). Maven Central first: from 2026-12-01 00:46Z github.com refused the checks'
# download (HTTP 618) and every check of this repository failed before it began. A file that
# does not match its checksum is never used.
PROTOC_MAVEN := https://repo1.maven.org/maven2/com/google/protobuf/protoc/4.$(PROTOC_VERSION)/protoc-4.$(PROTOC_VERSION)-$(PROTOC_OS)-$(PROTOC_ARCH).exe
PROTOC_GITHUB := https://github.com/protocolbuffers/protobuf/releases/download/v$(PROTOC_VERSION)/protoc-$(PROTOC_VERSION)-$(PROTOC_OS)-$(PROTOC_ARCH).zip
PROTOC_SHA256_linux_aarch_64 := cd44329bfd4f65e25579f747afcef747591cd8445b700c906881f75c161b3c25
PROTOC_SHA256_linux_x86_64 := 5ae94ad986e83f0b52bd8139e036cbf94ddbba3ad348be8e4baf44447d7e19a4
PROTOC_SHA256_osx_aarch_64 := bdc43e54153911f625a50baf7d4f6bc05008712964141baedd5a61122f93a016

.PHONY: gen lint breaking build clean check tools

## The code generators, pinned (buf.gen.yaml runs every plugin locally, not on buf.build).
tools: .tools/protoc/bin/protoc .tools/bin/protoc-gen-go .tools/bin/protoc-gen-connect-go .tools/node_modules/.bin/protoc-gen-es
.tools/bin/protoc-gen-go:
	GOBIN=$(CURDIR)/.tools/bin go install google.golang.org/protobuf/cmd/protoc-gen-go@v1.36.4
.tools/bin/protoc-gen-connect-go:
	GOBIN=$(CURDIR)/.tools/bin go install connectrpc.com/connect/cmd/protoc-gen-connect-go@v1.18.1
.tools/node_modules/.bin/protoc-gen-es:
	npm install --prefix .tools --no-audit --no-fund --no-save @bufbuild/protoc-gen-es@2.2.3 @bufbuild/protobuf@2.2.3
.tools/protoc/bin/protoc:
	mkdir -p .tools/protoc/bin
	@sum=$(PROTOC_SHA256_$(PROTOC_OS)_$(PROTOC_ARCH)); \
	for url in $(PROTOC_MAVEN) $(PROTOC_GITHUB) $(PROTOC_MAVEN) $(PROTOC_GITHUB); do \
	  if curl -fsSL --connect-timeout 15 --max-time 300 -o .tools/protoc.dl "$$url"; then \
	    case "$$url" in *.zip) unzip -oq -p .tools/protoc.dl bin/protoc > .tools/protoc.bin ;; *) cp .tools/protoc.dl .tools/protoc.bin ;; esac; \
	    got=$$( (sha256sum .tools/protoc.bin 2>/dev/null || shasum -a 256 .tools/protoc.bin) | cut -d' ' -f1); \
	    if [ -n "$$sum" ] && [ "$$got" = "$$sum" ]; then mv .tools/protoc.bin $@ && chmod +x $@ && exit 0; fi; \
	    echo "protoc from $$url did not match its checksum: $$got" >&2; \
	  else echo "could not fetch $$url" >&2; fi; \
	  sleep 3; \
	done; exit 1

## Regenerate Go, TypeScript and Python bindings from proto/.
gen: tools
	$(BUF) generate

lint:
	$(BUF) lint

## Fail if this branch breaks wire compatibility with main. This is the check
## that makes the polyrepo safe: what a monorepo catches at build time.
breaking:
	$(BUF) breaking --against '.git#branch=main'

build:
	go build ./...

clean:
	rm -rf gen/go/tank gen/ts/src/tank gen/python/tank

## Everything CI runs.
check: lint gen build
	@git diff --exit-code --stat gen/ \
		|| (echo ""; echo "ERROR: generated code is stale. Run 'make gen' and commit."; exit 1)
	@echo "contracts OK"
