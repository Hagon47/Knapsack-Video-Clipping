def SolveGreedy(clips, N, W):
    # Input: clips (array of VideoClip), N (jumlah total klip), W (durasi video pendek).
    # Output: daftar klip video yang dipilih untuk digabungkan menjadi satu video pendek).

    # 1. Hitung nilai densitas untuk setiap klip video
    for i in range(N):
        clips[i]['density'] = clips[i]['score'] / clips[i]['duration']

    # 2. Urutkan seluruh klip berdasarkan nilai density secara descending 
    clips.sort(key=lambda x: x['density'], reverse=True)

    # 3. Proses pemilihan klip (local maximum)
    selectedClips = []
    currentDuration = 0

    for i in range(N):
        # Periksa apakah durasi klip ke-i masih muat di dalam sisa durasi W
        if (currentDuration + clips[i]['duration']) <= W:
            selectedClips.append(clips[i])
            currentDuration += clips[i]['duration']
            
    return selectedClips