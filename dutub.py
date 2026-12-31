videos = []
all_categories = set()
memo = {}

for line in range(int(input())):
    seconds, categories = input().strip().split()
    videos.append((int(seconds), set(categories)))

    for c in categories:
        all_categories.add(c)


def minimize(videos, used_categories, used_time, i=0):
    if i >= len(videos):
        if used_categories == all_categories:
            return used_time
        return float("inf")

    k = tuple(sorted(used_categories)), used_time

    if k in memo:
        return memo[k]

    memo[k] = min(
        minimize(videos, used_categories.union(videos[i][1]), used_time + videos[i][0], i + 1),
        minimize(videos, used_categories, used_time, i + 1)
    )
    return memo[k]


best = minimize(videos, used_categories=set(), used_time=0)
print(best)
