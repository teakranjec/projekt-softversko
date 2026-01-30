import java.net.*;
import java.io.*;
import java.util.*;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.nio.file.Files;
import java.nio.file.Paths;


public class JavaPeer {
    Kripto kripto = new Kripto();

    byte[] myPublicKey;
    byte[] myPrivateKey;
    Map<String,byte[]> publicKeys = new HashMap<>();

    //Učitaj sve public keyeve
    byte[] readKey(String path) throws IOException{
        return java.nio.file.Files.readAllBytes(java.nio.file.Paths.get(path));
    }
    // Traži ključeve ovog peer-a
    void loadMyKeys(){
        try{
            File dataDir = new File("../data");
            File userDir = new File(dataDir, myEmail);
            // Ako folder ne postoji napravi ga
            if(!userDir.exists()){
                userDir.mkdirs();
            }
            
            myPublicKey = readKey(new File(userDir, "public.key").getAbsolutePath());
            myPrivateKey = readKey(new File(userDir, "private.key").getAbsolutePath());
        } catch(IOException exc){
            throw new RuntimeException("Ne mogu učitat svoje ključeve", exc);
        }
    }


    // Identitet ovog peer-a
    String myEmail;
    int myPort;

    // Poznati peer-ovi (email -> IP + port)
    Map<String, PeerInfo> peers = new HashMap<>();

    // Poruke koje još nisu isporučene
    List<Message> pendingMessages = new ArrayList<>();

    File inboxFile;
    File sentFile;
    File outboxFile;
    
    public JavaPeer(String email, int port) {
        this.myEmail = email;
        this.myPort = port;

        String baseDir = System.getProperty("user.dir");
        File dataDir = new File(baseDir, "../data");
        
        inboxFile = new File(dataDir, email + "_inbox.txt");
        sentFile = new File(dataDir, email + "_sent.txt");
        outboxFile = new File(dataDir, email + "_outbox.txt");
    }
    // Čitaj sve korisnike iz users
    void loadPeers() {
        try (BufferedReader br = new BufferedReader(new FileReader("../data/users.txt"))) {
            String line;
            while ((line = br.readLine()) != null) {
                String[] parts = line.split("\\|");
                if (parts.length == 4) {
                    String email = parts[0];
                    String ip = parts[2];
                    int port = Integer.parseInt(parts[3]);
                    peers.put(email, new PeerInfo(ip, port)); // Spremi podatke o peer-ova u mapu
                    publicKeys.put(email, readKey("../data/" + email+ "/public.key"));
                }
            }
            System.out.println("Učitano " + peers.size() + " korisnika iz baze.");
        } 
        catch (IOException e) {
            System.err.println("Greška pri učitavanju korisnika: " + e.getMessage());
        }
    }
    // Main
    public static void main(String[] args) throws Exception {

        // 1. Provjeri argumente
        if (args.length != 2) {
            System.out.println("Usage: java JavaPeer <email> <port>");
            return;
        }

        // 2. Stvori objekt i učitaj podatke
        JavaPeer peer = new JavaPeer(args[0], Integer.parseInt(args[1]));
        // 3. Učitavanje korisnika i kljućeva iz datoteke (umjesto ručnog upisivanja)
        peer.loadPeers();
        peer.loadMyKeys(); 

        // 4. Pokreni server
        new Thread(() -> peer.startServer()).start();

        // 5. Tajmer za retry
        Timer timer = new Timer();
        timer.schedule(new TimerTask() {
            public void run() {
                peer.retryPendingMessages(); //Pokušaj opet poslati neuspjele poruke
                peer.processOutbox(); //Provjeri ima li nešto novo u outboxu
            }
        }, 5000, 5000);
    }

    // Procesiraj outbox
    void processOutbox() {
        if (!outboxFile.exists()) return; //JAOOO OVA LINIJA KODA MI JE DALA GLAVOBOLJE

        try {
            // 1. Čitaj sve poruke iz outbox-a
            BufferedReader br = new BufferedReader(new FileReader(outboxFile));
            String line;
            List<String> linesProcessed = new ArrayList<>();

            while ((line = br.readLine()) != null) {
                // Ako je linija prazna, preskoči
                if (line.trim().isEmpty()) continue;

                Message msg = Message.fromString(line);
                if (msg != null) {
                    System.out.println("Java šalje poruku iz outboxa za: " + msg.to);
                    
                    // Pozivamo sendDirect ili dodajemo u pending
                    // Ne sendMessage() jer bi ona opet pisala u sent
                    PeerInfo peer = peers.get(msg.to); // Nađi primatelja, ako je online šalji direktno, inače pending
                    if (peer != null && isPeerOnline(peer)) {
                        sendDirect(peer, msg);
                    } else {
                        pendingMessages.add(msg);
                    }
                    linesProcessed.add(line);
                }
            }
            br.close();

            // 2. Nakon obrade svih poruka briši sadržaj outbox-a
            if (!linesProcessed.isEmpty()) {
                PrintWriter pw = new PrintWriter(outboxFile);
                pw.print(""); // Piše prazan string, tj. briše sve
                pw.close();
            }

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
    // Server dio
     void startServer() {
        new Thread(() -> {
            try {
                // Otvori port i čekaj
                ServerSocket serverSocket = new ServerSocket(myPort); 
                System.out.println("Peer sluša na portu " + myPort);

                while (true) {
                    Socket socket = serverSocket.accept(); // Prihvati dolaznu vezu
                    BufferedReader in = new BufferedReader(
                            new InputStreamReader(socket.getInputStream())
                    );

                    String data = in.readLine();
                    if (data != null) {
                        Message msg = Message.fromString(data);
                        byte[] senderPublicKey = publicKeys.get(msg.from);
                        
                        if(myPublicKey == null)
                        {
                          System.out.println("Nedostaje javni ključ pošiljatelja: " + msg.from);
                                msg.text = "[NEDEKRIPTIRANA PORUKA]";  
                        }
                        else{
                        String dekriptiranoMsg = kripto.decrypt(msg.text, myPublicKey, myPrivateKey);
                        String dekriptiranoSubject = kripto.decrypt(msg.subject, myPublicKey, myPrivateKey);

                        //Provjeri ispravnost
                        if(dekriptiranoMsg == null || dekriptiranoSubject == null){
                            System.out.println("Dekriptiranje poruke od " + msg.from + " nije uspjelo!");
                            msg.text = "[NEDEKRIPTIRANA PORUKA]";
                            msg.subject = "[NEDEKRIPTIRAN SUBJECT]";
                        }
                        else{
                            msg.text = dekriptiranoMsg;
                            msg.subject = dekriptiranoSubject;
                        }    
                        saveInbox(msg); // Spremi u inbox poruku
                        System.out.println("Subject poruke:" + msg.subject + "\nPrimljena poruka: " + msg.text);
                        }
                    }

                    socket.close();
                }
            } catch (Exception e) {
                e.printStackTrace();
            }
        }).start();
    }

    // Pokušaj slanja poruke
    void sendMessage(Message msg) {
        saveSent(msg);

        PeerInfo peer = peers.get(msg.to);
        if (peer != null && isPeerOnline(peer)) {
            sendDirect(peer, msg);
        } else {
            pendingMessages.add(msg);
        }
    }

    // Provjera je li peer online
    boolean isPeerOnline(PeerInfo peer) {
        try (Socket s = new Socket()) {
            s.connect(new InetSocketAddress(peer.ip, peer.port), 2000);
            return true;
        } catch (IOException e) {
            return false;
        }
    }

    // Direktno šalji poruku, enkripcija
    void sendDirect(PeerInfo peer, Message msg) {
        try {
            byte[] keyReciever = publicKeys.get(msg.to);

            String encryptedTxt = kripto.encrypt(msg.text, keyReciever);
            String encryptedSubject = kripto.encrypt(msg.subject, keyReciever);

            Message encryptedMsg = new Message(msg.from, msg.to, encryptedSubject, encryptedTxt);

            Socket socket = new Socket(peer.ip, peer.port);
            PrintWriter out = new PrintWriter(socket.getOutputStream(), true);
            out.println(encryptedMsg.toFileString());
            socket.close();
        } catch (Exception e) {
            pendingMessages.add(msg);
        }
    }
    // Ponovno probaj poslat pending
    void retryPendingMessages() {
        if (pendingMessages.isEmpty()) return;

        System.out.println("Pokušaj ponovnog slanja neisporučenih poruka...");
        Iterator<Message> iterator = pendingMessages.iterator();
    
        while (iterator.hasNext()) {
            Message msg = iterator.next();
            PeerInfo peer = peers.get(msg.to);
        
            if (peer != null) {
                try {
                    // Pokušaj direktnog slanja
                    byte[] keyReciever = publicKeys.get(msg.to);
                    if(keyReciever == null){
                        System.out.println("Nedostaje javni ključ primatelja: " + msg.to);
                        continue;
                    }
                    String encryptedTxt = kripto.encrypt(msg.text, keyReciever);
                    String encryptedSubject = kripto.encrypt(msg.subject, keyReciever);

                    Message encryptedMsg = new Message(msg.from, msg.to, encryptedSubject, encryptedTxt);

                    Socket socket = new Socket();
                    socket.connect(new InetSocketAddress(peer.ip, peer.port), 1000); // 1 sekunda timeout
                    PrintWriter out = new PrintWriter(socket.getOutputStream(), true);
                    out.println(encryptedMsg.toFileString());
                    socket.close();
                
                    System.out.println("Poruka uspješno isporučena korisniku: " + msg.to);
                    iterator.remove(); // Brišemo iz čekanja jer je poslana
                }
                 catch (IOException e) {
                // Peer još nije online, ostaje u listi za idući pokušaj
                }
            }
        }
    }
    // Sprremi u inbox   
    void saveInbox(Message msg) {
        writeToFile(inboxFile, msg);
    }
    // Spremi u sent
    void saveSent(Message msg) {
        writeToFile(sentFile, msg);
    }

    void writeToFile(File file, Message msg) {
        try (BufferedWriter writer = new BufferedWriter(
                new FileWriter(file, true))) {
            writer.write(msg.toFileString());
            writer.newLine();
        } catch (IOException e) {
            e.printStackTrace();
        }
    }


    // Klasa za podatke o peer-u
    static class PeerInfo {
        String ip;
        int port;

        PeerInfo(String ip, int port) {
            this.ip = ip;
            this.port = port;
        }
    }
    // Klasa za poruke
    static class Message {
        String from;
        String to;
        String text;
        String subject;
        String timestamp;

        Message(String from, String to, String subject, String text) {
            this.from = from;
            this.to = to;
            this.subject = subject;
            this.text = text;
            this.timestamp = LocalDateTime.now()
                    .format(DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm"));
        }
        
        String toFileString() {
            return from + "|" + to + "|" + timestamp + "|" + subject + "|" + text;
        }

        static Message fromString(String s) {
            String[] p = s.split("\\|", 5);
            Message m = new Message(p[0], p[1], p[3], p[4]);
            m.timestamp = p[2];
            return m;
        }
    }
}
