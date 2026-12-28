import math

with open('08.txt') as f:
    seed = next(f).strip().removeprefix('Seed: ')
    start = int(next(f).removeprefix('Password start: '))
    length = int(next(f).removeprefix('Password length: '))

# After iteration N, the length of the string is
# len(seed) + N*(N+1)/2

def getch(i):  # zero-indexed
    assert i >= 0

    if i < len(seed):
        # print(f'answering from seed, index {i}')
        return seed[i]
    
    i = i - len(seed)

    # how many iterations before this one?
    N = int(math.sqrt(i))
    while (N + 1) * (N + 2) // 2 <= i:
        N += 1
    
    i -= N * (N + 1) // 2

    # print(f'{N} previous iterations, index {i} of this one')
    
    # in iteration N+1, we copied characters [N...2*N] (0-indexed)
    # in reverse to positions:
    #   len(seed) + N*(N+1)/2 ... len(seed) + N*(N+1)/2 + N
    # therefore character `i` in that iteration (going 0..N) came from:
    #   2*N - i

    return getch(2*N - i)

print(''.join([getch(i-1) for i in range(start, start+length)]))

start += 100000000000000

print(''.join([getch(i-1) for i in range(start, start+length)]))
