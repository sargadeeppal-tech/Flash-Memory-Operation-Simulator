"""
Flash Memory Operation Simulator
A beginner-friendly logical simulation of NAND-style flash memory.

Features:
- Read a page
- Program (write) a page
- Erase an entire block
- Enforce the flash rule: bits can change from 1 to 0 when programmed,
  but changing 0 to 1 requires erasing the whole block first.

This is a software model, not an electrical transistor-level simulation.
"""

class FlashMemory:
    def __init__(self, number_of_blocks=2, pages_per_block=4, bits_per_page=8):
        self.number_of_blocks = number_of_blocks
        self.pages_per_block = pages_per_block
        self.bits_per_page = bits_per_page

        # Erased flash memory contains 1s.
        self.memory = [
            [
                ["1"] * bits_per_page
                for _ in range(pages_per_block)
            ]
            for _ in range(number_of_blocks)
        ]

        self.erase_counts = [0] * number_of_blocks

    def _validate_location(self, block, page):
        if not 0 <= block < self.number_of_blocks:
            raise ValueError("Invalid block number.")
        if not 0 <= page < self.pages_per_block:
            raise ValueError("Invalid page number.")

    def read_page(self, block, page):
        self._validate_location(block, page)
        return "".join(self.memory[block][page])

    def program_page(self, block, page, data):
        self._validate_location(block, page)

        if len(data) != self.bits_per_page or any(bit not in "01" for bit in data):
            raise ValueError(
                f"Data must contain exactly {self.bits_per_page} binary digits."
            )

        current = self.memory[block][page]

        # Flash programming may change 1 -> 0, but never 0 -> 1.
        for old_bit, new_bit in zip(current, data):
            if old_bit == "0" and new_bit == "1":
                raise ValueError(
                    "Programming failed: a 0 cannot become 1 without erasing the block."
                )

        self.memory[block][page] = list(data)
        return self.read_page(block, page)

    def erase_block(self, block):
        if not 0 <= block < self.number_of_blocks:
            raise ValueError("Invalid block number.")

        for page in range(self.pages_per_block):
            self.memory[block][page] = ["1"] * self.bits_per_page

        self.erase_counts[block] += 1

    def display_memory(self):
        print("\nFLASH MEMORY CONTENTS")
        for block_index, block in enumerate(self.memory):
            print(f"Block {block_index} (erase count: {self.erase_counts[block_index]}):")
            for page_index, page in enumerate(block):
                print(f"  Page {page_index}: {''.join(page)}")
        print()


def get_integer(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Enter a number from {minimum} to {maximum}.")
        except ValueError:
            print("Please enter a valid integer.")


def main():
    flash = FlashMemory()

    print("=" * 48)
    print("       FLASH MEMORY OPERATION SIMULATOR")
    print("=" * 48)

    while True:
        print("1. Read a page")
        print("2. Program (write) a page")
        print("3. Erase a block")
        print("4. Display complete memory")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                block = get_integer("Block number (0-1): ", 0, 1)
                page = get_integer("Page number (0-3): ", 0, 3)
                print("Read data:", flash.read_page(block, page))

            elif choice == "2":
                block = get_integer("Block number (0-1): ", 0, 1)
                page = get_integer("Page number (0-3): ", 0, 3)
                data = input("Enter 8-bit binary data: ").strip()
                result = flash.program_page(block, page, data)
                print("Programming successful. Stored data:", result)

            elif choice == "3":
                block = get_integer("Block number to erase (0-1): ", 0, 1)
                flash.erase_block(block)
                print(f"Block {block} erased successfully.")

            elif choice == "4":
                flash.display_memory()

            elif choice == "5":
                print("Exiting Flash Memory Simulator. Goodbye!")
                break

            else:
                print("Invalid choice. Select an option from 1 to 5.")

        except ValueError as error:
            print("Error:", error)

        print()


if __name__ == "__main__":
    main()
