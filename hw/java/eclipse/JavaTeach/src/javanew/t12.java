package javanew;
import java.awt.*;
public class t12{
    public static void main(String [] list){
        Frame frm = new Frame();
        frm.setVisible(true);
        frm.setTitle("巨匠電腦");
        frm.setSize(300,300);
        frm.setLocation(900,300);
        frm.setBackground(Color.PINK);
        frm.setLayout(null);

        Label lb =new Label();
        lb.setText("杜著教學");
        lb.setAlignment(Label.CENTER);
        lb.setBackground(Color.YELLOW);
        lb.setSize(200,50);
        lb.setLocation(50,50);

        Button btn1=new Button();
        btn1.setLabel("紅色");
        btn1.setSize(50,30);
        btn1.setLocation(50,50+50+10);

        Button btn2=new Button();
        btn2.setLabel("藍色");
        btn2.setBounds(100,110,50,30);

        Button btn3=new Button();
        btn3.setLabel("綠色");
        btn3.setBounds(150,110,50,30);

        Button btnleave=new Button();
        btnleave.setLabel("離開");
        btnleave.setBounds(200,110,50,30);

        frm.add(lb);
        frm.add(btn1);
        frm.add(btn2);
        frm.add(btn3);
        frm.add(btnleave);
        
        MyFrame frm1=new MyFrame(300,500,300,300,"新容器",Color.orange);

    }
}

