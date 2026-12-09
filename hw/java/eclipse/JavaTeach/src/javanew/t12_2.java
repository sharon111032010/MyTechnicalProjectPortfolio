package javanew;
import java.awt.*;
public class t12_2{
    public static void main(String [] list){
        MyFrame frm=new MyFrame(300,500,300,550,"新容器",Color.orange);

        //frm.btn4.setBackground(Color.blue);
        //frm.getBtnName(1);

        frm.btn1.addActionListener(frm);
        frm.btn2.addActionListener(frm);
        frm.btn3.addActionListener(frm);
        frm.btn4.addActionListener(frm);
        frm.btn5.addActionListener(frm);
        frm.btn6.addActionListener(frm);
        frm.btn7.addActionListener(frm);



    }
}
