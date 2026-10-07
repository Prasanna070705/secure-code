CC      := clang
CFLAGS  ?= -std=c11 -Wall -Wextra -g -I.
SRCS    := $(filter-out main.c,$(wildcard *.c))
OBJS    := $(SRCS:.c=.o)
TESTS   := $(patsubst tests/%.c,build/%,$(wildcard tests/test_*.c))

.PHONY: build test clean

build: build/ecu_app

build/ecu_app: $(OBJS) main.o | build_dir
	$(CC) $(CFLAGS) -o $@ $^

build/test_%: tests/test_%.c $(OBJS) | build_dir
	$(CC) $(CFLAGS) -o $@ $^

test: $(TESTS)
	@set -e; for t in $(TESTS); do ./$$t; done; echo "ALL C TESTS PASSED"

build_dir:
	@mkdir -p build

clean:
	rm -rf build *.o block_*.bin
