# ── Buddy response messages ────────────────────────────────────────────
BUDDY_RESPONSES = {
    "start": [
        "Let's go da! Timer starts NOW. First 25 minutes — no phone, no YouTube. Just you and the code. I believe in you!",
        "Ayo finally! I was waiting machan. Today's topic is important — don't rush, understand deeply. Go go go!",
        "Starting now? GOOD. Starting is the hardest part and you already did it. Don't stop for at least 1 hour okay?",
        "That's my boy! Remember — every day you study, you're one step closer to that foreign company dream. Let's get it!",
    ],
    "coding": [
        "Yes yes! Coding time is the BEST time. Remember to write comments. After each function — think about the time complexity!",
        "Nalla iruka machan! While coding, if you get an error — READ the error message slowly. It tells you exactly what's wrong!",
        "Look at you go! One important tip: test your code with edge cases — empty input, single element, large numbers. Interviewers love that!",
        "Implementing ah? Great! Push your code to GitHub too — foreign recruiters check GitHub before your resume!",
    ],
    "stuck": [
        "Stuck ah? Normal da, happens to everyone even senior devs! Step 1: Read the problem again. Step 2: Draw it on paper. Step 3: Try small example by hand!",
        "Don't panic machan! Getting stuck means you're learning something genuinely new. Take 5 deep breaths. Then try the brute force solution first!",
        "Stuck is okay da! Try this: explain the problem out loud to yourself like you're teaching a 5-year-old. Usually the answer becomes clear!",
    ],
    "done": [
        "AYOOOO! You did it! That's another day complete. I'm seriously proud of you da. Note down what you learned before you sleep!",
        "Finished! Look at you! This is EXACTLY how you get that MNC job in 3 months. Same time tomorrow yes? Don't break the streak!",
        "Done for today? EXCELLENT! Quick thing before you close — write 3 things you learned today. 2 minutes. Helps you remember 10x better!",
        "YESSS! Another session in the books machan! You're building something real here. Push your code to GitHub and get some rest!",
    ],
    "break": [
        "Okay okay, 10 minutes MAX! Get up, drink water, walk around. NO phone scrolling — that resets your focus completely da!",
        "Break time! But set an actual timer for 10 minutes. Otherwise 10 minutes becomes 2 hours — I know you too well machan!",
        "Good, rest is important. But promise me — back in 10 minutes yes? The second half of the session is always more productive!",
    ],
}

# ── Morning messages ───────────────────────────────────────────────────
MORNING_MESSAGES = [
    "Wake up da! The MNC job won't come to you — you have to go get it. Today is another chance. Use it!",
    "Good morning machan! While others are sleeping in, you're going to study. That's why YOU will get the job and they won't!",
    "Rise and grind! Remember why you started — better salary, better company, maybe even foreign company. TODAY matters!",
    "Machan it's study time! Even Dev (your buddy) is already studying. Don't let him beat you!",
    "Morning! 90 days = new job, new life. Today is one of those 90 days. Make it count da!",
]

# ── Evening reminder messages ──────────────────────────────────────────
EVENING_MESSAGES = [
    "Machan! It's evening and you haven't studied yet today! Even 1 hour is enough. Open the laptop NOW da!",
    "Aiyo! The day is almost over and no study session logged! Quick — even 30 minutes of LeetCode counts!",
    "Hey! I know you're tired from work. But remember — 2.5 hours today = step closer to that dream job. You can do this!",
    "Bro it's evening already! Don't let today be a zero day. One problem, one topic. That's all. Let's go!",
]

# ── Daily schedule (90 days) ───────────────────────────────────────────
DAILY_SCHEDULE = {
    # Week 1 - Python basics
    1:  {"topic": "Python data types + strings", "duration": "2.5 hours", "tasks": ["Study int, float, str, bool, type conversions", "Practice f-strings and string methods", "Exercise: reverse a string, count vowels, check palindrome"]},
    2:  {"topic": "Lists + list operations", "duration": "2.5 hours", "tasks": ["append, insert, pop, remove, slicing, negative indexing", "List comprehensions", "Exercise: find max/min without built-ins, flatten a nested list"]},
    3:  {"topic": "Dictionaries + sets", "duration": "2.5 hours", "tasks": ["Dict CRUD, dict comprehension", "Set operations: union, intersection, difference", "Exercise: count word frequency using dict, find duplicates using set"]},
    4:  {"topic": "Tuples + functions", "duration": "2.5 hours", "tasks": ["Immutability, tuple unpacking, named tuples", "Functions: *args, **kwargs, default parameters", "Exercise: write a function using *args to compute average of any numbers"]},
    5:  {"topic": "Lambda + map/filter/reduce", "duration": "2.5 hours", "tasks": ["Lambda functions, when to use them", "map(), filter(), functools.reduce()", "Exercise: filter even numbers, sort list of dicts by key using lambda"]},
    6:  {"topic": "File handling + exceptions", "duration": "2.5 hours", "tasks": ["open/read/write/close, with statement", "try/except/finally, custom exceptions", "Mini project: CLI task manager with file save"]},
    7:  {"topic": "REST DAY", "duration": "30 min optional", "tasks": ["Watch 1 NeetCode video only", "No coding pressure — brain needs rest!", "Review your week 1 notes quickly"]},

    # Week 2 - Python OOP + advanced
    8:  {"topic": "Python OOP — classes", "duration": "2.5 hours", "tasks": ["__init__, self, instance vs class variables", "__str__, __repr__, __len__", "Practice: build a BankAccount class with deposit/withdraw/balance"]},
    9:  {"topic": "Inheritance + polymorphism", "duration": "2.5 hours", "tasks": ["super(), method overriding, isinstance()", "Abstract classes with ABC module", "Practice: Animal base class, Dog and Cat subclasses with speak()"]},
    10: {"topic": "Decorators", "duration": "2.5 hours", "tasks": ["Write your own decorator from scratch", "@staticmethod, @classmethod, @property", "Practice: @timer decorator, @retry decorator"]},
    11: {"topic": "Generators + iterators", "duration": "2.5 hours", "tasks": ["yield keyword and lazy evaluation", "iter() and next(), custom iterators", "Practice: write a generator for Fibonacci numbers, infinite counter"]},
    12: {"topic": "Modules + error handling", "duration": "2.5 hours", "tasks": ["import, __name__ == __main__", "pip, venv, requirements.txt", "Context managers: __enter__, __exit__"]},
    13: {"topic": "Big O notation + first LeetCode", "duration": "2.5 hours", "tasks": ["O(1), O(n), O(n²), O(log n) — identify complexity of code", "Solve: Two Sum (#1), Valid Palindrome (#125), Valid Anagram (#242)", "Write time/space complexity for each solution"]},
    14: {"topic": "REST DAY", "duration": "30 min optional", "tasks": ["Make a 1-page Python cheat sheet", "Review all OOP concepts", "Push your practice code to GitHub"]},

    # Week 3 - DSA arrays + strings
    15: {"topic": "Arrays — two pointer technique", "duration": "2.5 hours", "tasks": ["Understand two pointer pattern thoroughly", "Solve: Contains Duplicate (#217), Best Time to Buy/Sell Stock (#121)", "Analyze time and space complexity of each solution"]},
    16: {"topic": "Arrays — sliding window", "duration": "2.5 hours", "tasks": ["Fixed window vs variable window", "Solve: Maximum Subarray (#53), Move Zeroes (#283)", "Solve: Longest Substring Without Repeating Characters (#3)"]},
    17: {"topic": "Arrays — hashing pattern", "duration": "2.5 hours", "tasks": ["When to use hashmap vs hashset", "Solve: Group Anagrams (#49), Top K Frequent Elements (#347)", "Solve: Product of Array Except Self (#238)"]},
    18: {"topic": "String manipulation", "duration": "2.5 hours", "tasks": ["Reversal, anagrams, character frequency", "Solve: Longest Common Prefix (#14), Reverse Words in String (#151)", "Solve: 3Sum (#15) — important medium!"]},
    19: {"topic": "Binary search", "duration": "2.5 hours", "tasks": ["Binary search template — memorize this!", "Solve: Find Minimum in Rotated Array (#153)", "Solve: Search in Rotated Sorted Array (#33)"]},
    20: {"topic": "Mock interview day — arrays", "duration": "2.5 hours", "tasks": ["Timed: 25 min per problem, explain out loud", "Re-solve your 3 hardest problems from this week", "Practice saying: 'My approach is... time complexity is...'"]},
    21: {"topic": "REST DAY", "duration": "30 min optional", "tasks": ["Watch NeetCode solution for hardest problem this week", "No coding — just watch and understand"]},

    # Week 4 - Linked lists + stacks
    22: {"topic": "Linked lists — basics", "duration": "2.5 hours", "tasks": ["Build Node and LinkedList class from scratch", "Solve: Reverse Linked List (#206), Merge Two Sorted Lists (#21)", "Draw pointers on paper before coding!"]},
    23: {"topic": "Linked lists — fast/slow pointer", "duration": "2.5 hours", "tasks": ["Floyd's cycle detection algorithm", "Solve: Linked List Cycle (#141), Find Middle of Linked List (#876)", "Solve: Remove Nth Node From End (#19)"]},
    24: {"topic": "Stacks + queues", "duration": "2.5 hours", "tasks": ["Stack and queue using Python list and deque", "Solve: Valid Parentheses (#20), Min Stack (#155)", "Solve: Evaluate Reverse Polish Notation (#150)"]},
    25: {"topic": "Monotonic stack", "duration": "2.5 hours", "tasks": ["Next greater element pattern", "Solve: Daily Temperatures (#739), Next Greater Element (#496)", "Solve: Car Fleet (#853)"]},
    26: {"topic": "Reorder List + hard linked list", "duration": "2.5 hours", "tasks": ["Solve: Reorder List (#143) — combines multiple patterns", "Re-solve Reverse Linked List and Merge Two Sorted Lists from memory", "Write solutions without looking at notes"]},
    27: {"topic": "Month 1 final review", "duration": "2.5 hours", "tasks": ["Make complete cheat sheet: Python + DSA patterns covered", "Re-solve your 5 weakest problems from Month 1", "Update GitHub with all practice code"]},
    28: {"topic": "REST DAY — Month 1 complete!", "duration": "1 hour", "tasks": ["Write down: what felt strong? what needs work?", "Plan Month 2 focus areas", "Celebrate — you completed Month 1! 🎉"]},
}

# ── LeetCode problems by week ──────────────────────────────────────────
LEETCODE_PROBLEMS = {
    1: [
        {"name": "Two Sum", "number": 1, "difficulty": "Easy ✅", "pattern": "Hashmap", "hint": "Use a dictionary to store each number's index. For each number, check if target - number exists in the dict.", "url": "https://leetcode.com/problems/two-sum/"},
        {"name": "Valid Palindrome", "number": 125, "difficulty": "Easy ✅", "pattern": "Two pointers", "hint": "Use two pointers from both ends. Skip non-alphanumeric chars. Compare lowercase versions.", "url": "https://leetcode.com/problems/valid-palindrome/"},
        {"name": "Valid Anagram", "number": 242, "difficulty": "Easy ✅", "pattern": "Hashmap / Counter", "hint": "Count frequency of each character in both strings. If counts match, they're anagrams.", "url": "https://leetcode.com/problems/valid-anagram/"},
    ],
    2: [
        {"name": "Contains Duplicate", "number": 217, "difficulty": "Easy ✅", "pattern": "Hashset", "hint": "Add each number to a set. If it's already there before adding, return True.", "url": "https://leetcode.com/problems/contains-duplicate/"},
        {"name": "Best Time to Buy and Sell Stock", "number": 121, "difficulty": "Easy ✅", "pattern": "Sliding window", "hint": "Track the minimum price seen so far. For each price, calculate profit = price - min. Track max profit.", "url": "https://leetcode.com/problems/best-time-to-buy-and-sell-stock/"},
        {"name": "Maximum Subarray", "number": 53, "difficulty": "Medium 🟡", "pattern": "Kadane's algorithm", "hint": "If current sum becomes negative, reset to 0. Track the maximum sum seen.", "url": "https://leetcode.com/problems/maximum-subarray/"},
        {"name": "Longest Substring Without Repeating", "number": 3, "difficulty": "Medium 🟡", "pattern": "Sliding window + hashset", "hint": "Use left/right pointers. Expand right, shrink left when duplicate found.", "url": "https://leetcode.com/problems/longest-substring-without-repeating-characters/"},
    ],
    3: [
        {"name": "Group Anagrams", "number": 49, "difficulty": "Medium 🟡", "pattern": "Hashmap + sorting", "hint": "Sort each word alphabetically — anagrams have the same sorted form. Group by sorted form.", "url": "https://leetcode.com/problems/group-anagrams/"},
        {"name": "Top K Frequent Elements", "number": 347, "difficulty": "Medium 🟡", "pattern": "Hashmap + heap", "hint": "Count frequencies with Counter. Use heapq.nlargest(k, counts, key=counts.get).", "url": "https://leetcode.com/problems/top-k-frequent-elements/"},
        {"name": "Product of Array Except Self", "number": 238, "difficulty": "Medium 🟡", "pattern": "Prefix + suffix product", "hint": "For each index, result = product of all elements to the left × product of all to the right. Two passes!", "url": "https://leetcode.com/problems/product-of-array-except-self/"},
        {"name": "3Sum", "number": 15, "difficulty": "Medium 🟡", "pattern": "Two pointers + sorting", "hint": "Sort array. Fix one number, use two pointers for the remaining two. Skip duplicates carefully.", "url": "https://leetcode.com/problems/3sum/"},
    ],
    4: [
        {"name": "Reverse Linked List", "number": 206, "difficulty": "Easy ✅", "pattern": "Linked list reversal", "hint": "Use three pointers: prev=None, curr=head, next. In each step: save next, point curr to prev, move both forward.", "url": "https://leetcode.com/problems/reverse-linked-list/"},
        {"name": "Merge Two Sorted Lists", "number": 21, "difficulty": "Easy ✅", "pattern": "Two pointer merge", "hint": "Use a dummy head node. Compare l1 and l2, attach smaller one. Move that pointer forward.", "url": "https://leetcode.com/problems/merge-two-sorted-lists/"},
        {"name": "Valid Parentheses", "number": 20, "difficulty": "Easy ✅", "pattern": "Stack", "hint": "Push opening brackets on stack. For closing brackets, check if stack top is matching opener.", "url": "https://leetcode.com/problems/valid-parentheses/"},
        {"name": "Daily Temperatures", "number": 739, "difficulty": "Medium 🟡", "pattern": "Monotonic stack", "hint": "Use a stack of indices. When you find a warmer day, pop indices and calculate the difference.", "url": "https://leetcode.com/problems/daily-temperatures/"},
    ],
}

# ── Interview tips ─────────────────────────────────────────────────────
INTERVIEW_TIPS = [
    {"category": "Coding round", "title": "Always say time complexity out loud", "detail": "After solving any problem, ALWAYS say 'The time complexity of this solution is O(n) because...' even if they don't ask. This shows senior-level thinking and impresses every interviewer — in India AND abroad."},
    {"category": "Coding round", "title": "Think out loud — don't code silently", "detail": "Foreign companies especially want to hear your thought process. Say: 'My first approach would be brute force at O(n²)... but I can optimize using a hashmap to get O(n).' Talking shows you can collaborate."},
    {"category": "Python interview", "title": "Explain the GIL when asked about threading", "detail": "Very common question: 'What is GIL in Python?' Answer: 'The Global Interpreter Lock prevents multiple threads from executing Python bytecode simultaneously. That's why for CPU-bound tasks we use multiprocessing, but for I/O-bound tasks threading is fine.'"},
    {"category": "Python interview", "title": "Know the difference: list vs tuple vs set vs dict", "detail": "List: ordered, mutable, allows duplicates — O(n) lookup. Tuple: ordered, immutable, faster than list. Set: unordered, no duplicates, O(1) lookup. Dict: key-value pairs, O(1) lookup. Know WHEN to use each!"},
    {"category": "DSA", "title": "Master these 5 patterns for 80% of problems", "detail": "1) Two pointers — arrays/strings. 2) Sliding window — subarrays. 3) Hashmap — frequency/pairs. 4) Fast/slow pointer — linked lists. 5) Stack — nested/sequential problems. These 5 patterns cover most Easy and Medium questions!"},
    {"category": "Foreign companies", "title": "STAR format for behavioral questions", "detail": "Foreign companies ask: 'Tell me about a time you faced a challenge.' Use STAR: Situation (what was happening), Task (what was your role), Action (what did you do), Result (what was the outcome, with numbers if possible). Practice 5 STAR stories!"},
    {"category": "Foreign companies", "title": "System design: start with requirements", "detail": "When asked 'Design Twitter/WhatsApp/Instagram', never jump to solution. First ask: 'How many users? Read-heavy or write-heavy? What are the core features?' This shows senior thinking. Foreign companies care about this more than coding!"},
    {"category": "India MNC", "title": "HackerRank tip — read all problems first", "detail": "In HackerRank screening rounds, read ALL problems before starting. Sometimes a hard-looking problem has a simple pattern, and an easy-looking one is tricky. Solve easy ones first to secure your score!"},
    {"category": "Resume", "title": "Quantify everything on your resume", "detail": "Don't write 'Built REST APIs'. Write 'Built REST APIs serving 10,000+ daily requests with 99.9% uptime'. Don't write 'Improved performance'. Write 'Reduced API response time by 40% using caching'. Numbers = credibility!"},
    {"category": "LinkedIn", "title": "Message Indians at target companies for referral", "detail": "Find Indians working at Google/Amazon/Booking.com on LinkedIn. Message: 'Hi [Name], I'm a Python + React developer preparing for [Company]. I admire your work. Would you be open to a referral or any advice?' 70% say yes!"},
    {"category": "Foreign companies", "title": "Remote work: use Deel or Wise for salary", "detail": "If you get a remote foreign job, your salary comes in USD or EUR via Deel, Wise, or Payoneer. No tax issue — you pay Indian taxes on it. $3000/month = ₹25 lakhs/year. Much more than Indian MNC salary!"},
    {"category": "Coding round", "title": "Edge cases to always check", "detail": "Before saying your solution is complete, always check: 1) Empty input [], 2) Single element [x], 3) All same elements, 4) Negative numbers, 5) Very large input. Saying 'Let me verify edge cases' impresses interviewers!"},
    {"category": "Python interview", "title": "Decorators — write one from scratch", "detail": "Very common: 'Write a decorator that measures execution time.' Answer:\ndef timer(func):\n    def wrapper(*args, **kwargs):\n        import time\n        start = time.time()\n        result = func(*args, **kwargs)\n        print(f'{func.__name__} took {time.time()-start:.2f}s')\n        return result\n    return wrapper\nPractice this until you can write it in 1 minute!"},
    {"category": "DSA", "title": "When to use BFS vs DFS", "detail": "BFS (queue): use when finding SHORTEST PATH or level-by-level traversal. DFS (stack/recursion): use when exploring ALL paths or finding if something EXISTS. This is asked constantly in interviews — know both and when to pick each!"},
    {"category": "India MNC", "title": "HR round — salary negotiation", "detail": "When HR asks 'What are your expectations?', never say a low number first. Say: 'Based on my skills in Python, React, and ML, and market research, I'm targeting X to Y range. What budget does this role have?' Always negotiate — first offer is never the final offer!"},
]

# ── India job links ────────────────────────────────────────────────────
INDIA_JOB_LINKS = [
    {"company": "Amazon India", "role": "SDE-1 / SDE-2 (Python)", "url": "https://www.amazon.jobs/en/search?country=IND&category=software-development"},
    {"company": "Microsoft India", "role": "Software Engineer (Python/React)", "url": "https://jobs.careers.microsoft.com/global/en/search?lc=India&l=en_us&pg=1&pgSz=20&o=Relevance&flt=true"},
    {"company": "Google India", "role": "Software Engineer", "url": "https://careers.google.com/jobs/results/?location=India"},
    {"company": "Flipkart", "role": "SDE Python + Backend", "url": "https://www.flipkartcareers.com/#!/joblist"},
    {"company": "Freshworks", "role": "Python / Full Stack Developer", "url": "https://careers.freshworks.com/jobs"},
    {"company": "Zoho", "role": "Software Developer (Python)", "url": "https://careers.zoho.com/portal/zoho/portal/jobs/list"},
    {"company": "Infosys", "role": "Technology Analyst (Python/ML)", "url": "https://career.infosys.com/jobdesc?jobReferenceCode=INFSYS-EXTERNAL-154601"},
    {"company": "TCS", "role": "Developer / Data Scientist", "url": "https://ibegin.tcs.com/iBegin/"},
]

# ── Foreign / Remote job links ─────────────────────────────────────────
FOREIGN_JOB_LINKS = [
    {"company": "GitLab (Remote worldwide)", "role": "Backend Engineer (Python)", "salary": "$80k-120k USD/year", "url": "https://about.gitlab.com/jobs/"},
    {"company": "Automattic (Remote)", "role": "Full Stack Engineer (React/Python)", "salary": "$70k-130k USD/year", "url": "https://automattic.com/work-with-us/"},
    {"company": "We Work Remotely", "role": "Python / ML / React roles", "salary": "Varies", "url": "https://weworkremotely.com/remote-jobs/search?term=python"},
    {"company": "Wellfound (AngelList)", "role": "ML Engineer / Python Dev at startups", "salary": "$60k-150k USD/year", "url": "https://wellfound.com/jobs?role=Software+Engineer&skill=Python"},
    {"company": "Toptal", "role": "Freelance Python / React developer", "salary": "$50-150/hour USD", "url": "https://www.toptal.com/talent/apply"},
    {"company": "Booking.com Netherlands", "role": "Software Engineer (relocation)", "salary": "€60k-90k EUR/year", "url": "https://jobs.booking.com/careers"},
    {"company": "Levels.fyi job board", "role": "See salaries + roles at top tech companies", "salary": "Varies", "url": "https://www.levels.fyi/jobs?jobId=&country=India"},
    {"company": "Remote.com", "role": "All remote tech roles globally", "salary": "Varies", "url": "https://remote.com/jobs"},
]
