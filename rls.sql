-- Agent tek bir servis kullanıcısıyla bağlanır, satırları soruyu soran kişi belirler.
CREATE RLS POLICY sadece_kendi_kayitlari
WITH (yetkili_email VARCHAR(256))
USING (yetkili_email = current_setting('app.username', FALSE));

ATTACH RLS POLICY sadece_kendi_kayitlari ON satis.siparis TO ROLE agent_rol;
ALTER TABLE satis.siparis ROW LEVEL SECURITY ON;

-- Her istekte, agent'ın SQL'inden önce kod çalıştırır. Değer JWT'den gelir, modelden değil.
SELECT set_config('app.username', 'ayse@ornek.com', FALSE);
