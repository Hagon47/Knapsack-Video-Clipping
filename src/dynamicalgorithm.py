def SolveDynamicProgramming(clips, N, W):
    # Input: clips (array of VideoClip), N (jumlah total klip), W (durasi video pendek)
    # Output: daftar klip video yang membentuk kombinasi optimal (global maximum).

    # 1. Inisialisasi matriks C berukuran (N + 1) x (W + 1) dengan nilai 0
    C = [[0] * (W + 1) for _ in range(N + 1)]
    
    # Isi tabel matriks secara Bottom-Up
    for i in range(1, N + 1):
        for w in range(W + 1):
            if clips[i - 1]['duration'] > w:
                # Jika durasi klip ke-(i-1) melebihi kapasitas kolom w saat ini
                C[i][w] = C[i - 1][w]
            else:
                # Cari nilai maksimal 
                takeValue = C[i - 1][w - clips[i - 1]['duration']] + clips[i - 1]['score']
                leaveValue = C[i - 1][w]
                C[i][w] = max(takeValue, leaveValue)

    # 2. Backtracking untuk mencari susunan klip
    selectedClips = []
    currW = W

    for i in range(N, 0, -1):
        # Jika nilai sel berbeda dengan baris di atasnya, berarti klip tersebut diambil
        if C[i][currW] != C[i - 1][currW]:
            selectedClips.append(clips[i - 1])
            currW -= clips[i - 1]['duration']

    return selectedClips