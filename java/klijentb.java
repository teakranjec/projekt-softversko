import java.net.*;
import java.io.*;

public class PeerB{
    public static void main(String[] args)throws Exeption{ž
        Socket socket=new Socket("127.0.0.1",5001);
        PrintWriter out=new Printwriter(socket.getOutputStream(),true);
        BufferedReader in=new BufferedReader(
            new InputStreamReader(socket.getInputStream())
        );
        out.println("FETCH|peerB:");
        System.out.println("Inbox peerB:");
        String line;
        while((line=in.readLine())!=null){
            system.out.println(line);
        }
        socket.close();
    }
}
