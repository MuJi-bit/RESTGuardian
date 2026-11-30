import json

def main():
    writer_token = "pat_eyJraWQiOiJFNmhoQmkxc2tlZUxmczJTVnVoQkVmY1hJVTFNSmpacldVOFItc3Z6b2k0IiwiYWxnIjoiUlMyNTYifQ.eyJpc3MiOiJodHRwOi8vNDcuMjM3LjEwNy41NDo4MDkwLyIsInN1YiI6InRlc3R1c2VyIiwiaWF0IjoxNzc2MDY1NDkwLCJqdGkiOiIyZDdiNWU4YS0zYzYzLWMyMDktNzU0ZS01ZWZmNWU0YzdmNWQiLCJwYXRfbmFtZSI6InBhdC0wMzZ6eXM5eCJ9.dpF5cVDTkCVU_YLvpBJI7o9W3frZ_0_Q9YXS5iuUo0grHvLllEwwL3_kTREpMTPKYgk83_oxwshKbHi6C-yIF3NA9EB5_VEtMucUo5t0Q86jloaXQdLLAk20n8ZbnqbK2ld2xXLSncdq8emkdd8GSjdhCIFHoUj5lmo9m8p3hdXy_Cll8eOOB3j19_0LDwxwFjbQ1YyTuW4ndk3cJF1_eH3r274HZ2IIxGGoWPzme_zADnJx8FNKVPMpLTPpxkGOuqU0Ztj9jeXgKyrZWxjkusW0EI8zdikcn0sPyL15vDTGEqtNfGE8QFuineS92_jVn0I8KGhDNbwl02KbZU8TrT4EKWHFIRpH9tE-wtR3P5blxr31DkU5lYtrlEub06DIZ8VqURjgLjiO3w5rtKarGKC11aAOIZ3sTlEMDYhuLa2LhMN4zJV7NdDPpty6FxovSHBULjr3mIwXB18g89stL40qdFrqSICDQX4efftX8am-vySsQUwqfZtcloLZ4XOF7FD6d_C9B5jEuhAZCZLBREZXmeFsdl71KD4Eky3mRXpT5f6cIaxC-82qs_0OLE2EKOVmdenydI4Y_akUtyqGX_09lkprlh63v-Yc9rBiXF-f419r65kxzMZJo8d9Ew-hKNV27F1yH4DdVQ-48bfFD1YA3EnxJRWFrwLtawqdCVU"
    
    # 构造 HTTP Header 中 Authorization 字段的完整值
    auth_value = f"Bearer {writer_token}"
    
    # RESTler 要求将 tag 映射到具体的 Token 值，并以 JSON 格式打印到标准输出
    output = {
        "authentication_token_tag": auth_value
    }
    
    print(json.dumps(output))

if __name__ == "__main__":
    main()