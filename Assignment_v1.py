"""
==============================================================================
PAGE REPLACEMENT ALGORITHMS SIMULATOR
University of Jaffna - EC6110: Operating Systems
Group Assignment - 2026 - Task 02
==============================================================================

This program implements and compares four page replacement algorithms:
1. FIFO (First In First Out)
2. LRU (Least Recently Used)
3. LFU (Least Frequently Used)
4. MFU (Most Frequently Used)

Author: [Your Name]
Date: March 2026
==============================================================================
"""

from collections import deque, OrderedDict, defaultdict
import matplotlib.pyplot as plt


class PageReplacementSimulator:
    """Complete implementation of Page Replacement Algorithms"""

    def __init__(self, num_frames):
        self.num_frames = num_frames
        self.results = {}

    def fifo(self, reference_string):
        """First In First Out (FIFO) Page Replacement Algorithm"""
        frames = []
        page_faults = 0
        hits = 0
        details = []
        queue = deque()

        for page in reference_string:
            if page in frames:
                hits += 1
                status = "HIT"
            else:
                page_faults += 1
                status = "FAULT"

                if len(frames) < self.num_frames:
                    frames.append(page)
                    queue.append(page)
                else:
                    victim = queue.popleft()
                    frames[frames.index(victim)] = page
                    queue.append(page)

            details.append({
                'page': page,
                'frames': frames.copy(),
                'status': status
            })

        return {
            'algorithm': 'FIFO',
            'page_faults': page_faults,
            'hits': hits,
            'hit_ratio': (hits / len(reference_string)) * 100,
            'details': details
        }

    def lru(self, reference_string):
        """Least Recently Used (LRU) Page Replacement Algorithm"""
        frames = OrderedDict()
        page_faults = 0
        hits = 0
        details = []

        for page in reference_string:
            if page in frames:
                hits += 1
                status = "HIT"
                frames.move_to_end(page)
            else:
                page_faults += 1
                status = "FAULT"

                if len(frames) < self.num_frames:
                    frames[page] = True
                else:
                    frames.popitem(last=False)
                    frames[page] = True

            details.append({
                'page': page,
                'frames': list(frames.keys()),
                'status': status
            })

        return {
            'algorithm': 'LRU',
            'page_faults': page_faults,
            'hits': hits,
            'hit_ratio': (hits / len(reference_string)) * 100,
            'details': details
        }

    def lfu(self, reference_string):
        """Least Frequently Used (LFU) Page Replacement Algorithm"""
        frames = []
        frequency = defaultdict(int)
        page_faults = 0
        hits = 0
        details = []

        for page in reference_string:
            frequency[page] += 1

            if page in frames:
                hits += 1
                status = "HIT"
            else:
                page_faults += 1
                status = "FAULT"

                if len(frames) < self.num_frames:
                    frames.append(page)
                else:
                    min_freq = float('inf')
                    victim = None

                    for frame_page in frames:
                        if frequency[frame_page] < min_freq:
                            min_freq = frequency[frame_page]
                            victim = frame_page

                    frames[frames.index(victim)] = page

            details.append({
                'page': page,
                'frames': frames.copy(),
                'status': status,
                'frequencies': {p: frequency[p] for p in frames}
            })

        return {
            'algorithm': 'LFU',
            'page_faults': page_faults,
            'hits': hits,
            'hit_ratio': (hits / len(reference_string)) * 100,
            'details': details
        }

    def mfu(self, reference_string):
        """Most Frequently Used (MFU) Page Replacement Algorithm"""
        frames = []
        frequency = defaultdict(int)
        page_faults = 0
        hits = 0
        details = []

        for page in reference_string:
            frequency[page] += 1

            if page in frames:
                hits += 1
                status = "HIT"
            else:
                page_faults += 1
                status = "FAULT"

                if len(frames) < self.num_frames:
                    frames.append(page)
                else:
                    max_freq = -1
                    victim = None

                    for frame_page in frames:
                        if frequency[frame_page] > max_freq:
                            max_freq = frequency[frame_page]
                            victim = frame_page

                    frames[frames.index(victim)] = page

            details.append({
                'page': page,
                'frames': frames.copy(),
                'status': status,
                'frequencies': {p: frequency[p] for p in frames}
            })

        return {
            'algorithm': 'MFU',
            'page_faults': page_faults,
            'hits': hits,
            'hit_ratio': (hits / len(reference_string)) * 100,
            'details': details
        }

    def run_all_algorithms(self, reference_string):
        """Run all four algorithms and store results"""
        print("=" * 80)
        print("PAGE REPLACEMENT ALGORITHMS SIMULATOR")
        print("University of Jaffna - EC6110: Operating Systems - Assignment 2026")
        print("=" * 80)
        print(f"\nReference String: {reference_string}")
        print(f"Number of Frames: {self.num_frames}")
        print(f"Total Page References: {len(reference_string)}")
        print("=" * 80)

        self.results['FIFO'] = self.fifo(reference_string)
        self.results['LRU'] = self.lru(reference_string)
        self.results['LFU'] = self.lfu(reference_string)
        self.results['MFU'] = self.mfu(reference_string)

        return self.results

    def print_detailed_results(self, algorithm_name):
        """Print step-by-step execution details for an algorithm"""
        result = self.results[algorithm_name]

        print(f"\n{'=' * 80}")
        print(f"DETAILED EXECUTION: {algorithm_name}")
        print('=' * 80)
        print(f"{'Step':<6} {'Page':<6} {'Status':<10} {'Frames':<40}")
        print('-' * 80)

        for i, detail in enumerate(result['details'], 1):
            frames_str = str(detail['frames'])
            print(f"{i:<6} {detail['page']:<6} {detail['status']:<10} {frames_str:<40}")

        print('-' * 80)
        print(f"Total Page Faults: {result['page_faults']}")
        print(f"Total Hits: {result['hits']}")
        print(f"Hit Ratio: {result['hit_ratio']:.2f}%")
        print('=' * 80)

    def print_summary(self):
        """Print comparison summary of all algorithms"""
        print("\n" + "=" * 80)
        print("COMPARISON SUMMARY - ALL ALGORITHMS")
        print("=" * 80)
        print(f"{'Algorithm':<15} {'Page Faults':<15} {'Hits':<10} {'Hit Ratio':<15}")
        print('-' * 80)

        for algo_name, result in self.results.items():
            print(f"{algo_name:<15} {result['page_faults']:<15} {result['hits']:<10} {result['hit_ratio']:<15.2f}%")

        best_algo = min(self.results.items(), key=lambda x: x[1]['page_faults'])

        print('=' * 80)
        print(f"\n✓ BEST ALGORITHM: {best_algo[0]}")
        print(f"  → Minimum Page Faults: {best_algo[1]['page_faults']}")
        print(f"  → Hit Ratio: {best_algo[1]['hit_ratio']:.2f}%")
        print("=" * 80)

        return best_algo[0]

    def plot_comparison(self, filename='page_replacement_comparison.png'):
        """Generate comparison chart"""
        algorithms = list(self.results.keys())
        page_faults = [self.results[algo]['page_faults'] for algo in algorithms]
        hits = [self.results[algo]['hits'] for algo in algorithms]

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

        colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A']
        bars1 = ax1.bar(algorithms, page_faults, color=colors, edgecolor='black', linewidth=1.5)
        ax1.set_xlabel('Algorithms', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Number of Page Faults', fontsize=12, fontweight='bold')
        ax1.set_title('Page Faults Comparison', fontsize=14, fontweight='bold')
        ax1.grid(axis='y', alpha=0.3, linestyle='--')

        for bar in bars1:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}',
                    ha='center', va='bottom', fontweight='bold')

        hit_ratios = [self.results[algo]['hit_ratio'] for algo in algorithms]
        bars2 = ax2.bar(algorithms, hit_ratios, color=colors, edgecolor='black', linewidth=1.5)
        ax2.set_xlabel('Algorithms', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Hit Ratio (%)', fontsize=12, fontweight='bold')
        ax2.set_title('Hit Ratio Comparison', fontsize=14, fontweight='bold')
        ax2.grid(axis='y', alpha=0.3, linestyle='--')
        ax2.set_ylim(0, 100)

        for bar in bars2:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}%',
                    ha='center', va='bottom', fontweight='bold')

        plt.suptitle(f'Page Replacement Algorithms Comparison (Frames: {self.num_frames})', 
                     fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"\n✓ Comparison chart saved as '{filename}'")


def get_input_mode():
    """Get user choice for input mode"""
    print("\n" + "=" * 80)
    print("INPUT MODE SELECTION")
    print("=" * 80)
    print("1. Use predefined example (Lecture reference string)")
    print("2. Enter custom reference string")
    print("3. Generate random reference string")
    print("=" * 80)

    while True:
        try:
            choice = int(input("Enter your choice (1-3): "))
            if choice in [1, 2, 3]:
                return choice
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_reference_string():
    """Get reference string from user"""
    mode = get_input_mode()

    if mode == 1:
        # Predefined example from lecture notes
        ref_string = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
        print(f"\nUsing predefined reference string: {ref_string}")

    elif mode == 2:
        # Custom input
        print("\nEnter page numbers separated by spaces or commas:")
        print("Example: 7 0 1 2 0 3 or 7,0,1,2,0,3")

        while True:
            try:
                user_input = input("Reference String: ")
                # Handle both space and comma separated inputs
                user_input = user_input.replace(',', ' ')
                ref_string = [int(x.strip()) for x in user_input.split()]

                if len(ref_string) > 0:
                    break
                else:
                    print("Please enter at least one page number.")
            except ValueError:
                print("Invalid input. Please enter numbers only.")

    else:
        # Random generation
        import random
        length = int(input("\nEnter length of reference string (e.g., 20): "))
        max_page = int(input("Enter maximum page number (e.g., 10): "))
        ref_string = [random.randint(0, max_page) for _ in range(length)]
        print(f"\nGenerated reference string: {ref_string}")

    return ref_string


def get_num_frames():
    """Get number of frames from user"""
    while True:
        try:
            num_frames = int(input("\nEnter number of frames (e.g., 3): "))
            if num_frames > 0:
                return num_frames
            else:
                print("Number of frames must be positive.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    """Main function"""
    print("\n" + "=" * 80)
    print("WELCOME TO PAGE REPLACEMENT ALGORITHMS SIMULATOR")
    print("University of Jaffna - EC6110: Operating Systems")
    print("Group Assignment - 2026 - Task 02")
    print("=" * 80)

    # Get inputs
    reference_string = get_reference_string()
    num_frames = get_num_frames()

    # Run simulation
    simulator = PageReplacementSimulator(num_frames)
    simulator.run_all_algorithms(reference_string)

    # Display summary
    simulator.print_summary()

    # Ask if user wants detailed results
    print("\n" + "=" * 80)
    show_details = input("\nShow detailed step-by-step results? (y/n): ").lower()

    if show_details == 'y':
        for algo in ['FIFO', 'LRU', 'LFU', 'MFU']:
            simulator.print_detailed_results(algo)

    # Generate chart
    simulator.plot_comparison()

    print("\n" + "=" * 80)
    print("Simulation Complete! Thank you for using the simulator.")
    print("=" * 80)


if __name__ == "__main__":
    main()