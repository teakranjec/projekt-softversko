#include "kripto.h"

#include <stdlib.h>
#include <string.h>
#include <sodium.h>
#include <vector>

extern "C" {
    char* encrypt_string_base64(const char* plaintext, const uint8_t public_key[32])
    {
        uint8_t *encription_key = nullptr, *encription_text = nullptr;
        size_t encription_key_len =0, encription_text_len = 0;
        uint8_t nonce[24];

        if(kripto_sifriraj_poruku (  public_key,
                                    (const uint8_t*)plaintext,
                                    strlen(plaintext),  
                                    &encription_key, 
                                    &encription_key_len, 
                                    nonce, 
                                    &encription_text, 
                                    &encription_text_len) != 0)
                                    {
                                        printf("DEBUG: kripto_sifriraj_poruku failed!\n");
                                        return nullptr; 
                                    }

        size_t total_len = encription_key_len + 24 + encription_text_len;
        std::vector<uint8_t> buffer(total_len); 
        //u vector stavljamo oblik <kljuc><nonce><poruka>
        memcpy(buffer.data(), encription_key, encription_key_len); //lakše nego push_back
        memcpy(buffer.data() + encription_key_len, nonce, 24);
        memcpy(buffer.data() + encription_key_len + 24, encription_text, encription_text_len);

        size_t b64_len = sodium_base64_encoded_len(total_len, sodium_base64_VARIANT_ORIGINAL);
        char* b64 = (char*) malloc(b64_len);

        sodium_bin2base64(b64, b64_len, buffer.data(), total_len, sodium_base64_VARIANT_ORIGINAL);
        
        kripto_sigurno_oslobodi(encription_key, encription_key_len);
        kripto_sigurno_oslobodi(encription_text, encription_text_len);

        return b64;
    }
    char* decrypt_string_base64(const char* b64cipher, const uint8_t public_key[32], const uint8_t private_key[32])
    {
            //Podsjetnik: b64cypher je oblika <kljuc><nonce><poruka>
            size_t bin_len, b64_len = strlen(b64cipher);
            std::vector<uint8_t> bin(b64_len);
            sodium_base642bin(bin.data(), bin.size(),
                            b64cipher, b64_len,
                            nullptr, &bin_len, 
                            nullptr, sodium_base64_VARIANT_ORIGINAL);

            size_t encription_key_len = crypto_box_SEALBYTES + crypto_secretbox_KEYBYTES;
            uint8_t* encription_key = bin.data();
            uint8_t* nonce = bin.data() + encription_key_len;
            uint8_t* text = bin.data() + encription_key_len + 24;
            size_t encription_text_len = bin_len - encription_key_len - 24;

            uint8_t* plaintext = nullptr;
            size_t plaintext_len = 0;

            if(kripto_desifriraj_poruku(public_key, private_key,
            encription_key, encription_key_len,
            nonce, text, encription_text_len,
            &plaintext, &plaintext_len) != 0)
                return nullptr;

            char* result = (char*)malloc(plaintext_len + 1);
            memcpy(result, plaintext, plaintext_len);
            result[plaintext_len] = '\0';
                
            kripto_sigurno_oslobodi(plaintext, plaintext_len);
            return result;
    }
}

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