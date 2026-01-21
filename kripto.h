#ifndef KRIPTO_H
#define KRIPTO_H //zaštita od dvostrukog uključivanja
#include <stddef.h> 
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif //kompatibilnost s c++
    char* encrypt_string_base64(const char* plaintext, const uint8_t public_key[32]);
    char* decrypt_string_base64(const char* b64cipher, const uint8_t public_key[32], const uint8_t private_key[32]);



int kripto_init(void);
int kripto_generiraj_kljuceve(uint8_t javni_kljuc[32], uint8_t privatni_kljuc[32]);
int kripto_sifriraj_poruku(
    const uint8_t javni_kljuc_primatelja[32],
    const uint8_t *poruka,
    size_t duljina_poruke,
    uint8_t **sifrirani_kljuc,
    size_t *duljina_sifriranog_kljuca,
    uint8_t nonce[24],
    uint8_t **sifrirani_tekst,
    size_t *duljina_sifriranog_teksta
);
int kripto_desifriraj_poruku(
    const uint8_t javni_kljuc_primatelja[32],
    const uint8_t privatni_kljuc_primatelja[32],
    const uint8_t *sifrirani_kljuc,
    size_t duljina_sifriranog_kljuca,
    const uint8_t nonce[24],
    const uint8_t *sifrirani_tekst,
    size_t duljina_sifriranog_teksta,
    uint8_t **poruka,
    size_t *duljina_poruke
);
void kripto_sigurno_oslobodi(void *pokazivac, size_t duljina);
#ifdef __cplusplus
}
#endif

#endif /* KRIPTO_H */











