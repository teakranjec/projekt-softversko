# projekt-softversko
Projekt za kolegij Softversko inženjerstvo u akademskoj godini 2025./2026.

za test koristiti dva terminala u repozitoriju.
koristiti naredbe:
javac JavaPeer.java
java -Djava.library.path=. JavaPeer <mail> <port>

otvori korisnicko_gui:
python korisnicko_gui.py



//Note to self: Problem s buildanjem JNI -> koristi ovu naredbu
g++ -std=c++17 -fPIC -shared   KriptoJNI.cpp kripto.cpp   -o libkripto.so   -lsodium   -I/usr/lib/jvm/java-17-openjdk-amd64/include   -I/usr/lib/jvm/java-17-openjdk-amd64/include/linux