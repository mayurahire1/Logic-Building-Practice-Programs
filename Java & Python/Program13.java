// Calculate sum of digits of a number

import java.util.Scanner;

class Program13{
    public static int sumOfDigit(int n){
        int sum = 0;

        while(n > 0){
            int digit = n % 10;
            sum = sum + digit;
            n = n  / 10;
        }

        return sum;
    }
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter a number : ");
        int value = sc.nextInt();

        int sum  = sumOfDigit(value);

        System.out.println("Sum of digits : " + sum);

        sc.close();
    }
}