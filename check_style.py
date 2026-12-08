import sys
import os

# Ищем все файлы .cpp и .h в текущей папке
files_to_check = [f for f in os.listdir('.') if f.endswith(('.cpp', '.h'))]
has_error = False

for filename in files_to_check:
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped or stripped.startswith('//'):
            continue
            
        # Проверка отступов (таб или 4 пробела)
        if line.startswith('\t') or line.startswith('    '):
            print(f"ERROR: {filename}:{i}: Use 2 spaces for indentation.")
            has_error = True
            
        # Проверка while( без пробела
        if 'while(' in line.replace(' ', ''):
            print(f"ERROR: {filename}:{i}: Missing space after 'while'. Use 'while (' instead.")
            has_error = True

if has_error:
    sys.exit(1)
else:
    print("Style check passed.")
    sys.exit(0)