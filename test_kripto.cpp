#include <iostream>
#include <sodium.h>
#include "kripto.h"
#include <cstring>

int main() {
    // 1️ inicijalizacija libsodium
    if (sodium_init() < 0) {
        std::cerr << "Ne mogu inicijalizirati libsodium!" << std::endl;
        return 1;
    }

    //  generiraj par ključeva (javni + privatni)
    uint8_t javni[32];
    uint8_t privatni[32];

    if (kripto_generiraj_kljuceve(javni, privatni) != 0) {
        std::cerr << "Greška pri generiranju ključeva!" << std::endl;
        return 1;
    }

    // definiraj plaintext
    const char *tekst = "Ovo je tajna poruka!";
    size_t duljina_teksta = strlen(tekst);

    // spremi pointere za šifrirani ključ i tekst
    uint8_t *sifrirani_kljuc = nullptr;
    size_t duljina_sifriranog_kljuca = 0;

    uint8_t nonce[24];
    uint8_t *sifrirani_tekst = nullptr;
    size_t duljina_sifriranog_teksta = 0;

    // šifriraj poruku
    if (kripto_sifriraj_poruku(
        javni,
        reinterpret_cast<const uint8_t*>(tekst),
        duljina_teksta,
        &sifrirani_kljuc,
        &duljina_sifriranog_kljuca,
        nonce,
        &sifrirani_tekst,
        &duljina_sifriranog_teksta
    ) != 0) {
        std::cerr << "Šifriranje neuspješno!" << std::endl;
        return 1;
    }

    std::cout << "Poruka je šifrirana! " <<std::endl;

    // dešifriraj poruku
    uint8_t *decrypted = nullptr;
    size_t duljina_decrypted = 0;

    if (kripto_desifriraj_poruku(
        javni,
        privatni,
        sifrirani_kljuc,
        duljina_sifriranog_kljuca,
        nonce,
        sifrirani_tekst,
        duljina_sifriranog_teksta,
        &decrypted,
        &duljina_decrypted
    ) != 0) {
        std::cerr << "Dešifriranje neuspješno!" << std::endl;
        return 1;
    }

    std::cout << "Poruka dešifrirana: ";
    std::cout.write(reinterpret_cast<char*>(decrypted), duljina_decrypted);
    std::cout << std::endl;

    kripto_sigurno_oslobodi(sifrirani_kljuc, duljina_sifriranog_kljuca);
    kripto_sigurno_oslobodi(sifrirani_tekst, duljina_sifriranog_teksta);
    kripto_sigurno_oslobodi(decrypted, duljina_decrypted);

    return 0;
}
