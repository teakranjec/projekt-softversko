#include "kripto.h"

#include <stdlib.h>
#include <string.h>
#include <sodium.h>

int kripto_init(void){
    if(sodium_init()<0)
        return -1;
    return 0;
}

int kripto_generiraj_kljuceve( uint8_t javni_kljuc[32], uint8_t privatni_kljuc[32])
{
    crypto_box_keypair(javni_kljuc, privatni_kljuc);
    return 0;
}

int kripto_sifriraj_poruku(
    const uint8_t javni_kljuc_primatelja[32],
    const uint8_t *poruka,
    size_t duljina_poruke,
    uint8_t **sifrirani_kljuc,
    size_t *duljina_sifriranog_kljuca,
    uint8_t nonce[24],
    uint8_t **sifrirani_tekst,
    size_t *duljina_sifriranog_teksta
)
{
    uint8_t session_key[crypto_secretbox_KEYBYTES]; //crypto_secretbox_KEYBYTES je definiran u libsodiumu (32B)

    //generiraj key
    randombytes_buf(session_key, crypto_secretbox_KEYBYTES);

    //generiraj nonce
    /*Koristi se jer nije dovoljno slati samo istu enkriptiranu poruku.
    Ne želimo da neželjeni čitać zna jesmo li poslali istu poruku više puta.*/
    randombytes_buf(nonce, crypto_secretbox_NONCEBYTES);

    *duljina_sifriranog_teksta = duljina_poruke + crypto_secretbox_MACBYTES;
    *sifrirani_tekst = (uint8_t*) malloc(*duljina_sifriranog_teksta);

    //provjera je li ok sifriran tekst.
    if(!(*sifrirani_tekst))
        return -1;

    crypto_secretbox_easy( *sifrirani_tekst, poruka, duljina_poruke, nonce, session_key);

    /*želimo da session_key bude dostupan samo primatelju.
    Pa ga sifriramo njegovim javnim ključem
    */
    *duljina_sifriranog_kljuca = crypto_box_SEALBYTES + sizeof session_key; //SEALBYTES je samo overhead (dodatni bajtovi za enkripciju)
    *sifrirani_kljuc = (uint8_t*) malloc(*duljina_sifriranog_kljuca);

    if(!(*sifrirani_kljuc))
        return -1;

    crypto_box_seal(*sifrirani_kljuc, session_key, sizeof session_key, javni_kljuc_primatelja);

    /*Primatelj poruke može dešifrirati session key preko svog private_keya.
    Zatim on dobiva session_key s kojim može dešifrirati poruku*/


    sodium_memzero(session_key, sizeof session_key);
    /*Jako važno da ne koristimo free, jer on samo oslobađa memoriju
    ali podaci ostanu o njoj. --> not safe*/
    
    return 0;

}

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
)
{
    uint8_t session_key[crypto_secretbox_KEYBYTES];

    if(crypto_box_seal_open (session_key, sifrirani_kljuc, duljina_sifriranog_kljuca, javni_kljuc_primatelja, privatni_kljuc_primatelja) != 0)
        return -1; //U ifu se desifrira. Ako ne uspije vrati -1.

    *duljina_poruke = duljina_sifriranog_teksta - crypto_secretbox_MACBYTES;
    *poruka = (uint8_t*) malloc(*duljina_poruke);
    if(!(*poruka))
        return -1;

    if(crypto_secretbox_open_easy(*poruka, sifrirani_tekst, duljina_sifriranog_teksta, nonce, session_key)!= 0)
    {
        free(*poruka);
        *poruka = nullptr;
        return -1;
    }

    sodium_memzero(session_key, sizeof session_key);
    return 0;
}

void kripto_sigurno_oslobodi(void *pokazivac, size_t duljina)
{
    if (!pokazivac || duljina == 0) return;

        sodium_memzero(pokazivac, duljina);

    free(pokazivac);
}