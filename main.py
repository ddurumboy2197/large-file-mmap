import mmap
import os

def mmap_file(file_path):
    # Faylni ochish
    with open(file_path, 'r+b') as file:
        # Faylni xotiraga yuklash
        mmap_file = mmap.mmap(file.fileno(), 0)
        
        # Faylni qidiruv qilish
        search_string = b"search_string"
        if search_string in mmap_file:
            print("Search string topildi.")
        else:
            print("Search string topilmadi.")
        
        # Faylni yuklashdan ozod qilish
        mmap_file.close()

# Fayl yo'nalishi
file_path = "katta_fayl.txt"

# Faylni xotiraga yuklash
mmap_file(file_path)
```

```python
import mmap
import os

def mmap_file(file_path):
    # Faylni ochish
    with open(file_path, 'r+b') as file:
        # Faylni xotiraga yuklash
        mmap_file = mmap.mmap(file.fileno(), 0)
        
        # Faylni qidiruv qilish
        search_string = b"search_string"
        if search_string in mmap_file:
            print("Search string topildi.")
        else:
            print("Search string topilmadi.")
        
        # Faylni yuklashdan ozod qilish
        mmap_file.close()

# Fayl yo'nalishi
file_path = "katta_fayl.txt"

# Faylni xotiraga yuklash
mmap_file(file_path)
