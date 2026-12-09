package javanew;
import java.awt.Color;
import java.awt.*;
public class calmain{
    public static void main(String [] list){
        cal frm=new cal(300,500,300,250,"新容器",new Color(201,201,201));

        //frm.btn4.setBackground(Color.blue);
        //frm.getBtnName(1);

        frm.btn1.addActionListener(frm);
        frm.btn2.addActionListener(frm);
        frm.btn3.addActionListener(frm);
        frm.btn4.addActionListener(frm);
        frm.btn5.addActionListener(frm);
        frm.btn6.addActionListener(frm);
        frm.btn7.addActionListener(frm);
        frm.btn8.addActionListener(frm);
        frm.btn9.addActionListener(frm);
        frm.btn0.addActionListener(frm);
        frm.btnAdd.addActionListener(frm);
        frm.btnDus.addActionListener(frm);
        frm.btnTake.addActionListener(frm);
        frm.btnDiv.addActionListener(frm);
        frm.btnEqual.addActionListener(frm);
        frm.btnEnd.addActionListener(frm);
        frm.btnDelete.addActionListener(frm);



    }
}
