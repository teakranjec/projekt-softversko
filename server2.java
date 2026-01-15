import java.net.*;
import java.io.*;

public class Server{
    public static void main(String[] args) throws Exception{
        ServerSocet serverSocet = new ServerSocet(5001);
        System.out.println("Java mail server sluša na portu 5001");
        new File("inbox").mkdr();
        while(true){
            Socket socket=serverSocket.accept();
            BufferedReader in =new BufferedReader(
                new InputStreamReader(socket.getInputStream())
            );
            PrintWriter out=new PrintWriter(socket.getOutputStream(),true);
            String data=in.readLine();
            if(data==null){
                socket.close();
                continue;
            }
            String[] parts=data.split("\\|",3);
            String command=parts[0];

            if(command.eqzals("SEND")){
                String recipient=parts[1];
                String message=parts[2];
                BufferedWriter writer=new BufferedWriter(
                    new FileWriter("inbox/"+recipient+".txt",true)
                );
                writer.write(message);
                writer.newLine();
                writer.close();
                out.println("OK: Poruka spremljena");
            }
            else if(command.equals("FETCH")){
                String user=parts[1];
                File inboxFile=new File("inbox/"+user+".txt");
                if(inboxFile.exists()){
                    BufferReader reader=new BufferedReader(
                        new FileReader(inboxFile)
                    );
                    String line;
                    while((line=reader.readLine())!=null){
                        out.println(line);
                    }
                    reader.close();
                    inboxFile.delete();
                }else{
                    out.println("Nema novih poruka");

                }
                
            }
            socket.close();
        }
    } 
}




        
