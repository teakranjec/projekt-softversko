#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <sys/stat.h>
#include "kripto.h"

int main(int argc, char *argv[]) {
    if (argc != 2) {
        printf("Usage: %s <email>\n", argv[0]);
        return 1;
    }

    const char *email = argv[1];

    uint8_t pub[32];
    uint8_t priv[32];

    kripto_init();
    kripto_generiraj_kljuceve(pub, priv);

    char dir[256];
    snprintf(dir, sizeof(dir), "data/%s", email);
    mkdir(dir, 0700);

    char path[256];

    snprintf(path, sizeof(path), "%s/public.key", dir);
    FILE *f = fopen(path, "wb");
    fwrite(pub, 1, 32, f);
    fclose(f);

    snprintf(path, sizeof(path), "%s/private.key", dir);
    f = fopen(path, "wb");
    fwrite(priv, 1, 32, f);
    fclose(f);

    printf("Ključevi generirani za %s\n", email);
    return 0;
}
