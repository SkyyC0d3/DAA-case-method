import time

def binarySearch(arr, x):
    i = 1
    j = len(arr) - 1
    total_probe = 0
    while i <= j:

        mid = (i + j) // 2
        total_probe += 1

        if arr[mid] == x:
            return mid, f"total probe pada array: {total_probe}"

        elif arr[mid] < x:
            i = mid + 1

        else:
            j = mid - 1

    return -1

if __name__ == '__main__':

    #nilai dimulai dari index 1, index 0 diisi placeholder -1
    arr_p = [-1, 12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
    arr_q = [-1, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]
    dicari_p = 62
    dicari_q = 17

    start_p = time.perf_counter()
    result_p = binarySearch(arr_p, dicari_p)
    end_p = time.perf_counter()
    
    start_q = time.perf_counter()
    result_q = binarySearch(arr_q,  dicari_q)
    end_q = time.perf_counter()
    
    length_p = (end_p - start_p) * 1000   
    length_q = (end_q - start_q) * 1000   
    
    print(f"Array P: {length_p:.6f} ms\nArray Q: {length_q:.6f} ms")

    if result_p or result_q != -1:
        print(f"Angka di array p ditemukan pada index {result_p} \nAngka di array q ditemukan pada index {result_q}")
    else:
        print("Angka tidak ditemukan")