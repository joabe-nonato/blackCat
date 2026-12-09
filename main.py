# pyinstaller --onefile --noconfirm --name blackcat  main.py
from repos import aplicativo


def main():
    aplicativo()


if __name__ == '__main__':
    main()
    
    
### pyinstaller --onedir --clean --name litleblackcat main.py