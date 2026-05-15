class Produto {

    String nome;
    double preco;

}

public class Main {

    public static void aplicarDesconto(Produto p){

        System.out.println("Preço antes: " + p.preco);

        p.preco = p.preco * 0.9;

        System.out.println("Preço depois: " + p.preco);
    }

    public static void main(String[] args){

        Produto produto = new Produto();

        produto.nome = "Mouse";
        produto.preco = 100;

        aplicarDesconto(produto);

        System.out.println("Preço final no main: " + produto.preco);
    }
}
