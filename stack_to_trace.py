#!/usr/bin/env python3
import sys
from functools import cache
from elftools.elf.elffile import ELFFile


@cache()
def addr_to_sym(addr, symtab):
    for sym in symtab.iter_symbols():
        if sym.entry.st_info.type == "STT_FUNC" and sym.entry.st_value <= addr < sym.entry.st_value + sym.entry.st_size:
            return sym.name
    if addr == 0:
        return "nullptr"
    return "[unknown]"


def collapse(data, elf):
    blocks = data.split('-')
    symtab = elf.get_section_by_name(".symtab")
    for block in blocks:
        lines = block.split()
        if len(lines) > 1:
            funcs = [addr_to_sym(int(line, 16), elf) for line in lines[:-1]]
            funcs.reverse()
            collapse_funcs = ";".join(funcs)
            collapse_funcs = lines[-1] + ";" + collapse_funcs
            print(collapse_funcs, 1)

if __name__ == "__main__":
    elf = ELFFile(open(sys.argv[2], "rb"))
    with open(sys.argv[1], "r") as f:
        inp = f.read()

    collapse(inp, elf)