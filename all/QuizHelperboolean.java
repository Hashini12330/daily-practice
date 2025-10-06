public class QuizHelperboolean {

    public static boolean checkAnswer(String correct, String userAnswer) {
        return correct.equalsIgnoreCase(userAnswer);
    }

    public static void showResult(boolean isCorrect) {
        if (isCorrect) {
            System.out.println("Correct!");
        } 
        else {
            System.out.println("Wrong answer.");
        }
    }

    public static void main(String[] args) {
        String correctAnswer = "Java";
        String userInput = "jaVa";

        boolean result = checkAnswer(correctAnswer, userInput);
        showResult(result);
    }
}
