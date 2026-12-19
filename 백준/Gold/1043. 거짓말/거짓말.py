import sys


def main():
    input = sys.stdin.readline
    n, m = map(int, input().split())

    truth_data = list(map(int, input().split()))
    truth_people = truth_data[1:]

    parent = list(range(n + 1))

    def find(person):
        if parent[person] != person:
            parent[person] = find(parent[person])
        return parent[person]

    def union(a, b):
        root_a = find(a)
        root_b = find(b)

        if root_a != root_b:
            parent[root_b] = root_a

    parties = []

    for _ in range(m):
        party_data = list(map(int, input().split()))
        people = party_data[1:]
        parties.append(people)

        # 같은 파티에 참석한 사람들을 하나의 그룹으로 연결한다.
        for person in people[1:]:
            union(people[0], person)

    # 모든 연결이 끝난 뒤 진실을 아는 그룹의 대표를 구한다.
    truth_roots = {find(person) for person in truth_people}

    answer = 0

    for people in parties:
        if all(find(person) not in truth_roots for person in people):
            answer += 1

    print(answer)


if __name__ == "__main__":
    main()