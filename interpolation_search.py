import time

def interpolationSearch(arr, i, j, k, total_probe=0):
    if (i <= j and k >= arr[i] and k <= arr[j]):

        mid = i + (((j - i) * (k - arr[i])) // (arr[j] - arr[i]))
        total_probe += 1

        if arr[mid] == k:
            return f"index: {mid}", f"total probe pada array: {total_probe}"

        if arr[mid] < k:
            return interpolationSearch(arr, mid + 1,
                                       j, k, total_probe)

        if arr[mid] > k:
            return interpolationSearch(arr, i,
                                       mid - 1, k, total_probe)
    return -1, total_probe

if __name__ == '__main__':
    #nilai dimulai dari index 1, index 0 diisi placeholder -1
        arr_p = [-1, 12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
        arr_q = [-1, 2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]

        len_p = len(arr_p) - 1
        len_q = len(arr_q) - 1

        dicari_p = 62
        dicari_q = 17
    
        start_p = time.perf_counter()
        result_p = interpolationSearch(arr_p, 1, len_p, dicari_p)
        end_p = time.perf_counter()

        start_q = time.perf_counter()
        result_q = interpolationSearch(arr_q, 1, len_q, dicari_q)
        end_q = time.perf_counter()

        length_p = (end_p - start_p) * 1000   
        length_q = (end_q - start_q) * 1000   

        print(f"Array P: {length_p:.6f} ms\nArray Q: {length_q:.6f} ms")

        if result_p or result_q != -1:
            print(f"Angka di array p ditemukan pada {result_p} \nAngka di array q ditemukan pada {result_q}")
        else:
            print("Angka tidak ditemukan")