import streamlit as st

# Импортируйте ваши функции
from calculator import calculate_mask, calculate_subnet_broadcast, calculate_hmin_hmax

# --- Streamlit интерфейс ---
st.set_page_config(
    page_title="IP Calculator",
    page_icon="🌐",
    layout="centered"
)

# Заголовок
st.title("🌐 IP Calculator")
st.markdown("Расчет параметров IP-сети по количеству узлов")
st.markdown("---")

# Ввод данных
col1, col2 = st.columns(2)

with col1:
    ip_address = st.text_input(
        "Введите IP-адрес",
        "192.168.1.0",
        placeholder="192.168.1.0",
        help="Введите IP-адрес сети"
    )

with col2:
    nodes = st.number_input(
        "Введите количество узлов",
        min_value=1,
        value=10,
        help="Минимальное количество узлов: 1"
    )

# Кнопка расчета
calculate_btn = st.button("🎯 Рассчитать", type="primary", use_container_width=True)

# Обработка и вывод результатов
if calculate_btn:
    if not ip_address:
        st.error("❌ Пожалуйста, введите IP-адрес")
    else:
        try:
            # Вызов ваших функций
            mask, bin_mask = calculate_mask(nodes)
            subnet, broadcast = calculate_subnet_broadcast(nodes, ip_address)
            hmin, hmax = calculate_hmin_hmax(subnet, broadcast)

            # Успешное сообщение
            st.success("✅ Расчет выполнен!")

            # Вывод результатов в красивом формате
            st.subheader("📊 Результаты:")

            # В колонках для лучшего отображения
            col1, col2 = st.columns(2)

            with col1:
                st.info(f"**MASK:** {mask}")
                st.info(f"**SUBNET:** {subnet}")
                st.info(f"**BROADCAST:** {broadcast}")

            with col2:
                st.info(f"**HMIN:** {hmin}")
                st.info(f"**HMAX:** {hmax}")


        except Exception as e:
            st.error(f"❌ Ошибка при расчете: {str(e)}")

# Инструкция
st.markdown("---")
st.markdown("""
### 💡 Как пользоваться:
1. Введите IP-адрес сети
2. Укажите количество необходимых узлов
3. Нажмите кнопку "Рассчитать"
4. Получите все параметры подсети
""")