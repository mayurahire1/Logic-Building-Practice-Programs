// Count number of digits of a number

import java.util.*;

class Program11{
    public static int countDigits(int no){
        int cnt = 0;

        while(no > 0){
            cnt++;
            no /= 10;
        }

        return cnt;
    }
    public static void main(String A[]){
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter a number : ");
        int value = sc.nextInt();

        int count = countDigits(value);

        System.out.println("No. of digits: " + count);
    }
}