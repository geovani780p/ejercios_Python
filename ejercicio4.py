logs = [
    ("192.168.1.1", "/home", "Chrome"),
    ("192.168.1.2", "/login", "Firefox"),
    ("192.168.1.1", "/dashboard", "Chrome"),
    ("192.168.1.3", "/home", "Edge"),
    ("192.168.1.2", "/home", "Firefox")
]

ip = {}

for i in logs:
    ip = i[0]
    url = i[1]

    if ip not in ip:
        ip[ip] = set()

    ip[ip].add(url)

print(ip)

url = {}

for i in logs:
    url = i[1]

    if url in url:
        url[url] = url[url] + 1
    else:
        url[url] = 1

print(url)

navegadores = {}

for i in logs:
    navegador = i[2]

    if navegador in navegadores:
        navegadores[navegador] = navegadores[navegador] + 1
    else:
        navegadores[navegador] = 1

mayor = 0
mejor = ""

for navegador in navegadores:
    if navegadores[navegador] > mayor:
        mayor = navegadores[navegador]
        mejor = navegador

print(mejor)
lista_de_ips = set()

for i in logs:
    lista_de_ips.add(i[0])

lista_de_ips = list(lista_de_ips)
lista_de_ips.sort()

print(lista_de_ips)
