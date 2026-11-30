import argparse
from collections import Counter
from fractions import Fraction
import json
from itertools import product
from pathlib import Path


FIVE_COLUMN_CLASSES = [
    [0, 1, 30, 32, 90, 91, 151, 152, 210, 212, 241, 242],
    [3, 5, 9, 10, 27, 28, 48, 50, 81, 82, 97, 98, 144, 145,
     160, 161, 192, 194, 214, 215, 232, 233, 237, 239],
    [16, 17, 52, 53, 84, 86, 156, 158, 189, 190, 225, 226],
]
QUOTIENT = [[5, 8, 3], [4, 7, 3], [2, 5, 3]]
OEIS_PREFIX = [48, 648, 8856, 121176, 1658232, 22692312,
               310536504, 4249585944, 58154132088, 795819434328,
               10890517137336, 149033007242136, 2039465800159992,
               27909392872041432, 381930508677741624, 5226588558469378584]
COLUMN_RELATIONS = [
    (1, [3], 0), (2, [4], 0), (3, [6], 0), (4, [9], 1),
    (5, [15, -18], 0), (6, [25, -90, 81], 1),
    (7, [42, -351, 972, -810], 0),
]
ROW_RELATIONS = [(1, [2], 0), (2, [3], 1),
                 (3, [5, -2], 2), (4, [9, -15, 6], 4),
                 (5, [16, -64, 76, 17, -84, 48, -8], 4),
                 (6, [30, -283, 1038, -573, -6705, 21056, -27636,
                      17216, -4128], 6),
                 (7, [55, -1066, 8965, -19778, -225541, 2020719,
                      -6851286, 7381301, 20655503, -79401996, 80882723,
                      65337447, -222811374, 135953338, 120111164,
                      -197698384, 43440564, 76879396, -52839536,
                      -1810608, 13170096, -4166800, -433792, 532928,
                      -126464, 13056, -512], 6)]


def row_code(row):
    return sum(value * 3 ** index for index, value in enumerate(row))


def legal_rows(width):
    return sorted((row for row in product(range(3), repeat=width)
                   if all(row[index] + row[index + 1] != 2
                          for index in range(width - 1))), key=row_code)


def row_graph(width):
    rows = legal_rows(width)
    adjacency = [[index for index, following in enumerate(rows)
                  if all(row[column + 1] + following[column] != 2
                         for column in range(width - 1))] for row in rows]
    return rows, adjacency


def column_graph(height):
    columns = list(product(range(3), repeat=height))
    positions = {column: index for index, column in enumerate(columns)}
    adjacency = []
    for column in columns:
        choices = [[value for value in range(3)
                    if column[row] + value != 2
                    and (row + 1 == height or value + column[row + 1] != 2)]
                   for row in range(height)]
        adjacency.append([positions[following] for following in product(*choices)])
    return columns, adjacency


def multiply(adjacency, vector):
    return [sum(vector[index] for index in neighbors) for neighbors in adjacency]


def powers(adjacency, largest):
    vectors = [[1] * len(adjacency)]
    for exponent in range(largest):
        vectors.append(multiply(adjacency, vectors[-1]))
    return vectors


def trim(polynomial):
    while polynomial and polynomial[-1] == 0:
        polynomial.pop()
    return polynomial


def polynomial_gcd(first, second):
    first = trim(list(map(Fraction, first)))
    second = trim(list(map(Fraction, second)))
    while second:
        remainder = first[:]
        while len(remainder) >= len(second):
            factor = remainder[-1] / second[-1]
            offset = len(remainder) - len(second)
            for index, coefficient in enumerate(second):
                remainder[offset + index] -= factor * coefficient
            trim(remainder)
        first, second = second, remainder
    return [coefficient / first[-1] for coefficient in first]


def relation_certificate(orientation, size, coefficients, shift):
    states, adjacency = row_graph(size) if orientation == 'fixed-width' else column_graph(size)
    order = len(coefficients)
    assert coefficients[-1] != 0
    vectors = powers(adjacency, max(shift + order, 16))
    residual = [vectors[shift + order][index] - sum(
        coefficient * vectors[shift + order - offset - 1][index]
        for offset, coefficient in enumerate(coefficients)) for index in range(len(states))]
    assert residual == [0] * len(states), (orientation, size, shift, sum(value != 0 for value in residual))
    totals = [sum(vector) for vector in vectors]
    early_indices = list(range(order + 1, shift + order + 1)) if orientation == 'fixed-width' else []
    for length in early_indices:
        assert totals[length - 1] == sum(coefficient * totals[length - offset - 2]
                                        for offset, coefficient in enumerate(coefficients))
    denominator = [1] + [-coefficient for coefficient in coefficients]
    numerator = [0] + [totals[length - 1] - sum(
        coefficient * totals[length - offset - 2]
        for offset, coefficient in enumerate(coefficients) if length - offset - 2 >= 0)
        for length in range(1, shift + order + 1)]
    numerator = trim(numerator)
    assert polynomial_gcd(numerator, denominator) == [1]
    first_index = order + 1 if orientation == 'fixed-width' else shift + order + 1
    previous_index_residual = None
    if first_index - 1 > order:
        previous_index_residual = totals[first_index - 2] - sum(
            coefficient * totals[first_index - offset - 3]
            for offset, coefficient in enumerate(coefficients))
        assert previous_index_residual != 0
    return {'orientation': orientation, 'size': size, 'states': len(states),
            'coefficients': coefficients, 'shift': shift,
            'first_recurrence_index': first_index,
            'vectors': vectors[:shift + order + 1], 'residual': residual,
            'early_scalar_indices': early_indices, 'initial_counts': totals[:first_index - 1],
            'previous_index_residual': previous_index_residual,
            'generating_numerator': numerator, 'generating_denominator': denominator,
            'minimal_eventual_order': order, 'polynomial_gcd': [1]}


def direct_count(height, width):
    cells = [0] * (height * width)

    def extend(position):
        if position == len(cells):
            return 1
        row, column = divmod(position, width)
        total = 0
        for value in range(3):
            if column and cells[position - 1] + value == 2:
                continue
            if row and column + 1 < width and cells[position - width + 1] + value == 2:
                continue
            cells[position] = value
            total += extend(position + 1)
        return total

    return extend(0)


def main():
    parser = argparse.ArgumentParser(description='Exact certificates for sum-exclusion array recurrences.')
    parser.add_argument('--certificate', type=Path)
    parser.add_argument('--reference-bfile', type=Path)
    arguments = parser.parse_args()
    rows, adjacency = row_graph(5)
    assert len(rows) == 48
    class_for = {code: index for index, codes in enumerate(FIVE_COLUMN_CLASSES) for code in codes}
    assert len(class_for) == 48 and set(class_for) == {row_code(row) for row in rows}
    finite_rows = []
    for row, following in zip(rows, adjacency):
        counts = Counter(class_for[row_code(rows[index])] for index in following)
        class_index = class_for[row_code(row)]
        signature = [counts[index] for index in range(3)]
        assert signature == QUOTIENT[class_index]
        finite_rows.append({'code': row_code(row), 'class': class_index,
                            'successor_counts': signature})
    assert [len(codes) for codes in FIVE_COLUMN_CLASSES] == [12, 24, 12]
    first = [sum(row) for row in QUOTIENT]
    second = [sum(value * first[index] for index, value in enumerate(row)) for row in QUOTIENT]
    assert first == [16, 14, 10] and second == [222, 192, 132]
    assert second == [15 * value - 18 for value in first]
    vectors = powers(adjacency, 209)
    assert all(vectors[index][row] == 15 * vectors[index - 1][row]
               - 18 * vectors[index - 2][row]
               for index in range(2, len(vectors)) for row in range(len(rows)))
    counts = [sum(vector) for vector in vectors]
    assert counts[:len(OEIS_PREFIX)] == OEIS_PREFIX
    assert all(counts[index] == 15 * counts[index - 1] - 18 * counts[index - 2]
               for index in range(2, len(counts)))
    assert all(counts[index] * counts[index + 2] - counts[index + 1] ** 2
               == 5184 * 18 ** index for index in range(len(counts) - 2))
    siblings = [relation_certificate('fixed-width', *relation) for relation in COLUMN_RELATIONS]
    siblings += [relation_certificate('fixed-height', *relation) for relation in ROW_RELATIONS]
    expected_numerators = {
        ('fixed-width', 5): [0, 48, -72],
        ('fixed-width', 6): [0, 96, -456, 432],
        ('fixed-width', 7): [0, 192, -2232, 6696, -6480],
        ('fixed-height', 3): [0, 27, -39, 6, -24],
        ('fixed-height', 4): [0, 81, -345, 351, -558, 288, -1080, 648],
    }
    for certificate in siblings:
        key = (certificate['orientation'], certificate['size'])
        if key in expected_numerators:
            assert certificate['generating_numerator'] == expected_numerators[key]
    examples = []
    for height, width in [(1, 5), (2, 5), (3, 5), (4, 4), (3, 3)]:
        value = direct_count(height, width)
        states, graph = row_graph(width)
        assert value == sum(powers(graph, height - 1)[-1])
        examples.append({'height': height, 'width': width, 'count': value})
    certificate = {'schema_version': 1, 'five_column_partition': FIVE_COLUMN_CLASSES,
                   'quotient': QUOTIENT, 'weights': [12, 24, 12],
                   'row_signatures': finite_rows, 'recurrence_certificates': siblings,
                   'direct_cell_counts': examples}
    if arguments.certificate:
        text = json.dumps(certificate, indent=2) + '\n'
        assert not arguments.certificate.exists() or arguments.certificate.read_text() == text
        arguments.certificate.write_text(text)
    report = {'arithmetic': 'exact integers and rational polynomial arithmetic', 'five_column_legal_rows': 48,
              'five_column_ordered_row_pairs': 2304, 'class_sizes': [12, 24, 12],
              'quotient': QUOTIENT, 'five_column_transfer_indices': [1, 210],
              'oeis_displayed_prefix_matches': 16, 'recurrence_certificates': len(siblings),
              'prescribed_first_rows': 48,
              'row_minimal_eventual_orders': [len(coefficients) for _, coefficients, _ in ROW_RELATIONS],
              'column_minimal_eventual_orders': [len(coefficients) for _, coefficients, _ in COLUMN_RELATIONS],
              'barker_generating_functions': 5,
              'hankel_determinant_indices': [1, 208],
              'direct_cell_counts': examples, 'all_checks': 'pass'}
    if arguments.reference_bfile:
        reference = {}
        for line in arguments.reference_bfile.read_text().splitlines():
            if line.strip() and not line.lstrip().startswith('#'):
                index, value = map(int, line.split())
                reference[index] = value
        assert set(range(1, 211)).issubset(reference)
        assert all(reference[index] == counts[index - 1] for index in range(1, 211))
        report['oeis_bfile_matches'] = [1, 210]
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
