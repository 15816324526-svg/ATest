from model import user

print(__name__)

if __name__ == "__main__" :
    print("main")

#判断是否为主文件
# When a Python module or package is imported,
# __name__ is set to the module's name. 
# Usually, this is the name of the Python file itself without the .py extension:
# >>> import configparser
# >>> configparser.__name__
# 'configparser'

# If the file is part of a package, __name__ will also include the parent package's path:
# >>> from concurrent.futures import process
# >>> process.__name__
# 'concurrent.futures.process'