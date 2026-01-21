#include <jni.h>
#include <stdint.h>
#include <cstdlib>

#include "kripto.h"

/*JNI se koristi za prijevod koda.*/

extern "C" {
    JNIEXPORT jint JNICALL JNI_OnLoad(JavaVM*, void*)
    {
        if(kripto_init()!=0)
            return JNI_ERR;
        return JNI_VERSION_1_8;
    }

    JNIEXPORT jstring JNICALL
    Java_Kripto_encrypt(JNIEnv *env, jobject self, 
                        jstring plaintext,
                        jbyteArray publicKey)
    {
        const char *message = env->GetStringUTFChars(plaintext, nullptr);
        jbyte *public_key = env->GetByteArrayElements(publicKey, nullptr);
        jsize keyLen = env->GetArrayLength(publicKey);
        if(keyLen != 32) //ključ mora biti duljine 32
            return nullptr;
        
        char *encrypted = encrypt_string_base64(message, reinterpret_cast<uint8_t*>(public_key));

        env->ReleaseStringUTFChars(plaintext, message);
        env->ReleaseByteArrayElements(publicKey, public_key, 0);

        if(!encrypted)
            return nullptr;

        jstring result = env->NewStringUTF(encrypted);
        free(encrypted);

        return result;
    }

    JNIEXPORT jstring JNICALL
    Java_Kripto_decrypt(JNIEnv *env, jobject self, 
                        jstring cipher, jbyteArray publicKey,
                        jbyteArray privateKey)
    {
        const char *kriptiranText = env->GetStringUTFChars(cipher, nullptr);
        jbyte *public_key = env->GetByteArrayElements(publicKey, nullptr);
        jbyte *private_key = env->GetByteArrayElements(privateKey, nullptr);
        jsize keyLen1 = env->GetArrayLength(publicKey);
        if(keyLen1 != 32) //ključ mora biti duljine 32
            return nullptr;
        jsize keyLen2 = env->GetArrayLength(privateKey);
        if(keyLen2 != 32) //ključ mora biti duljine 32
            return nullptr;
        char *plain = decrypt_string_base64(kriptiranText, reinterpret_cast<uint8_t*>(public_key), reinterpret_cast<uint8_t*>(private_key));

        env->ReleaseStringUTFChars(cipher, kriptiranText);
        env->ReleaseByteArrayElements(publicKey, public_key, 0);
        env->ReleaseByteArrayElements(privateKey,private_key, 0);

        if(!plain)
            return nullptr;
        jstring result = env ->NewStringUTF(plain);
        free(plain);
        return result;
    }
}