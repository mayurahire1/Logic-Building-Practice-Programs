// count even numbers from an array

import java.util.Scanner;

class Program21{
    public static int countEven(int Arr[]){
        int cnt = 0;

        for(int i = 0; i < Arr.length; i++){
            if(Arr[i] % 2 == 0){
                cnt++;
            }
        }
        return cnt;
    }
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter no. of elemets : ");
        int n = sc.nextInt();

        int Arr[] = new int[n];

        System.out.println("ENter the elements : ");
        for(int i = 0; i < Arr.length; i++){
            Arr[i] = sc.nextInt();
        }

        int even = countEven(Arr);
        
        System.out.println("Number of even elements : " + even);

        sc.close();
    }

}