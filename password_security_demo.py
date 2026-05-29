#!/usr/bin/env python3
"""
教育目的パスワードセキュリティデモンストレーション
==================================================

このファイルは、パスワードセキュリティの基本概念を教育目的でデモするためのものです。
実際の攻撃には使用しないでください。

含まれるトピック:
- ハッシュ関数（SHA-256）の仕組み
- ソルトの重要性
- ブルートフォース攻撃の原理（短い文字列のみ）
- レインボーテーブル攻撃のシミュレーション
- パスワード強度の評価

注意: このコードは教育目的のみで使用してください。
"""

import hashlib
import itertools
import string
import time
from typing import Dict, List, Optional


# =============================================================================
# 1. ハッシュ関数のデモ
# =============================================================================

def hash_password(password: str, salt: str = "") -> str:
    """
    パスワードをSHA-256でハッシュ化する。
    
    Args:
        password: ハッシュ化するパスワード
        salt: ソルト（空の場合はソルトなし）
    
    Returns:
        ハッシュ化された16進数文字列
    """
    salted_password = password + salt
    return hashlib.sha256(salted_password.encode()).hexdigest()


def demo_hashing():
    """ハッシュ化のデモンストレーション"""
    print("\n=== ハッシュ化のデモ ===")
    
    password = "secure123"
    print(f"元のパスワード: {password}")
    
    # ソルトなし
    hashed_no_salt = hash_password(password)
    print(f"ソルトなしハッシュ: {hashed_no_salt}")
    
    # ソルトあり
    salt = "random_salt_123"
    hashed_with_salt = hash_password(password, salt)
    print(f"ソルトありハッシュ: {hashed_with_salt}")
    
    # 同じパスワードでもソルトが違うとハッシュが変わる
    salt2 = "different_salt_456"
    hashed_with_salt2 = hash_password(password, salt2)
    print(f"別のソルトでハッシュ: {hashed_with_salt2}")
    
    print("\n[解説] ソルトを使うことで、同じパスワードでも異なるハッシュが生成されます。")
    print("       これにより、レインボーテーブル攻撃への耐性が向上します。")


# =============================================================================
# 2. ブルートフォース攻撃の原理（教育用デモ）
# =============================================================================

def brute_force_demo(target_hash: str, charset: str = string.ascii_lowercase, 
                     max_length: int = 4) -> Optional[str]:
    """
    単純なブルートフォース攻撃の原理をデモする（教育用）。
    
    注意: これは非常に遅いアルゴリズムです。教育目的でのみ使用してください。
    
    Args:
        target_hash: ターゲットのハッシュ（SHA-256）
        charset: 使用する文字セット
        max_length: 最大のパスワード長
    
    Returns:
        見つかったパスワード、またはNone
    """
    print(f"\n[ブルートフォース] ターゲットハッシュ: {target_hash}")
    print(f"文字セット: {charset}, 最大長: {max_length}")
    
    start_time = time.time()
    total_attempts = 0
    
    for length in range(1, max_length + 1):
        for attempt in itertools.product(charset, repeat=length):
            candidate = "".join(attempt)
            candidate_hash = hash_password(candidate)
            total_attempts += 1
            
            if candidate_hash == target_hash:
                elapsed = time.time() - start_time
                print(f"見つかりました！パスワード: {candidate}")
                print(f"試行回数: {total_attempts}, 所要時間: {elapsed:.2f}秒")
                return candidate
    
    print(f"見つかりませんでした（試行回数: {total_attempts}）")
    return None


def demo_brute_force():
    """ブルートフォースのデモンストレーション"""
    print("\n=== ブルートフォース攻撃の原理デモ ===")
    
    # 短いパスワードを使ったデモ
    short_password = "abc"
    target_hash = hash_password(short_password)
    print(f"ターゲットパスワード: {short_password}")
    
    brute_force_demo(target_hash, max_length=3)
    
    print("\n[解説] ブルートフォース攻撃は、すべての可能な組み合わせを試す攻撃です。")
    print("       パスワードが長くなるほど、攻撃に必要な時間は指数関数的に増加します。")


# =============================================================================
# 3. レインボーテーブル攻撃のシミュレーション
# =============================================================================

def generate_rainbow_table(charset: str, max_length: int) -> Dict[str, str]:
    """
    小規模なレインボーテーブルを生成する（教育用）。
    
    Args:
        charset: 文字セット
        max_length: 最大のパスワード長
    
    Returns:
        ハッシュ -> パスワードの辞書
    """
    rainbow_table = {}
    for length in range(1, max_length + 1):
        for attempt in itertools.product(charset, repeat=length):
            candidate = "".join(attempt)
            candidate_hash = hash_password(candidate)
            rainbow_table[candidate_hash] = candidate
    return rainbow_table


def rainbow_table_attack(target_hash: str, rainbow_table: Dict[str, str]) -> Optional[str]:
    """
    レインボーテーブルを使った攻撃のシミュレーション。
    
    Args:
        target_hash: ターゲットのハッシュ
        rainbow_table: 事前計算されたレインボーテーブル
    
    Returns:
        見つかったパスワード、またはNone
    """
    return rainbow_table.get(target_hash)


def demo_rainbow_table():
    """レインボーテーブル攻撃のデモンストレーション"""
    print("\n=== レインボーテーブル攻撃のシミュレーション ===")
    
    # 小規模なレインボーテーブルを生成
    print("レインボーテーブルを生成中...")
    charset = string.ascii_lowercase  # a-z全体
    rainbow_table = generate_rainbow_table(charset, max_length=3)
    print(f"レインボーテーブルエントリ数: {len(rainbow_table)}")
    
    # ターゲットパスワード
    target_password = "cat"
    target_hash = hash_password(target_password)
    print(f"ターゲットパスワード: {target_password}")
    
    # 攻撃を実行
    start_time = time.time()
    found_password = rainbow_table_attack(target_hash, rainbow_table)
    elapsed = time.time() - start_time
    
    if found_password:
        print(f"見つかりました！パスワード: {found_password}")
        print(f"所要時間: {elapsed:.6f}秒")
    else:
        print("見つかりませんでした")
    
    print("\n[解説] レインボーテーブル攻撃は、事前計算されたハッシュテーブルを使って")
    print("       高速にパスワードを特定する攻撃です。ソルトを使うことで防ぐことができます。")


# =============================================================================
# 4. パスワード強度の評価
# =============================================================================

def calculate_password_entropy(password: str) -> float:
    """
    パスワードのエントロピーを計算する。
    
    Args:
        password: 評価するパスワード
    
    Returns:
        エントロピー（ビット）
    """
    if not password:
        return 0.0
    
    # 使用されている文字種類を判定
    has_lower = any(c in string.ascii_lowercase for c in password)
    has_upper = any(c in string.ascii_uppercase for c in password)
    has_digit = any(c in string.digits for c in password)
    has_special = any(c in string.punctuation for c in password)
    
    # 文字セットのサイズを決定
    charset_size = 0
    if has_lower:
        charset_size += 26
    if has_upper:
        charset_size += 26
    if has_digit:
        charset_size += 10
    if has_special:
        charset_size += 32  # 一般的な記号
    
    if charset_size == 0:
        charset_size = 70  # デフォルト
    
    # エントロピー = log2(charset_size^length)
    import math
    entropy = len(password) * math.log2(charset_size)
    return entropy


def evaluate_password_strength(password: str) -> str:
    """
    パスワードの強度を評価する。
    
    Args:
        password: 評価するパスワード
    
    Returns:
        強度の評価（"弱い", "普通", "強い", "非常に強い"）
    """
    entropy = calculate_password_entropy(password)
    
    if entropy < 28:
        return "弱い"
    elif entropy < 36:
        return "普通"
    elif entropy < 60:
        return "強い"
    else:
        return "非常に強い"


def demo_password_strength():
    """パスワード強度のデモンストレーション"""
    print("\n=== パスワード強度の評価 ===")
    
    test_passwords = [
        "password",
        "Password123",
        "P@ssw0rd!123",
        "aBcDeFgHiJkLmNoPqRsTuVwXyZ1234567890!@#$%^&*",
        "123456"
    ]
    
    for pwd in test_passwords:
        entropy = calculate_password_entropy(pwd)
        strength = evaluate_password_strength(pwd)
        print(f"パスワード: {pwd}")
        print(f"  エントロピー: {entropy:.1f} ビット")
        print(f"  強度: {strength}")
        print()
    
    print("[解説] エントロピーが高いほど、ブルートフォース攻撃に対する耐性が高まります。")
    print("       70ビット以上のエントロピーを目指しましょう。")


# =============================================================================
# 5. ソルトの重要性のデモ
# =============================================================================

def demo_salt_importance():
    """ソルトの重要性をデモする"""
    print("\n=== ソルトの重要性 ===")
    
    # 同じパスワードを複数のユーザーが使っているシナリオ
    passwords = ["password123", "password123", "password123"]
    
    print("ソルトなしの場合:")
    for i, pwd in enumerate(passwords, 1):
        hashed = hash_password(pwd)
        print(f"  ユーザー{i}: {hashed}")
    
    print("\nソルトありの場合:")
    salts = ["salt1", "salt2", "salt3"]
    for i, (pwd, salt) in enumerate(zip(passwords, salts), 1):
        hashed = hash_password(pwd, salt)
        print(f"  ユーザー{i}（ソルト: {salt}): {hashed}")
    
    print("\n[解説] ソルトを使うことで、同じパスワードでも異なるハッシュが生成されます。")
    print("       これにより、レインボーテーブル攻撃や辞書攻撃への耐性が向上します。")


# =============================================================================
# メイン関数
# =============================================================================

def main():
    """すべてのデモを実行する"""
    print("=" * 60)
    print("教育目的パスワードセキュリティデモンストレーション")
    print("=" * 60)
    
    demo_hashing()
    demo_brute_force()
    demo_rainbow_table()
    demo_password_strength()
    demo_salt_importance()
    
    print("\n" + "=" * 60)
    print("デモ完了！")
    print("=" * 60)
    print("\n[注意] このコードは教育目的のみで使用してください。")
    print("       実際の攻撃には使用しないでください。")


if __name__ == "__main__":
    main()
