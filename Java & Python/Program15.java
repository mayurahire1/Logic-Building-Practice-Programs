// Reverse a number

import java.util.Scanner;

class Program15{
    public static int reverseNumber(int n){
        int rev = 0;

        while(n > 0){
            int digit = n % 10;
            rev = (rev * 10) + digit;
            n = n / 10;
        }
        return rev;
    }
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter a number : ");
        int value = sc.nextInt();

        int reversedNum = reverseNumber(value);

        System.out.println("Reversed Number is : " + reversedNum);

        sc.close();
    }
}