"""Uzun imzalı linki model değil kod yazar. Araçlar modele kısa adres verir, cevap giderken burada çevrilir."""
import re

DRAFT = re.compile(r"drafts/[\w./-]+?\.(?:xlsx|docx)")


def finalize(answer: str, sign) -> str:
    """Cevaptaki her taslak adresini imzalı linkle değiştirir. `sign`, S3 anahtarını linke çeviren fonksiyon."""
    return DRAFT.sub(lambda m: sign(m.group(0)), answer)


def s3_signer(bucket: str, seconds: int = 3600):
    import boto3

    s3 = boto3.client("s3")
    return lambda key: s3.generate_presigned_url(
        "get_object", Params={"Bucket": bucket, "Key": key}, ExpiresIn=seconds)
