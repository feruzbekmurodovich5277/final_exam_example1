def secret_text_encoder(text: str, cipher_dict:dict[str,str])->str:
    for key, value in cipher_dict.items():
        text=text.replace(key, value)
    return text

cipher = {'a': '@', 's': '$', 'e': '3', 't': '7'}
print(secret_text_encoder("aste", cipher))
# Output: @$73
