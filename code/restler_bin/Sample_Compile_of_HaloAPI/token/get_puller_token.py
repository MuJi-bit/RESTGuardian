import json

def main():
    # 在这里填入你的 root 权限 Token (通常以 eyJhb... 开头)
    puller_token = "pat_eyJraWQiOiJFNmhoQmkxc2tlZUxmczJTVnVoQkVmY1hJVTFNSmpacldVOFItc3Z6b2k0IiwiYWxnIjoiUlMyNTYifQ.eyJpc3MiOiJodHRwOi8vNDcuMjM3LjEwNy41NDo4MDkwLyIsInN1YiI6ImthbmdjaHVuIiwiaWF0IjoxNzc2MDY1NTY3LCJqdGkiOiJjNjQ2MTIwMy05Yjg4LTlhZGEtMTQ5Ny01ZjhkMjFhZjk3M2YiLCJwYXRfbmFtZSI6InBhdC1oZ2lwejJtdyJ9.JIuuNvcaWNT96uH3Z59qT8J6MbB1RvXjXlSk3aeCvYT9f62fTF_OEOx1VRDjNrZUdrlTAmduo2CZf6S7oBZRDo6AX-SMfdjmVBG2sVDN5t2B3QXnpmihZEX8qphfq0DFJZeccOq9WYa3Ps0k1gGvMkCCkS57qTxJnAon4LB76fThEqBQFUV3c9Qppg9MqBtteDZ9LFJ1QxHPtB2Rc3Utrubadm894njgkifbubHyuSbkZP3ix0QwkAuqyxpzQVbJ-pc327iXeDamfRZsX4sBpZ1RfnU75TJ_ZrOV0k-V7hhqvL2UL7C250UXMIxi8gz5WcmhuEyVBYXaVoGRaVqI-QkQjRJjEgkbimX4Mx7Cccg8j1loIRgCX4nqbkQrhAEu1t0CtCt-BmOMCG_WuJut6a_3FX56owcLh70uUNxo3tSsTT_5MofkolSpNHZUW2094Vc9Y5YufXsh0JDECRAfJAGy2K46ue2URpe9gv7q868Um96SaEpR-L9HuEKqwalQ2zjQ1BnYuNt0sUnRKQTClZXPmU6olQI1gC8NlInpsILQouAUGkgi302g_s69D-8fT4jfVcS35v4bYVo1r2xERBqv3f3FCmb9DqxSRJj8qz5C8bmFwAUpdTfDw4qwi-y9PO00txV1YAmwJon2FKIWYybKthzAx8cxo8ERCSOI51k"
    
    # 构造 HTTP Header 中 Authorization 字段的完整值
    auth_value = f"Bearer {puller_token}"
    
    # RESTler 要求将 tag 映射到具体的 Token 值，并以 JSON 格式打印到标准输出
    output = {
        "authentication_token_tag": auth_value
    }
    
    print(json.dumps(output))

if __name__ == "__main__":
    main()