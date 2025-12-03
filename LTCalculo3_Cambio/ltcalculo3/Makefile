CC = gcc
CFLAGS = -O3 -fPIC -shared -lm -Wall

SOURCES = edes.c processos.c garch.c monte_carlo.c calibracao.c analise.c
TARGET = libltcalculo3.so

all: $(TARGET)

$(TARGET): $(SOURCES) ltcalculo3.h
	$(CC) $(CFLAGS) -o $(TARGET) $(SOURCES)

clean:
	rm -f $(TARGET)

.PHONY: all clean
