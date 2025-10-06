import java.util.Scanner;

public class Two {
    public static int nn(int a, int c) {
        return a + c;
    }
    public static double divide(int a, int b) {
    if (b == 0) {
        System.out.println("Cannot divide by zero.");
        return 0;
    }
    return (double) a / b;
}

    
    public static void main(String[] args){

        //user input 1
        Scanner scanner = new Scanner(System.in);
        System.out.print("Enter your name: ");
        String name = scanner.nextLine();
        
        System.out.println("Hello "+ name+" how are you.");
        
        //boolean
        System.out.println("Are you a student: True/False");
        boolean Student = scanner.nextBoolean();
        scanner.nextLine();

        if(Student){
            System.out.println("You are enrolled as a student");
        }
        else{
            System.out.println("You are not enrolled");
        }
        
        // user age
        System.out.println("Enter your age:");
        
        int Age = scanner.nextInt();
        scanner.nextLine();

        System.out.println("You are "+ Age+"years old.");



        int add = nn(5, 3);
        System.out.println("The sum is: " + add);

        System.out.println(divide(10, 2));

        System.out.println(nn(3, 5));




        
        








        
        
        scanner.close();
        
        
    }
    
}
