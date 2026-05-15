import java.util.Scanner;

public class Main {

    public static String lerAluno(Scanner sc) {
        System.out.print("Nome do aluno: ");
        return sc.nextLine();
    }

    public static double lerNotas(Scanner sc) {
        double soma = 0;

        for(int i = 1; i <= 3; i++) {
            System.out.print("Nota " + i + ": ");
            soma += sc.nextDouble();
        }

        sc.nextLine();
        return soma / 3;
    }

    public static String determinarSituacao(double media) {
        if(media >= 7) return "Aprovado";
        else if(media >= 5) return "Recuperação";
        else return "Reprovado";
    }

    public static void imprimirRelatorio(String nome, double media, String situacao) {
        System.out.println("Aluno: " + nome);
        System.out.println("Média: " + media);
        System.out.println("Situação: " + situacao);
        System.out.println("--------------------");
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        for(int i=0;i<5;i++){

            String nome = lerAluno(sc);
            double media = lerNotas(sc);
            String situacao = determinarSituacao(media);

            imprimirRelatorio(nome, media, situacao);
        }

        sc.close();
    }
}
