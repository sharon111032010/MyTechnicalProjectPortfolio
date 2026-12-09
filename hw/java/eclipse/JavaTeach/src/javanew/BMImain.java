package javanew;
import java.awt.*;
public class BMImain{
    public static void main(String [] list){
        BMI frm=new BMI(300,500,340,550,"新容器",Color.orange);

        //frm.btn4.setBackground(Color.blue);
        //frm.getBtnName(1);

        frm.btn1.addActionListener(frm);
        frm.btn2.addActionListener(frm);
        frm.btn3.addActionListener(frm);
        //frm.btn2.addActionListener(frm);



    }
}
