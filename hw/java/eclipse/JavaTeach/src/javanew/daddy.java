package javanew;
class daddy{
    int house =3;
    int car=5;
    int money=33333333;
    daddy(){
        System.out.println("0.我超有錢der");
    }//建構元-0
    daddy(int j,int i,int o){
        System.out.println("1.建構元");
        house=j;
        money=o;
        car=i;
    }//建構元-1
    void movie(){
        System.out.println("觀察動物");
    }//電影
    void host(){
        System.out.println("哈哈～ ~~~~~~~~~~");
    }//主持
    
}//daddy

class son extends daddy{
    int computer =1;
    void kidding(){
        System.out.println("嗨嗨～ ~~~~~");
    }//開玩笑
}//兒子

