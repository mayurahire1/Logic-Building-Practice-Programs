// Sum of factors of a number

import java.util.Scanner;

class Program5 {
    public static int sumOfFactors(int iNo) {
        int iSum = 0;

        for (int i = 1; i < (iNo / 2); i++) {
            if (iNo % i == 0) {
                iSum = iSum + i;
            }
        }
        return iSum;
    }

    public static void main() {
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter a number : ");
        int iValue = sc.nextInt();

        int iSum = sumOfFactors(iValue);

        System.out.println("Sum of factors : " + iSum);

        sc.close();
    }
}