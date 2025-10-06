import java.util.Scanner;

public class Calculator {
    
    //Addition
    public static int add(int a, int b) {
        return a + b;
    }

    //Substract
    public static int substract(int a, int b){
        return a - b;
    }

    //Multiplication
    public static int multiplication(int a, int b){
        return a * b;        
    }
    
    //Divide
    public static double divide(int a, int b){
        if(b == 0){
            System.out.println("Cannot divide by zero");
            return  0;
        }
        return a / b;

    }

    //Main methord
    public static void main(String[] args){

        System.out.println("Add: "+add(2,3));
        System.out.println("substract: "+substract(8,2));
        System.out.println("Divide: "+divide(8,0));

    
























    }

}
