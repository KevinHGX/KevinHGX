# ============================================================
#  Makefile para practicar C (K&R y ejercicios propios)
#  Funciona en Windows (PowerShell / cmd), Linux, Mac y WSL.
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

SRC     ?= main.c
ARGS    ?=
BUILD   := bin
EJ_DIR  := ejercicios
LINEA   := ----------------------------------------

# --- Diferencias entre sistemas -----------------------------

ifeq ($(OS),Windows_NT)
  EXE    := .exe
  LDLIBS :=
  # Usa el linker de Microsoft (firmado); Smart App Control puede bloquear lld-link.exe
  LDFLAGS := -fuse-ld=link
  SAN    := -fsanitize=address
  win     = $(subst /,\,$1)
  RUN     = $(call win,$1)
  # Con clang de LLVM (MSVC), el detector necesita su DLL en el PATH
  ASAN_DIR = $(subst /,\,$(shell $(CC) -print-resource-dir))\lib\windows
  RUN_DBG = set "PATH=$(ASAN_DIR);%PATH%" && $(call win,$1)
  MKDIR   = if not exist $(call win,$1) mkdir $(call win,$1)
  RMDIR   = if exist $(call win,$1) rmdir /s /q $(call win,$1)
  COPY    = copy /Y $(call win,$1) $(call win,$2) >nul
  LIST    = dir /b $(call win,$1) 2>nul
else
  EXE    :=
  LDLIBS := -lm
  LDFLAGS :=
  SAN    := -fsanitize=address,undefined -fno-omit-frame-pointer
  RUN     = ./$1
  RUN_DBG = ./$1
  MKDIR   = mkdir -p $1
  RMDIR   = rm -rf $1
  COPY    = cp $1 $2
  LIST    = ls -1 $1 2>/dev/null
endif

NAME    := $(basename $(notdir $(SRC)))
BIN     := $(BUILD)/$(NAME)$(EXE)
BIN_DBG := $(BUILD)/$(NAME)-debug$(EXE)

.DEFAULT_GOAL := run
.PHONY: run build debug gdb lldb valgrind save list clean help

# --- Compilar y ejecutar ------------------------------------

run: $(BIN)
	@echo $(LINEA)
	@$(call RUN,$(BIN)) $(ARGS)

build: $(BIN)

$(BIN): $(SRC) | $(BUILD)
	$(CC) $(CFLAGS) $< -o $@ $(LDFLAGS) $(LDLIBS)

# Detecta accesos fuera de un arreglo, memoria mal usada, etc.
debug: $(BIN_DBG)
	@echo $(LINEA)
	@$(call RUN_DBG,$(BIN_DBG)) $(ARGS)

$(BIN_DBG): $(SRC) | $(BUILD)
	$(CC) $(CFLAGS) $(SAN) $< -o $@ $(LDFLAGS) $(LDLIBS)

# Depuradores paso a paso
gdb: $(BIN)
ifeq ($(OS),Windows_NT)
	$(error Con clang de LLVM en Windows usa make lldb: gdb no lee su informacion de depuracion)
endif
	gdb --args $(call RUN,$(BIN)) $(ARGS)

lldb: $(BIN)
	lldb -- $(call RUN,$(BIN)) $(ARGS)

# Revisa fugas de memoria (solo Linux / WSL)
valgrind: $(BIN)
ifeq ($(OS),Windows_NT)
	$(error Valgrind no existe para Windows. Usa make debug, o trabaja desde WSL)
endif
	valgrind --leak-check=full --show-leak-kinds=all $(call RUN,$(BIN)) $(ARGS)

$(BUILD):
	@$(call MKDIR,$@)

# --- Guardar ejercicios -------------------------------------

save:
ifeq ($(strip $(NOMBRE)),)
	$(error Falta el nombre. Ejemplo: make save NOMBRE=cap1-01)
endif
ifneq ($(wildcard $(EJ_DIR)/$(NOMBRE).c),)
	$(error Ya existe $(EJ_DIR)/$(NOMBRE).c y no se sobrescribio)
endif
	@$(call MKDIR,$(EJ_DIR))
	@$(call COPY,main.c,$(EJ_DIR)/$(NOMBRE).c)
	@echo Guardado: $(EJ_DIR)/$(NOMBRE).c

list:
	@$(call LIST,$(EJ_DIR)) || echo Todavia no hay ejercicios guardados.

# --- Utilidades ---------------------------------------------

clean:
	@$(call RMDIR,$(BUILD))
	@echo Ejecutables borrados.

help:
	@cd .
	$(info make                          compila y ejecuta main.c)
	$(info make debug                    ejecuta con detector de errores de memoria)
	$(info make gdb                      abre el depurador gdb)
	$(info make lldb                     abre el depurador lldb)
	$(info make valgrind                 busca fugas de memoria, solo Linux o WSL)
	$(info make save NOMBRE=cap1-01      guarda main.c en $(EJ_DIR)/)
	$(info make list                     lista los ejercicios guardados)
	$(info make run SRC=$(EJ_DIR)/x.c   ejecuta un ejercicio guardado)
	$(info make ARGS=texto               pasa argumentos, varios entre comillas)
	$(info make CC=gcc                   compila con gcc en vez de clang)
	$(info make clean                    borra los ejecutables)
