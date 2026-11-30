"""Compare the nearest reported Fe/host ratios in Figure 3 of Ou et al."""

from itertools import product
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile


BOOK = Path(__file__).with_name("Raw Tabulated Data from Figures.xlsx")


def measurements(cells, rows, loading_column, activity_column):
    return [
        (row, cells[f"{loading_column}{row}"], cells[f"{activity_column}{row}"])
        for row in rows
    ]


def compare(book, worksheet, surface_rows, codeposit_columns):
    xml = ElementTree.fromstring(book.read(f"xl/worksheets/sheet{worksheet}.xml"))
    cells = {
        cell.attrib["r"]: float(cell.findtext("{*}v"))
        for cell in xml.iterfind(".//{*}c")
        if cell.get("t", "n") == "n" and cell.findtext("{*}v") is not None
    }
    surface = measurements(cells, surface_rows, "A", "C")
    codeposited = measurements(cells, range(2, 6), *codeposit_columns)
    return min(product(surface, codeposited), key=lambda pair: abs(pair[0][1] - pair[1][1]))


if __name__ == "__main__":
    # Sheet numbers and row boundaries refer to the archived v1 workbook.
    # In 3a, rows 8–11 are the subsequent cycling phase (main text, Fig. 3a).
    with ZipFile(BOOK) as book:
        for panel, sheet, surface_rows, cols in [
            ("3a (Ni)", 8, range(2, 8), ("F", "H")),
            ("3b (Co)", 9, range(2, 6), ("G", "I")),
        ]:
            first, second = compare(book, sheet, surface_rows, cols)
            print(f"{panel}: surface row {first[0]}, co-deposited row {second[0]}")
            print(f"  Fe/host: {first[1]:g}%, {second[1]:g}%")
            print(f"  TOF per total Fe: {first[2]:g}, {second[2]:g} /s")
            print(f"  ratio of reported means: {first[2] / second[2]:.3f}")
