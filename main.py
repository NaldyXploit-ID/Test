import random, string

def generate_signature_check(file_path):
    return f"Checking file {file_path} ..."

if __name__ == "__main__":
    print(generate_signature_check('test.php'))
