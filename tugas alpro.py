def print_board(board, N):
    for i in range(N):
        for j in range(N):
            if board[i][j] == 1:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()
    print("\n")


def is_safe(board, row, col, N):
    # cek ke kiri (baris)
    for i in range(col):
        if board[row][i] == 1:
            return False

    # cek diagonal kiri atas
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # cek diagonal kiri bawah
    i, j = row, col
    while i < N and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True


def solve_nqueen(board, col, N):
    # jika semua queen sudah ditempatkan
    if col >= N:
        print("Solusi ditemukan:\n")
        print_board(board, N)
        return True

    # coba setiap baris di kolom ini
    for i in range(N):
        if is_safe(board, i, col, N):
            board[i][col] = 1
            print(f"Menaruh Q di ({i},{col})")
            print_board(board, N)

            if solve_nqueen(board, col + 1, N):
                return True

            # backtracking
            board[i][col] = 0
            print(f"Backtracking dari ({i},{col})")
            print_board(board, N)

    return False


# MAIN PROGRAM
N = 4
board = [[0 for _ in range(N)] for _ in range(N)]

if not solve_nqueen(board, 0, N):
    print("Tidak ada solusi")