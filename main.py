from src.etl import run_etl
#from src.eda import run_eda
#from src.model import train_model

# ETL

def main():
    print("===== CREDIT CARD FRAUD PROJECT =====")


    df_cards_clean, df_users_clean, df_transactions_clean, df_labels, df_mcc = run_etl()
    #df_cards_clean, df_users_clean, df_transactions_clean, *_ = run_etl() #nếu muốn lấy 3 giá trị


    print("\n CARDS CLEAN")
    print(df_cards_clean.head())
    print(df_cards_clean.info())
    print("Shape:", df_cards_clean.shape)

    print("\n USERS CLEAN")
    print(df_users_clean.head())
    print(df_users_clean.info())
    print("Shape:", df_users_clean.shape)

    print("\n TRANSACTIONS CLEAN")
    print(df_transactions_clean.head())
    print(df_transactions_clean.info())
    print("Shape:", df_transactions_clean.shape)

    print("\n LABELS CLEAN")
    print(df_labels.head())
    print(df_labels.info())
    print("Shape:", df_labels.shape)

    print("\n MCC_CODES CLEAN")
    print(df_mcc.head())
    print(df_mcc.info())
    print("Shape:",df_mcc.shape)

    print("===== PIPELINE FINISHED =====")


'''
    # 2. EDA
    run_eda(df_clean)
    print("2. Hoàn thành EDA: Các biểu đồ đã được xuất.")

    # 3. Model
    model, accuracy = train_model(df_clean)
    print(f"3. Hoàn thành Model: Độ chính xác trên tập Test: {accuracy:.2%}")
    print("-" * 40)
    print("Dự án hoàn tất thành công!")
'''




if __name__ == "__main__":
    main()