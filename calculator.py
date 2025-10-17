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

ip_address = input("Введите ip-address: ")
nodes = int(input("Введитее количество узлов: "))
print()

mask, bin_mask = calculate_mask(nodes)
subnet, broadcast = calculate_subnet_broadcast(nodes, ip_address)
hmin, hmax = calculate_hmin_hmax(subnet, broadcast)

print(f'MASK: {mask} \nSUBNET: {subnet} \nBROADCAST: {broadcast} \nHMIN: {hmin} \nHMAX: {hmax}')
