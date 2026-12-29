## ImageEncrypt

### 簡介
參考 [CCISA 刊物論文](https://cccisa.ccisa.org.tw/article/download/1900/1907)實作的多張影像 XOR 加密／解密 CLI 工具。

### 支援演算法：
* `chan`（`ChanCipher`）：需奇數張影像（至少 3 張），由第一張影像部分像素作為 PRNG seed 產生金鑰影像。
* `chenwu`（`ChenWuCipher`）：至少 2 張影像，產生隨機金鑰影像進行 XOR 鏈式加解密。
* `chenwufix`（`ChenWuFixCipher`）：修正版，於中間項額外 XOR 金鑰影像（plain[i-1] ^ plain[i] ^ key）。

### Usage
* `poetry run python -m image_encrypt --cipher {cipher_name} --input {input_folder} --output {output_folder} [--decrypt]`

### Example
* `poetry run python -m image_encrypt --cipher chenwufix --input plain --output encrypt`
* `poetry run python -m image_encrypt --cipher chenwufix --input encrypt --output decrypt --decrypt`
