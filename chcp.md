Windows `chcp` (Change Code Page) controls how Command Prompt interprets and displays text.

There are many Windows code pages for different languages, countries, and character sets. The code page number is an integer, but **not every number is a valid code page**.

Here are 20 useful code pages, including your original five.

## **Top 20 Windows code pages**

| No. | Command      | Language / Character set     |
| --- | ------------ | ---------------------------- |
| 1   | `chcp 65001` | UTF-8 – International        |
| 2   | `chcp 437`   | US English – DOS             |
| 3   | `chcp 850`   | Western European – DOS       |
| 4   | `chcp 852`   | Central European – DOS       |
| 5   | `chcp 855`   | Cyrillic – DOS               |
| 6   | `chcp 866`   | Russian – DOS                |
| 7   | `chcp 874`   | Thai                         |
| 8   | `chcp 932`   | Japanese – Shift-JIS         |
| 9   | `chcp 936`   | Simplified Chinese           |
| 10  | `chcp 949`   | Korean                       |
| 11  | `chcp 950`   | Traditional Chinese          |
| 12  | `chcp 1250`  | Central European – Windows   |
| 13  | `chcp 1251`  | Russian / Cyrillic – Windows |
| 14  | `chcp 1252`  | Western European – Windows   |
| 15  | `chcp 1253`  | Greek – Windows              |
| 16  | `chcp 1254`  | Turkish – Windows            |
| 17  | `chcp 1255`  | Hebrew – Windows             |
| 18  | `chcp 1256`  | Arabic – Windows             |
| 19  | `chcp 1257`  | Baltic – Windows             |
| 20  | `chcp 1258`  | Vietnamese – Windows         |

These are 20 useful code pages, not the complete Windows list. The identifiers and descriptions are documented by Microsoft.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://learn.microsoft.com\&sz=32)

Microsoft Learn+1



## **More language examples**

Russian

`866` or `1251`

Japanese

`932`

Chinese (Simplified)

`936`

Chinese (Traditional)

`950`

Korean

`949`

Arabic

`1256`

Greek

`1253`

Hebrew

`1255`

Thai

`874`

Vietnamese

`1258`

## **From-to integer values**

There is no continuous range of valid code pages.

Examples:

- `437` – valid
- `438` – not a standard Windows code page
- `866` – valid
- `1251` – valid
- `65001` – valid
- `65002` – not a standard Windows code page

Windows supports many more identifiers, including legacy IBM, Macintosh and Unicode encodings. The complete number of usable pages depends on Windows and installed components.

## **How to test code pages**

Run this in CMD:

```
chcp 65001
chcp 1251
chcp 866
chcp 936
chcp 932
```

To see your current code page:

```
chcp
```

To see the command help:

```
chcp /?
```

**My recommendation:** For your Russian-language `qdload.exe` and `qrflash.exe`, keep `866` because you confirmed that it displays the partition information correctly.

Microsoft's full reference: [Windows Code Page Identifiers](https://learn.microsoft.com/en-us/windows/win32/intl/code-page-identifiers?redirectedfrom=MSDN\&utm_source=chatgpt.com).

