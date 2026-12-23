// Sum of Array Elements

import java.util.Scanner;

class Program19{
    public static int Summation(int Arr[]){
        int sum = 0;

        for(int i = 0; i < Arr.length; i++){
            sum = sum + Arr[i];
        }

        return sum;
    }
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter no. of elements : ");
        int n = sc.nextInt();

        int Arr[] = new int[n];

        System.out.println("Enter array elemets : ");
        for(int i = 0; i < Arr.length; i++){
            Arr[i] = sc.nextInt();
        }

        int sum = Summation(Arr);

        System.out.println("Sum of array elemets is : " + sum);

        sc.close();
    }
}