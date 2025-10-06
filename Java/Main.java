import java.util.Scanner;

public class Main{
    public static void main(String[] args){
        
        //this is my first java program
        System.out.println("I like pizza");

        //My age
        int age = 25;
        System.out.println(age);

        //substraction
        int a = 5;
        int b = 6;
        System.out.println(a+b);

        //Divides
        int c = 8;
        int d = 2;
        System.out.println(c/d);

        //Double
        double e = 2.5;
        int f = 2;
        System.out.println(e/f);

        //Year and age
        int year = 2025;
        age = 25;
        System.out.println("I am " + age + " on "+year+". I am so proud of me. ");

        //char
        Character character = 'H';  // Wrapper class
        System.out.println(character);
        System.out.println(character.getClass());  // Output: class java.lang.Character

        //boolean
        boolean isStudent = false;
        boolean forSale = false;
        boolean isOnline = true;
        System.out.println(forSale);
        if(isStudent){
            System.out.println("You are a student");
        }
        else{
            System.out.println("You are not a student");
        }
        if(forSale){
            System.out.println("We have a sale");
        }
        else{
            System.out.println("We haven't sale");
        }

        //String
        String name = "Hello Kamal";
        String food ="Banana";
        System.out.println(name+" Your favorte food is "+food);


        //User input
        Scanner scanner = new Scanner(System.in);

        System.out.print("Enter Your Name: ");
        String name1 = scanner.nextLine();

        System.out.print("Enter your age: ");
        int agee = scanner.nextInt();
        
        System.out.print("Enter your gpa: ");
        double gpa = scanner.nextDouble();

        System.out.print("Are you a student? True / False: ");
        boolean Student = scanner.nextBoolean();                


        
        System.out.println("Hello "+name1);
        System.out.println("You are "+ agee +"years old");
        System.out.println("Your gpa is "+gpa);
        System.out.println("Student: "+Student);        

        if(Student){
            System.out.println("You are enrolled as a student.");

        }  
        else{
            System.out.println("You are not enrolled.");
        }  

        // user input 4
        System.out.println("What is your gpa? ");
        scanner.nextBoolean();



        scanner.close(); 
    }

}




        

    

