import java.util.Scanner;

public class One {
    public static void main(String[] args) {
        
        //String
        String name = "Kamal";
        System.out.println("Hello "+name);

        //boolean
        boolean isStudent = false;
        boolean forSale = false;

        if(isStudent){
            System.out.println("You are the student. ");
        }
        else{
            System.out.println("You are not a student.");
        }

        // User input
        Scanner scanner = new Scanner(System.in);
        System.out.print("Enter your name: ");
        scanner.nextLine();

        
        //Double
        double gpa = 2.5;
        System.out.println("You are gpa is "+gpa);

        //user input
        
        System.out.print("Are you a student? True/False: ");
        boolean Student = scanner.nextBoolean();
        scanner.nextLine();

        if(Student){
            System.out.println("You are enrolled as a student.");
        }
        else{
            System.out.println("You are not enrolled.");
        }

        // Integer
        int a = 5;
        double b = 4.56;
        System.out.printf("%.2f\n", a + b); 

        //user input 3
        System.out.println("What is your age: ");
        int agee = scanner.nextInt();
        scanner.nextLine();

        System.out.println("Your age is "+agee);

        
       




        



        scanner.close();        
    }
}
