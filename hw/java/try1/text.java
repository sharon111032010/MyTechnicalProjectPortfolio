public class text {
    public static void main(String[] args) {
        if (args.length != 1) throw new RuntimeException("input something");
        int h;
        try{
            h = Integer.parseInt(args[0]);
        }catch(Exception e){throw new RuntimeException("數字啊數字");}
        if (h < 0) {
            System.out.println("你停車負小時你厲害 可是我不讓你");
            return;
        }
        int total = Math.min(12,h)*40+Math.max(h-12,0)*30;
        System.out.printf("停車 %d 小時，應繳 %d 元%n", h,total);

    }
}
