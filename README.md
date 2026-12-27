# Base64 Tools

在本地文件与 Base64 文本之间转换。

Two Python scripts for local file to Base64 round trips.

[官网](https://www.thewyj.uk/) · [GitHub](https://github.com/WYJ0904/base64-tools) · [MIT](LICENSE) · [第三方致谢](THIRD_PARTY_NOTICES.md)

## 使用与验证

Python 3.8+，无需构建。运行 `python encode.py input.bin encoded.txt` 和 `python decode.py encoded.txt restored.bin`。用 `python -c "from pathlib import Path as P; assert P('input.bin').read_bytes() == P('restored.bin').read_bytes()"` 比较文件。输出须为新路径。输入会整体读入内存，Base64 不提供保密性。

## 维护

当前公开源码按需维护。请先阅读 [贡献说明](CONTRIBUTING.md)，安全问题请[私下报告](SECURITY.md)。
