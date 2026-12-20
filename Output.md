




```
when@master:~$ fastboot erase system
Erasing 'system'                                   FAILED (remote: 'Image is locked')
fastboot: error: Command failed
```






```
when@master:~$ fastboot getvar all 
< waiting for any device >
(bootloader) version:0.5
(bootloader) version-baseband:
(bootloader) version-bootloader:V055
(bootloader) display-panel:
(bootloader) charger-screen-enabled:0
(bootloader) max-download-size:	0x8000000
(bootloader) serialno:5cb393ac
(bootloader) kernel:lk
(bootloader) product:JioFi3
all: 
Finished. Total time: 0.010s
```


```
when@master:~$ 
when@master:~$ fastboot devices
5cb393ac	 fastboot
```


```
when@master:~$ fastboot oem device-info
(bootloader) 	Device tampered: false
(bootloader) 	Device unlocked: false
(bootloader) 	Charger screen enabled: false
(bootloader) 	Display panel: 
OKAY [  0.005s]
Finished. Total time: 0.005s
```

```
when@master:~$ fastboot erase system
Erasing 'system'                                   OKAY [  1.209s]
Finished. Total time: 1.217s
```



```
when@master:~$ fastboot flash system /home/when/Desktop/fl/JMR540_unlocked_patched_system/system.img
Warning: skip copying system image avb footer (system partition size: 0, system image size: 40566784).
Sending 'system' (39616 KB)                        OKAY [  1.351s]
Writing 'system'                                   OKAY [ 10.519s]
Finished. Total time: 11.892s
```


```
when@master:~$ fastboot erase recoveryfs
Erasing 'recoveryfs'                               OKAY [  1.183s]
Finished. Total time: 1.191s
```



```
when@master:~$ fastboot flash recoveryfs /home/when/Desktop/fl/JMR540_unlocked_patched_system/system.img
Warning: skip copying recoveryfs image avb footer (recoveryfs partition size: 0, recoveryfs image size: 40566784).
Sending 'recoveryfs' (39616 KB)                    OKAY [  1.277s]
Writing 'recoveryfs'                               OKAY [ 10.521s]
Finished. Total time: 11.822s
```



```
when@master:~$ fastboot erase modem 
Erasing 'modem'                                    OKAY [  1.135s]
Finished. Total time: 1.142s
```




```
when@master:~$ fastboot flash modem /home/when/Desktop/fl/JMR540_Firmware-main/modem.img
Warning: skip copying modem image avb footer (modem partition size: 0, modem image size: 51380224).
Sending 'modem' (50176 KB)                         OKAY [  1.672s]
Writing 'modem'                                    OKAY [ 13.091s]
Finished. Total time: 14.785s
```





```
when@master:~$ fastboot erase modem_bak 
Erasing 'modem_bak'                                OKAY [  1.134s]
Finished. Total time: 1.142s
```




```
when@master:~$ fastboot flash modem_bak /home/when/Desktop/fl/JMR540_Firmware-main/modem.img
Warning: skip copying modem_bak image avb footer (modem_bak partition size: 0, modem_bak image size: 51380224).
Sending 'modem_bak' (50176 KB)                     OKAY [  1.620s]
Writing 'modem_bak'                                OKAY [ 13.072s]
Finished. Total time: 14.717s
```


```
when@master:~$ fastboot reboot
Rebooting                                          OKAY [  0.004s]
Finished. Total time: 0.154s
```







 IHAVE TWO DRVICE

```
FXN_JMR540_R6.20 

FXN_JMR540_R6.16

```









---------------------------------------------------------



LTE
LTE Status Connection Status:No SIM


Network Information
Wireless Settings WiFi Status:Enabled
SSID:JioFi3_36EBF3
LAN Operating Mode:DHCP
Subnet Mask:255.255.0.0
Gateway IP:192.168.225.1
MAC Address:E8:9E:B4:36:EB:F3
Automatic Channel Selection Status:Enabled
WiFi Channel:5
WiFi Channel Bandwidth:20MHz
Wireless Security:WPA-PSK/WPA2-PSK
Number of clients attached:1
Total Data Used UL:16.69 GB
DL:306.93 GB




Device Details
Connection URL DNS Address:http://jiofi.local.html
Device Time Current Local Time:2026/12/18 17:41:28
Device Information ODM:Foxconn

Product ID:JMR540
OUI:E89EB4
Device Make:Wifi_Router
Serial Number:RUFMFGD00004899
IMEI:911560902695601
IMSI:
MSISDN:
ICCID:
Battery Charging:No Battery
Battery Capacity:No Battery
Primary MAC ID:E8:9E:B4:36:EB:F3
Host Name:JioFi3_36EBF3	
Frequency Bands Supported:B3, B5 and B40
Firmware Version:FXN_JMR540_R6.20
Firmware Creation Date:Sep 22 17:29:52 CST 2021
Hardware Version:FXN_JMR540_V065	


System Performance
Monitor Period Configuration System Perf. Monitor Period:30s
CPU Max. Usage:18.71%
CPU Min. Usage:18.71%

Memory Max. Usage:102832 KB	
Memory Min. Usage:102740 KB
Uplink Data Rate	
Current Data Rate:0 bps	Max Data Rate:0 bps Min Data Rate:0 bps	Downlink Data Rate	
Current Data Rate:0 bps	Max Data Rate:0 bps Min Data Rate:0 bps

--------------------------------------------------------------------------



LTE
LTE Status Connection Status:No SIM



Network Information
Wireless Settings WiFi Status:Enabled

SSID:JioFi3_105F12
LAN Operating Mode:DHCP
Subnet Mask:255.255.0.0
Gateway IP:192.168.225.1
MAC Address:A8:6B:AD:10:5F:12
Automatic Channel Selection Status:Enabled
WiFi Channel:5
WiFi Channel Bandwidth:20MHz
Wireless Security:WPA-PSK/WPA2-PSK
Number of clients attached:2
Total Data Used UL:0 KB
DL:0 KB



Device Details
Connection URL DNS Address:http://jiofi.local.html
Device Time Current Local Time:2026/12/18 18:51:12
Device Information ODM:Foxconn
Product ID:JMR540
OUI:A86BAD
Device Make:Wifi_Router
Serial Number:RUFMFLC00151854
IMEI:911525153385392
IMSI:
MSISDN:
ICCID:
Battery Charging:No Battery
Battery Capacity:No Battery
Primary MAC ID:A8:6B:AD:10:5F:12
Host Name:JioFi3_105F12	
Frequency Bands Supported:B3, B5 and B40
Firmware Version:FXN_JMR540_R6.16
Firmware Creation Date:Jun 21 09:06:12 CST 2018
Hardware Version:FXN_JMR540_V055	


System Performance
Monitor Period Configuration System Perf. Monitor Period:30s
CPU Max. Usage:33.58%
CPU Min. Usage:32.29%
Memory Max. Usage:103212 KB	
Memory Min. Usage:103064 KB
Uplink Data Rate	Current Data Rate:0 bps	
Max Data Rate:0 bps
Min Data Rate:0 bps	
Downlink Data Rate	Current Data Rate:0 bps	
Max Data Rate:0 bps
Min Data Rate:0 bps
-------------------------------




