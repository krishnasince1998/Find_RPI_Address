from scapy.all import ARP, Ether, srp

def scan(ip_range):
    # Create an ARP request packet
    arp_request = ARP(pdst=ip_range)
    broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_broadcast = broadcast / arp_request

    # Send the packet and receive responses
    answered_list = srp(arp_request_broadcast, timeout=2, verbose=False)[0]
    devices = []

    for sent, received in answered_list:
        devices.append({'ip': received.psrc, 'mac': received.hwsrc})

    return devices

if __name__ == "__main__":
    '''
    ## find all ipaddress
    ip_range = "192.168.5.1/24"  # Replace with your local network range
    devices = scan(ip_range)
    print("Connected devices:")
    for device in devices:
        print(f"IP: {device['ip']}, MAC: {device['mac']}")
    ## find all ipaddress
    '''

## find raspberry address
    ip_range = "192.168.5.1/24"  # Replace with your local network range
    scanned_devices = scan(ip_range)

    # Filter devices with MAC addresses starting with 'd8:3a:dd'
    filtered_devices = [device for device in scanned_devices if device['mac'].lower().startswith('d8:3a:dd')]

    #print("Filtered Devices (Matching MAC Prefix 'd8:3a:dd'):")
    for device in filtered_devices:
        print(f"IP: {device['ip']}, MAC: {device['mac']}")
## find raspberry address
