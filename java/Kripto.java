public class Kripto{
    static {
        System.loadLibrary("kripto"); // libkripto.so
    }

    public native String encrypt(String plaintext, byte[] publicKey);
    public native String decrypt(String cipher, byte[] publicKey, byte[] privateKey);
}