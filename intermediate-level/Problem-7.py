# Problem-7: Analyze Access Logs and Count IPs
# Parse Apache log and find the top 3 IPs with the most requests.
# Hint: Read file line-by-line and count IPs using collections.Counter.

from collections import Counter

def top_ips(logfile):
    counter = Counter()
    with open(logfile, 'r') as f:
        for line in f:
            ip = line.split()[0]
            counter[ip] += 1
    return counter.most_common(3)

# Example usage:
# print(top_ips("access.log"))
