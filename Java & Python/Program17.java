// Check whether number is Palindrome or not

import java.util.Scanner;

class Program17{
    public static boolean isPalindrome(int n){
        int rev = 0;
        int temp = n;
        
        while(temp > 0){
            int digit = temp % 10;
            rev = rev * 10 + digit;
            temp = temp / 10;
        }

        return n == rev;
    }

    public static void main(String A[]){
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter a number : ");
        int value = sc.nextInt();

        boolean isPal = isPalindrome(value);

        if(isPal){
            System.out.println("Number is palindrome");
        }
        else{
            System.out.println("Number is not palindrome");
        }

        sc.close();
    }
}