#initialize connection to device
from netmiko import ConnectHandler

net_connect = ConnectHandler(
    device_type="cisco_xe",
    host="cisco5.domain.com",
    username="admin",
    password="password",
)

#-----------------------------------------------------------------------------#

#sending commands to a network device
show_arp = net_connect.send_command("show ip arp")
print(show_arp)
#Output:
# Protocol  Address    Age (min)  Hardware Addr   Type   Interface
# Internet  10.0.2.2         57   5255.0a00.0202  ARPA   GigabitEthernet1
# Internet  10.0.2.3        116   5255.0a00.0203  ARPA   GigabitEthernet1
# Internet  10.0.2.15         -   5254.0012.3456  ARPA   GigabitEthernet1

#-----------------------------------------------------------------------------#

#send an ordered list of commands to run consecutively
cfg_list = [
    "ip access-list extended TEST1",
    "permit ip any host 1.1.1.1",
    "permit ip any host 1.1.1.2",
    "permit ip any host 1.1.1.3",
    "permit ip any host 1.1.1.4",
    "permit ip any host 1.1.1.5",
]
cfg_output = net_connect.send_config_set(cfg_list)

#-----------------------------------------------------------------------------#

#to run 'copy running-config startup-config' use:
net_connect.save_config()

#-----------------------------------------------------------------------------#