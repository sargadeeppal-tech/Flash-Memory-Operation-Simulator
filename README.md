# Flash Memory Operation Simulator

A beginner-friendly Python project that demonstrates the basic behaviour of NAND-style flash memory through **read, program (write), and block erase** operations.

## Project overview

Flash memory is non-volatile memory, meaning it retains stored information when power is removed. This simulator models a small flash-memory array using blocks and pages.

The default memory contains:
- 2 blocks
- 4 pages per block
- 8 bits per page

All bits initially contain `1`, representing the erased state in this simplified binary model.

## Features

- Read data from a selected page.
- Program an 8-bit binary value into a page.
- Enforce the flash programming restriction: a bit can change from `1` to `0`, but not directly from `0` to `1`.
- Erase an entire block, resetting all its pages to `1`.
- Display the complete memory contents and each block's erase count.

## Requirements

- Python 3.8 or later
- No external libraries required

## Run the project

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python flash_memory_simulator.py
```

On Windows, if needed:

```bash
py flash_memory_simulator.py
```

## Menu options

| Option | Operation |
|---|---|
| 1 | Read a page |
| 2 | Program (write) a page |
| 3 | Erase a complete block |
| 4 | Display all memory |
| 5 | Exit |

Use block numbers `0-1` and page numbers `0-3`. Programming requires exactly 8 binary digits.

## Flash-memory concept demonstrated

Flash memory is generally programmed at page granularity and erased at block granularity. In this model, programming may change bits from `1` to `0`. To restore a programmed bit to `1`, the entire containing block must be erased.

## Scope and limitation

This is an educational, logical software simulation. It does not model transistor-level charge storage, voltage pulses, timing, error-correction codes, wear levelling, or a physical NAND device. The 2-block, 4-page, 8-bit configuration is intentionally small for demonstration.

## Testing

The implementation was checked for:
1. Initial erased state.
2. Successful programming.
3. Rejection of an attempted `0`-to-`1` change without erase.
4. Successful block erase.
5. Isolation between separate blocks.

## Author

Sargadeep Pal

## Course

Computer Organization and Architecture (COA)
