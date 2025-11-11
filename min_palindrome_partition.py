import sys


def get_palindrome_partitions(s: str) -> tuple[int, list[str]]:
    """
    Minimum Palindrome Partitioning sayısını hesaplar VE
    elde edilen optimal palindrom parçalarını döndürür.
    """
    n = len(s)

    if n <= 1:
        return 0, [s]

    # 1. Aşama: Palindrom Matrisini (is_palindrome[i][j]) Hesaplama (O(N^2))
    is_palindrome = [[False] * n for _ in range(n)]
    for length in range(1, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if length <= 2:
                is_palindrome[i][j] = (s[i] == s[j])
            else:
                is_palindrome[i][j] = (s[i] == s[j]) and is_palindrome[i + 1][j - 1]

    # ----------------------------------------------------
    # 2. Aşama: Minimum Kesmeleri (cut[i]) ve Optimal Kesme Noktalarını (split[i]) Hesaplama
    # ----------------------------------------------------

    # cut[i]: s[0..i] için minimum kesme sayısı
    cut = [0] * n
    # split[i]: s[0..i] için minimum kesmeye yol açan en iyi kesme noktası (j)
    # cut[j-1] + 1 formülünde kullanılan j değerini saklarız.
    # j=0 demek, s[0..i]'nin kendisi bir palindromdur.
    split = [0] * n

    for i in range(n):
        min_cuts = i
        best_j = 0  # En iyi kesme noktası

        for j in range(i + 1):
            if is_palindrome[j][i]:

                # Durum 1: j=0 ise (s[0..i] palindromdur)
                if j == 0:
                    current_cost = 0

                # Durum 2: j > 0 ise (cut[j-1] + 1)
                else:
                    current_cost = cut[j - 1] + 1

                if current_cost < min_cuts:
                    min_cuts = current_cost
                    best_j = j  # Yeni en iyi kesme noktasını kaydet

        cut[i] = min_cuts
        split[i] = best_j  # i'ye gelmek için en iyi başlangıç noktası j'dir.

    # ----------------------------------------------------
    # 3. Aşama: Optimal Parçalamayı Geriye Doğru Takip Etme
    # ----------------------------------------------------

    partitions = []
    i = n - 1
    while i >= 0:
        # En iyi başlangıç noktası (j) split[i]'de saklı
        j = split[i]

        # Palindrom parçası s[j..i]'dir
        palindrome_part = s[j: i + 1]
        partitions.append(palindrome_part)

        # Sonraki parçanın sonuna git: j-1
        i = j - 1

    # Parçaları tersten okuyarak doğru sırayı elde et
    partitions.reverse()

    return cut[n - 1], partitions


# ----------------------------------------------------
# Programın Giriş (Input) Kısmı
# ----------------------------------------------------

print("------------------------------------------------------------------")
input_string = input("Lütfen analiz etmek istediğiniz dizeyi (string) giriniz: ")

if not input_string:
    print("Dize boş olamaz.")
else:
    min_cuts, final_partitions = get_palindrome_partitions(input_string)

    print(f"\nGirilen Dize: '{input_string}'")
    print("------------------------------------------------------------------")
    print(f"Minimum Kesme Sayısı: {min_cuts}")
    print(f"Optimal Palindrom Parçaları: {' | '.join(final_partitions)}")
    print("------------------------------------------------------------------")