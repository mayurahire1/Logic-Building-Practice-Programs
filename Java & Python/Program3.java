// Find factors of a number

import java.util.*;

class Program3
{
    public static void findFactors(int iNo)
    {
        for(int i = 1; i <= (iNo /2); i++)
        {
            if(iNo % i == 0)
            {
                System.out.println(i);
            }
        }
    }
    public static void main(String A[])
    {
        Scanner sc = new Scanner(System.in);

        int iValue = 0;

        System.out.println("Enter a number : ");
        iValue = sc.nextInt();

        findFactors(iValue);

        sc.close();
    }

}