// Check whether number is perfect or not

import java.util.*;

class Program7
{
    public static boolean isPerfect(int No)
    {
        int iSum = 0;

        for(int i = 1; i <= (No/2); i++)
        {
            if(No % i == 0)
            {
                iSum = iSum + i;
            }
        }

        if(No == iSum)
        {
            return true;
        }
        else
        {
            return false;
        }
    }
    public static void main(String A[])
    {
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter a number : ");
        int value = sc.nextInt();

        boolean result = isPerfect(value);

        if(result)
        {
            System.out.println("Number is perfect");
        }
        else
        {
            System.out.println("Number is not perfect");
        }
    }
}