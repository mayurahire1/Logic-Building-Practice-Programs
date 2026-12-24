// Linear Search

import java.util.*;

class Program23{
    public static int LinearSearch(int Arr[], int key){
        
        for(int i = 0; i < Arr.length; i++){
            if(Arr[i] == key){
                return i;
            }
        }
        return -1;
    }
    public static void main(String A[]){
        Scanner sc = new Scanner(System.in);

        System.out.println("Enter no. of element : ");
        int n = sc.nextInt();

        int Arr[] = new int[n];

        System.out.println("Enter the elements : ");
        for(int i = 0; i < n; i++){
            Arr[i] = sc.nextInt();
        }

        System.out.println("Enter the number you want to search : ");
        int key = sc.nextInt();

        int idx = LinearSearch(Arr, key);

        if(idx != -1){
            System.out.println("Element found at position : " + (idx + 1));
        }else{
            System.out.println("Element not found");
        }
    }
}