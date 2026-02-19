"""
CSAPX Lab 3: Tripods

Implementation of a combination sort method.
Uses merge sort for lists with at least eight elements, and insertion sort for lists
smaller than eight elements, including any such lists within the merge sort recursion.

author: Colin Rindge
"""

import tripods

def combi_sort(data: list[tripods.Tripod]) -> list[tripods.Tripod]:
    if len(data) < 8:
        return insertion_sort(data)
    else:
        return merge_sort(data)


def insertion_sort(data: list[tripods.Tripod]) -> list[tripods.Tripod]:
    for mark in range(1, len(data)):
        j = mark
        while j > 0 and data[mark-1].total > data[mark].total:
            data[j], data[j-1] = data[j-1], data[j]
            j -= 1
    return data

def merge_sort(data: list[tripods.Tripod]) -> list[tripods.Tripod]:
    if len(data) < 2:
        return data
    else:
        left, right = data[0:len(data)//2], data[len(data)//2:]
        left = combi_sort(left)
        right = combi_sort(right)
        result = []
        left_index = right_index = 0
        while left_index < len(left) and right_index < len(right):
            if left[left_index].total <= right[right_index].total:
                result.append(left[left_index])
                left_index += 1
            else:
                result.append(right[right_index])
                right_index += 1
        while left_index < len(left):
            result.append(left[left_index])
            left_index += 1
        while right_index < len(right):
            result.append(right[right_index])
            right_index += 1
        return result