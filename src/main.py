import random
import time
from greedyalgorithm import SolveGreedy
from dynamicalgorithm import SolveDynamicProgramming

def generate_mock_clips(num_clips):
    clips = []
    for i in range(num_clips):
        clips.append({
            'id': f"Klip_{i+1}",
            'duration': random.randint(3, 15), # Durasi acak 3-15 detik
            'score': random.randint(10, 100)   # Engagement score acak 10-100
        })
    return clips

def run_experiment():
    W = 60 # Batas durasi video pendek (60 detik)
    test_cases = [10, 50, 100, 500, 1000]
    
    print(f"{'N Klip':<10} | {'Skor Greedy':<12} | {'Waktu Greedy (ms)':<18} | {'Skor DP':<10} | {'Waktu DP (ms)':<15}")
    print("-" * 75)
    
    for N in test_cases:
        base_clips = generate_mock_clips(N)
        
        clips_for_greedy = [clip.copy() for clip in base_clips]
        clips_for_dp = [clip.copy() for clip in base_clips]
        
        # 1. Pengujian Greedy
        start_greedy = time.perf_counter_ns()
        selected_greedy = SolveGreedy(clips_for_greedy, N, W)
        end_greedy = time.perf_counter_ns()
        time_greedy = (end_greedy - start_greedy) / 1_000_000
        score_greedy = sum(clip['score'] for clip in selected_greedy)
        
        # 2. Pengujian Program Dinamis
        start_dp = time.perf_counter_ns()
        selected_dp = SolveDynamicProgramming(clips_for_dp, N, W)
        end_dp = time.perf_counter_ns()
        time_dp = (end_dp - start_dp) / 1_000_000
        score_dp = sum(clip['score'] for clip in selected_dp)
        
        print(f"{N:<10} | {score_greedy:<12} | {time_greedy:<18.4f} | {score_dp:<10} | {time_dp:<15.4f}")

if __name__ == "__main__":
    random.seed(42) 
    run_experiment()