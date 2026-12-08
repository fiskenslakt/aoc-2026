from aocd import data, submit

# data = """Seed: abcde
# Password start: 60
# Password length: 8"""

data = data.splitlines()
seed = data[0].split(": ")[1]
pwd_start = int(data[1].split(": ")[1])
pwd_len = int(data[2].split(": ")[1])

string = seed
n = 1
# import pudb;pu.db
while len(string) <= pwd_start + pwd_len:
    string = string + string[n-1:n-1+n][::-1]
    n += 1

print("Part 1:", string[pwd_start-1:pwd_start-1+pwd_len])
