from eth_account import Account
from bit import Key
import secrets

if __name__ == "__main__":
    private_key_bytes  = secrets.token_bytes(32)

    k = Key.from_bytes(private_key_bytes)
    print(k.address)

    acct = Account.from_key(private_key_bytes)
    print(acct.address)
