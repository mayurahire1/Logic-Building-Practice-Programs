// Check whether number is prime or not

import java.util.*;

class Program9{
    public static boolean isPrime(int No){
        boolean Prime = true;

        for(int i = 2; i <= (No / 2); i++){
            if(No % i == 0){
                Prime = false;
                break;
            }
        }

        return Prime;

    }
    public static void main(String A[]){
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter a number: ");
        int value = sc.nextInt();

        boolean result = isPrime(value);

        if(result){
            System.out.println("Number is prime");
        }else{
            System.out.println("Number is not prime");
        }
    }
}