import java.io.BufferedReader;
import java.io.InputStreamReader;

public class RunPythonFromJava {
    public static void main(String[] args) {
        try {
            String pythonScript = "wrapper.py";

            ProcessBuilder processBuilder = new ProcessBuilder("python", "-u", pythonScript)
                    .redirectOutput(ProcessBuilder.Redirect.PIPE);
            Process process = processBuilder.start();

            new Thread(() -> {
                try {
                    Thread.sleep(2000L);
                    process.getOutputStream().write("exit\n".getBytes());
                    process.getOutputStream().flush();
                } catch (Exception e) {
                    throw new RuntimeException(e);
                }
            }).start();

            BufferedReader reader = new BufferedReader(new InputStreamReader(process.getInputStream()));
            String line;
            while ((line = reader.readLine()) != null) {
                System.out.println(line);
            }

            int exitCode = process.waitFor();
            System.out.println("Exited with code: " + exitCode);

        } catch (Exception e) {
            e.printStackTrace();
        }
    }
}
