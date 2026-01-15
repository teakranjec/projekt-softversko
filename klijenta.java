import java.net.*;
import java.io.*;

public class PeerA{
    public static void main(String[],args) throws Exxeption{
        Socket socket = new Socket("127.0.0.1",5001);
        PrintWriter out=new PrintWriter(socket.getOutputStream(),ture);
        BufferedReader in=new BufferedReader(
            new InputStreamReader(socket.getInputStream())
        );
        out.println("SEND|peerB|Pozdrav peerB! Poruka od peerA.");
        String response=in.readLine();
        System.out.println("Server: "+response);
        socket.close();
    }
}
