import streamlit as st

# Импортируйте ваши функции
def calculate_mask(nodes):
    zeros_count = high_power(nodes)
    ones_count = 32-zeros_count
    mask = []
    bin_mask = "1"*ones_count+"0"*zeros_count


    return [bin_address_to_dec(bin_mask), bin_mask]

def calculate_hmin_hmax(subnet, broadcast):
    splitted_subnet = subnet.split(".")
    splitted_broadcast = broadcast.split(".")

    splitted_subnet[-1] = str(int(splitted_subnet[-1])+1)
    splitted_broadcast[-1] = str(int(splitted_broadcast[-1])-1)

    hmin = ".".join(splitted_subnet)
    hmax = ".".join(splitted_broadcast)

    return hmin, hmax
def calculate_subnet_broadcast(nodes, ip_address):
    splitted_ip = ip_address.split(".")
    bin_ip = []
    zeros_count = high_power(nodes)
    for i in range(len(splitted_ip)):
        octet = bin(int(splitted_ip[i]))[2:]
        zeros = '0'*(8-len(octet))
        bin_ip.append(zeros+str(octet))
    bin_ip = "".join(bin_ip)
    ones_count = 32 - zeros_count

    subnet_bin = bin_ip[:ones_count] + '0' * zeros_count
    broadcast_bin = bin_ip[:ones_count] + '1' * zeros_count

    return bin_address_to_dec(subnet_bin), bin_address_to_dec(broadcast_bin)

def bin_address_to_dec(bin_ip):
    dec_ip = []
    for i in range(0, 32, 8):
        octet = int(bin_ip[i:i+8], 2)
        dec_ip.append((str(octet)))
    return ".".join(dec_ip)

def high_power(num):
    for i in range(2, num//+1):
        if 2**i >= num+2:
            return i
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