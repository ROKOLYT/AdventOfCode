import json

with open('data.json', 'r') as f:
    data = json.load(f)


def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort()
    merged = [intervals[0]]
    for low, high in intervals[1:]:
        prev_low, prev_high = merged[-1]
        if low <= prev_high + 1:
            merged[-1] = (prev_low, max(prev_high, high))
        else:
            merged.append((low, high))
    return merged


def solution() -> int:
    intervals = [(2026, 2026)]

    for line in reversed(data):
        op = line["op"]
        val = line["value"]
        cond = line.get("condition")
        next_intervals = []

        for low, high in intervals:
            if cond is None:
                if op == "add":
                    next_intervals.append((low - val, high - val))
                else:
                    next_intervals.append((val - high, val - low))
            else:
                c_op = cond["operator"]
                t = cond["threshold"]

                if c_op == "<":
                    f_low = max(low, t)
                    if f_low <= high:
                        next_intervals.append((f_low, high))
                else:
                    f_high = min(high, t)
                    if low <= f_high:
                        next_intervals.append((low, f_high))

                if op == "add":
                    t_low, t_high = low - val, high - val
                else:
                    t_low, t_high = val - high, val - low

                if c_op == "<":
                    t_high = min(t_high, t - 1)
                else:
                    t_low = max(t_low, t + 1)

                if t_low <= t_high:
                    next_intervals.append((t_low, t_high))

        intervals = merge_intervals(next_intervals)

    return sum(high - low + 1 for low, high in intervals)


print(solution())