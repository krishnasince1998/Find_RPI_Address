import psutil

def get_all_ipv4_addresses():
    ipv4_addresses = []
    # Iterate through all network interfaces
    for interface, addresses in psutil.net_if_addrs().items():
        for address in addresses:
            if address.family.name == 'AF_INET':  # Check for IPv4 address family
                ipv4_addresses.append((interface, address.address))
    return ipv4_addresses

if __name__ == "__main__":
    addresses = get_all_ipv4_addresses()
    print("IPv4 Addresses:")
    for interface, ip in addresses:
        print(f"Interface: {interface}, IP Address: {ip}")
