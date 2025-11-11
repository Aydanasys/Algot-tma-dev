def minCut(s: str) -> int:
    """
    Verilen dizeyi (s), her parçası bir palindrom olacak şekilde
    ayırmak için gereken minimum kesme sayısını hesaplar (O(N^2)).
    """
    n = len(s)

    # Özel durum
    if n <= 1:
        return 0

    # ----------------------------------------------------
    # 1. Aşama: Palindrom Matrisini (is_palindrome[i][j]) Hesaplama
    # ----------------------------------------------------
    is_palindrome = [[False] * n for _ in range(n)]

    for length in range(1, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1

            if length == 1:
                is_palindrome[i][j] = True
            elif length == 2:
                is_palindrome[i][j] = (s[i] == s[j])
            else:
                # Genel Durum: Uç karakterler eşit VE ortadaki alt dizi de palindrom olmalı
                is_palindrome[i][j] = (s[i] == s[j]) and is_palindrome[i + 1][j - 1]

    # ----------------------------------------------------
    # 2. Aşama: Minimum Kesmeleri (cut[i]) Hesaplama
    # cut[i] = s[0..i] için min kesme sayısı
    # ----------------------------------------------------
    cut = [0] * n  # cut dizisi (uzunluk N)

    for i in range(n):
        # Varsayılan olarak en kötü durum (i kesme)
        min_cuts = i

        # Olası tüm bölme/başlangıç noktalarını (j) dene (j: 0'dan i'ye kadar)
        for j in range(i + 1):

            # Eğer s[j..i] bir palindrom ise
            if is_palindrome[j][i]:

                # Durum 1: j=0 ise (Tüm s[0..i] zaten palindromdur)
                if j == 0:
                    min_cuts = 0
                    break

                    # Durum 2: j > 0 ise (Formül: cut[j-1] + 1)
                else:
                    new_cut_cost = cut[j - 1] + 1
                    min_cuts = min(min_cuts, new_cut_cost)

        cut[i] = min_cuts

    return cut[n - 1]


# ----------------------------------------------------
# Programın Giriş (Input) Kısmı
# ----------------------------------------------------

print("------------------------------------------------------------------")
# Kullanıcıdan dizeyi al
input_string = input("Lütfen analiz etmek istediğiniz dizeyi (string) giriniz: ")

# Fonksiyonu çalıştır ve sonucu al
result = minCut(input_string)

print(f"\nGirilen Dize: '{input_string}' (Uzunluk: {len(input_string)})")
print("------------------------------------------------------------------")
print(f"Minimum Palindrome Partitioning için gereken")
print(f"EN AZ KESME SAYISI: {result}")
print("------------------------------------------------------------------")