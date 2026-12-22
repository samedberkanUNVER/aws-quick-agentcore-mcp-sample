# AWS Quick + AgentCore: MCP sunucusu örneği

AWS Quick'ten Amazon Bedrock AgentCore üzerindeki bir agent'a MCP ile bağlanmak için küçük bir örnek. Quick tek bir araç görüyor, arkasına kendi agent'ınızı koyuyorsunuz.

| Dosya | Ne yapar |
|---|---|
| `server.py` | Quick'in gördüğü tek araç. MCP sunucusu, `readOnlyHint` ve tek satır JSON log |
| `deploy_runtime.py` | AgentCore Runtime'ı JWT doğrulamasıyla kurar |
| `rls.sql` | Redshift'te kullanıcıya göre satır yetkisi |
| `links.py` | Uzun imzalı S3 linkini model yerine kod yazar |
| `online_eval.py` | Canlı oturumların bir kısmını AgentCore Evaluations ile puanlatır |
| `slow_queries.sql` | Athena'da en yavaş soruları listeler |
| `test_ornek.py` | AWS hesabı istemeyen testler |

## Deneme

```bash
uv run --with-requirements requirements.txt --with pytest pytest test_ornek.py
```

Sunucuyu yerelde açmak için:

```bash
uv run --with-requirements requirements.txt python server.py
```

MCP adresi `http://localhost:8000/mcp` olur.

## Bilmeniz gerekenler

- `run_agent` sabit cevap döner, kendi agent'ınızı buraya bağlayın.
- Kod MCP Python SDK 2.x ile yazıldı. 1.x'te sınıfın adı `FastMCP` ve bazı ayarlar farklı yerde.
- `deploy_runtime.py` ve `online_eval.py` AWS hesabınızda kaynak açar ve ücret doğurabilir. Gereken değerleri ortam değişkenlerinden okurlar.
- SQL dosyaları örnektir. Tablo ve rol adlarını kendinize göre değiştirin. Agent'ın yazdığı SQL'de `set_config` çağrısını ayrıca engelleyin.

## Lisans

[MIT](LICENSE)
