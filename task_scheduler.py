from collections import deque, Counter
import heapq

class TaskScheduler:
    def __init__(self, cooldown=2):
        self.cooldown = cooldown
    
    def min_time(self, tasks):
        freq = Counter(tasks)
        max_freq = max(freq.values())
        max_count = sum(1 for f in freq.values() if f == max_freq)
        
        return max(len(tasks), (max_freq - 1) * (self.cooldown + 1) + max_count)
    
    def schedule(self, tasks):
        freq = Counter(tasks)
        heap = [-f for f in freq.values()]
        heapq.heapify(heap)
        
        schedule = []
        time = 0
        
        while heap:
            temp = []
            for _ in range(self.cooldown + 1):
                if heap:
                    temp.append(heapq.heappop(heap))
            
            for count in temp:
                if count + 1 < 0:
                    heapq.heappush(heap, count + 1)
            
            time += (self.cooldown + 1) if heap else len(temp)
            schedule.extend(['T'] * len(temp) + ['idle'] * (self.cooldown + 1 - len(temp)))
        
        return schedule[:time], time
    
    def multicore_schedule(self, tasks, cores=2):
        freq = Counter(tasks)
        heap = [(-f, task) for task, f in freq.items()]
        heapq.heapify(heap)
        
        core_queues = [[] for _ in range(cores)]
        time = 0
        
        while heap:
            available = []
            for _ in range(cores):
                if heap:
                    available.append(heapq.heappop(heap))
            
            for i, (count, task) in enumerate(available):
                core_queues[i].append(task)
                if count + 1 < 0:
                    heapq.heappush(heap, (count + 1, task))
            
            time += 1
        
        return core_queues, time

if __name__ == "__main__":
    print("\n=== TASK SCHEDULER ===")
    cooldown = int(input("Enter cooldown period: "))
    scheduler = TaskScheduler(cooldown)
    
    while True:
        print("\n" + "="*40)
        print("1. Schedule Tasks (Single Core)")
        print("2. Schedule Tasks (Multi Core)")
        print("3. Calculate Minimum Time")
        print("4. Exit")
        choice = input("Enter choice: ")
        
        if choice in ['1', '2', '3']:
            tasks_input = input("Enter tasks (e.g., A,A,B,B,C): ")
            tasks = [t.strip().upper() for t in tasks_input.split(',')]
            
            if choice == '1':
                schedule, time = scheduler.schedule(tasks)
                print(f"\nSchedule: {schedule[:30]}...")
                print(f"Total time: {time} units")
            elif choice == '2':
                cores = int(input("Enter number of cores: "))
                core_schedule, time = scheduler.multicore_schedule(tasks, cores)
                print("\nMulti-core schedule:")
                for i, core in enumerate(core_schedule):
                    print(f"Core {i}: {core}")
                print(f"Total time: {time} units")
            elif choice == '3':
                min_time = scheduler.min_time(tasks)
                print(f"Minimum time needed: {min_time} units")
        elif choice == '4':
            break
