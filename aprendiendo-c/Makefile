# ============================================================
#  Makefile para practicar C (K&R y ejercicios propios)
#
#  Uso rapido:
#    make                      compila y ejecuta main.c
#    make debug                igual, pero detecta errores de memoria
#    make save NOMBRE=cap1-01  guarda main.c en ejercicios/cap1-01.c
#    make run SRC=ejercicios/cap1-01.c   ejecuta un ejercicio guardado
#    make help                 muestra todos los comandos
# ============================================================

# Compilador (para usar otro: make CC=gcc)
CC      := clang
STD     := c17
CFLAGS  := -std=$(STD) -Wall -Wextra -Wpedantic -g
LDLIBS  := -lm
SAN     := -fsanitize=address,undefined -fno-omit-frame-pointer

SRC     ?= main.c
ARGS    ?=
BUILD   := bin
EJ_DIR  := ejercicios

NAME    := $(basename $(notdir $(SRC)))
BIN     := $(BUILD)/$(NAME)
BIN_DBG := $(BUILD)/$(NAME)-debug

.DEFAULT_GOAL := run
.PHONY: run build debug gdb lldb valgrind save list clean help

# --- Compilar y ejecutar ------------------------------------

run: $(BIN)
	@echo "----------------------------------------"
	@./$(BIN) $(ARGS)

build: $(BIN)

$(BIN): $(SRC) | $(BUILD)
	$(CC) $(CFLAGS) $< -o $@ $(LDLIBS)

# Detecta accesos fuera de un arreglo, memoria sin liberar,
# desbordamientos de enteros, etc. (Linux, Mac y WSL)
debug: $(BIN_DBG)
	@echo "----------------------------------------"
	@./$(BIN_DBG) $(ARGS)

$(BIN_DBG): $(SRC) | $(BUILD)
	$(CC) $(CFLAGS) $(SAN) $< -o $@ $(LDLIBS)

# Depurador paso a paso (gdb en Linux/WSL, lldb en Mac)
gdb: $(BIN)
	gdb --args ./$(BIN) $(ARGS)

lldb: $(BIN)
	lldb -- ./$(BIN) $(ARGS)

# Revisa fugas de memoria (solo Linux / WSL)
valgrind: $(BIN)
	valgrind --leak-check=full --show-leak-kinds=all ./$(BIN) $(ARGS)

$(BUILD) $(EJ_DIR):
	@mkdir -p $@

# --- Guardar ejercicios -------------------------------------

save: | $(EJ_DIR)
	@if [ -z "$(NOMBRE)" ]; then \
		echo "Falta el nombre. Ejemplo: make save NOMBRE=cap1-01"; exit 1; \
	fi
	@if [ -e "$(EJ_DIR)/$(NOMBRE).c" ]; then \
		echo "Ya existe $(EJ_DIR)/$(NOMBRE).c (no se sobrescribio)"; exit 1; \
	fi
	@cp main.c "$(EJ_DIR)/$(NOMBRE).c"
	@echo "Guardado: $(EJ_DIR)/$(NOMBRE).c"

list:
	@ls -1 $(EJ_DIR) 2>/dev/null || echo "Todavia no hay ejercicios guardados."

# --- Utilidades ---------------------------------------------

clean:
	rm -rf $(BUILD)

help:
	@echo "make                         compila y ejecuta main.c"
	@echo "make debug                   ejecuta con detector de errores de memoria"
	@echo "make gdb                     abre el depurador gdb"
	@echo "make lldb                    abre el depurador lldb (Mac)"
	@echo "make valgrind                busca fugas de memoria"
	@echo "make save NOMBRE=cap1-01     guarda main.c en $(EJ_DIR)/"
	@echo "make list                    lista los ejercicios guardados"
	@echo "make run SRC=$(EJ_DIR)/x.c  ejecuta un ejercicio guardado"
	@echo "make ARGS=\"a b c\"            pasa argumentos al programa"
	@echo "make CC=gcc                  compila con gcc en vez de clang"
	@echo "make clean                   borra los ejecutables"
