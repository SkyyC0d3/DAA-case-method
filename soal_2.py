import time

def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j and A[i] <= K <= A[j] and A[i] != A[j]:
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid + 1
        elif A[mid] > K:
            j = mid - 1
    return -1

#untuk debug
if __name__ == '__main__':
    arr = [10, 20, 30]
    x = 9999

    arr_p = [-1, 12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
    arr_q = [-1, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]
    
    len_p = len(arr_p) - 1
    len_q = len(arr_q) - 1
    
    dicari_p = 62
    dicari_q = 17
        
    start_p = time.perf_counter()
    result_p = interpolation_search(arr_p, dicari_p)
    end_p = time.perf_counter()
    
    start_q = time.perf_counter()
    result_q = interpolation_search(arr_q, dicari_q)
    end_q = time.perf_counter()
    
    start = time.perf_counter()
    result = interpolation_search(arr, x)
    end = time.perf_counter()
        
    print(f"Angka di array p ditemukan pada index {result_p} pada {end_p} ms")
    print(f"Angka di array q ditemukan pada index {result_q} pada {end_q} ms")
    
    if result != -1:
        print(f"Angka di array p ditemukan pada index {result_p}")
        print(f"Angka di array q ditemukan pada index {result_q}")
    else:
        print("Angka tidak ditemukan di array sample")