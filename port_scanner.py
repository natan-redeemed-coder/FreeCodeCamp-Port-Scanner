import socket

import common_ports


def get_open_ports(target, port_range, verbose = False):
    socket.setdefaulttimeout(0.5)

    try:
        socket.inet_pton(socket.AF_INET, socket.gethostbyname(target))
    except:
        if target[0].isdigit():
            return "Error: Invalid IP address"
        else:
            return "Error: Invalid hostname"

    open_ports = []

    for port in range(port_range[0], port_range[1] + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as socketConnection:
            result = socketConnection.connect_ex((target, port))
            if result == 0:
                open_ports.append(port)

    if target[0].isdigit():
        try:
            url = f"{socket.gethostbyaddr(target)[0]} "
            ip_address = f"({target})"
        except:
            url = ""
            ip_address = f"{target}"
    else:
        url = f"{target} "
        ip_address = f"({socket.gethostbyname(target)})"

    if verbose:
        message = f"Open ports for {url}{ip_address}\nPORT     SERVICE"
        for open_port in open_ports:
            message += f"\n{open_port:<9}{common_ports.ports_and_services[open_port]}"
        return message
    else:
        return(open_ports)