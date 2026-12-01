from logica import FinanceManager
from persistencia import load_data
from interfaces import run_main_window, show_error


def main():
    try:
        categories_list, transactions_list = load_data()
    except (ValueError, KeyError, TypeError) as ex:
        show_error(f"El archivo de datos está dañado. Corríjalo antes de continuar. Detalles: {ex}")
        return
    else:
        finance_manager = FinanceManager(categories_list, transactions_list)
        run_main_window(finance_manager)
    

if __name__ == '__main__':
    main()

    