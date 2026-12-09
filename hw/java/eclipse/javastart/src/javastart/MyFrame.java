package javastart;

import java.awt.*;
import java.awt.event.*;
public class MyFrame extends Frame implements ActionListener{
    Button btn1=new Button("紅色");
    Button btn2=new Button("綠色");
    Button btn3=new Button("藍色");
    Button btn4=new Button("結束");
    Button btn5=new Button("計算");
    Button btn6=new Button("清除");
    Button btn7=new Button("刪除紀錄");

    Label lb=new Label();
    Label lb1=new Label("國文:");
    Label lb2=new Label("英文:");
    Label lb3=new Label("數學:");

    TextField tf1=new TextField();
    TextField tf2=new TextField();
    TextField tf3=new TextField();

    Checkbox cb1 = new Checkbox("加權：10");
    Checkbox cb2 = new Checkbox("加權：1",true);
    Checkbox cb3 = new Checkbox("加權：5");

    TextArea ta=new TextArea("成績計算如下：\n",10,10,TextArea.SCROLLBARS_VERTICAL_ONLY);

    public MyFrame(int x,int y,int w,int h,String title,Color color){
        setSize(w,h);
        setLocation(x,y);
        this.setTitle(title);
        this.setBackground(color);
        this.setVisible(true);
        setLayout(null);

        lb.setText(" 大神 ");
        lb.setAlignment(Label.CENTER);
        lb.setSize(200,50);
        lb.setBackground(Color.yellow);
        lb.setLocation(50,50);

        btn1.setBounds(50,110,50,30);
        btn2.setBounds(100,110,50,30);
        btn3.setBounds(150,110,50,30);
        btn4.setBounds(200,110,50,30);

        lb1.setBounds(50,145,50,30);
        lb2.setBounds(50,175,50,30);
        lb3.setBounds(50,205,50,30);

        tf1.setBounds(100,150,100,25);
        tf2.setBounds(100,180,100,25);
        tf3.setBounds(100,210,100,25);

        ta.setBounds(70,290,165,200);
        ta.setEditable(false);

        btn7.setBounds(200,490,100,30);

        btn5.setBounds(200,160,50,30);
        btn6.setBounds(200,190,50,30);

        cb1.setBounds(20,250,90,30);
        cb2.setBounds(110,250,95,30);
        cb3.setBounds(200,250,90,30);

        CheckboxGroup grp= new CheckboxGroup();
        cb1.setCheckboxGroup(grp);
        cb2.setCheckboxGroup(grp);
        cb3.setCheckboxGroup(grp);

        add(btn5);
        add(btn6);

        add(tf1);
        add(tf2);
        add(tf3);

        add(ta);

        add(lb);
        add(lb1);
        add(lb2);
        add(lb3);

        add(btn1);
        add(btn2);
        add(btn3);
        add(btn4);

        add(cb1);
        add(cb2);
        add(cb3);
        
        add(btn7);
    }

    public void getBtnName(int index) {
            switch (index) {
            case 1:
                System.out.println(btn1.getLabel());
                break;
            case 2:
                System.out.println(btn2.getLabel());
                break;
            case 3:
                System.out.println(btn3.getLabel());
                break;
            case 4:
                System.out.println(btn4.getLabel());
                break;
            }
        }
        public void actionPerformed(ActionEvent e){
            Button btn=(Button)e.getSource();
            if(btn==btn1){
                lb.setBackground(Color.red);
                lb.setText(btn1.getLabel());
            }else if(btn==btn2){
                lb.setBackground(Color.green);
                lb.setText(btn2.getLabel());
            }else if(btn==btn3){
                lb.setBackground(Color.blue);
                lb.setText(btn3.getLabel());
            }else if(btn==btn4){
                lb.setBackground( Color.blue);
                lb.setText(btn4.getLabel());
                System.exit(0);
            }else if(btn==btn5){
                String s2= tf2.getText();
                String s3= tf3.getText();
                int n1=Integer.parseInt(tf1.getText());
                int n2=Integer.parseInt(s2);
                int n3=Integer.parseInt(s3);
                int sum =n1+n2+n3;
                double avg=sum/3.0;
                String msg="國文"+n1+"英文"+n2+"數學"+n3+"總分"+sum+"平均"+avg+((avg>=60)?" 及格":" 不及格");
                //lb.setText(msg);
                System.out.println(msg);
                ta.append("國文"+n1+"英文"+n2+"數學"+n3+"\n");
                ta.append("總分："+sum+"平均："+avg+"\n");
                ta.append((avg>=60)?"及格":"不及格");

            }else if(btn==btn6){
                tf1.setText("");
                tf2.setText("");
                tf3.setText("");
            }else if(btn==btn7){
                ta.setText("成績計算如下：");
            }
        }
} 
