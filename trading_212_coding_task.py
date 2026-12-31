def brute_force_solution(arr, targ):
    used_indexes = set()

    for i, n1 in enumerate(arr):
        if i not in used_indexes:
            for j in range(i + 1, len(arr)):
                n2 = arr[j]
                if j not in used_indexes and n1 + n2 == targ:
                    used_indexes.add(i)
                    used_indexes.add(j)
                    break

    return len(used_indexes) // 2



def optimized_solution(arr, targ):
    reviewed_numbers = {}
    count = 0

    for i, num in enumerate(arr):
        searched_num = targ - num
        if searched_num in reviewed_numbers:
            count += 1
            reviewed_numbers.pop(searched_num)

        else:
            reviewed_numbers[num] = i

    return count
