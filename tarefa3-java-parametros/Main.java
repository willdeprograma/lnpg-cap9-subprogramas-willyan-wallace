public class Main {

    public static void alterarNumero(int x){
        System.out.println("Dentro do método (antes): " + x);

        x = 50;

        System.out.println("Dentro do método (depois): " + x);
    }

    public static void main(String[] args){

        int numero = 10;

        System.out.println("Antes da chamada: " + numero);

        alterarNumero(numero);

        System.out.println("Depois da chamada: " + numero);
    }
}
