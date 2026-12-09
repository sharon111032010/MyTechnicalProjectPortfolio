package javanew;
import java.awt.*;
import java.awt.event.*;
public class BMI extends Frame implements ActionListener{
    Button btn1=new Button("開始計算");
    Button btn2=new Button("清除重算");
    Button btn3=new Button("關閉");

    Label lb=new Label();
    Label lb1=new Label("身高:");
    Label lb2=new Label("cm");
    Label lb3=new Label("體重:");
    Label lb4=new Label("kg:");
    Label lb5=new Label(" 你的BMI.");

    TextField tf1=new TextField("請輸入身高");
    TextField tf2=new TextField("請輸入體重");

    //Checkbox cb1 = new Checkbox("打勾勾");

    TextArea ta=new TextArea("文字方塊界面: ");

    public BMI(int x,int y,int w,int h,String title,Color color){
        setSize(w,h);
        setLocation(x,y);
        this.setTitle(title);
        this.setBackground(color);
        this.setVisible(true);
        setLayout(null);

        lb.setText(" BMI ");
        lb.setAlignment(Label.CENTER);
        lb.setSize(240,50);
        lb.setBackground(Color.yellow);
        lb.setLocation(50,50);
        lb.setFont(new Font("Nanum Brush Script",Font.PLAIN,20));

        btn1.setBounds(210,105,80,30);//開始
        btn2.setBounds(210,135,80,30);//清除
        btn3.setBounds(135,480,80,30);//關閉

        lb1.setBounds(50,105,40,30);//身高
        lb2.setBounds(190,105,25,25);//cm
        lb3.setBounds(50,135,50,30);//體重
        lb4.setBounds(190,135,25,25);//kg
        lb5.setBounds(140,200,70,25);//你的bmi

        tf1.setBounds(90,105,95,25);//文字輸入
        tf2.setBounds(90,135,95,25);//文字輸入

        ta.setBounds(70,230,200,250);//文字方塊介面
        ta.setEditable(false);


        //cb1.setBounds(20,250,90,30);

        //CheckboxGroup grp= new CheckboxGroup();
        //cb1.setCheckboxGroup(grp);
        //cb2.setCheckboxGroup(grp);


        add(tf1);
        add(tf2);

        add(ta);

        add(lb);
        add(lb1);
        add(lb2);
        add(lb3);
        add(lb4);
        add(lb5);

        add(btn1);
        add(btn2);
        add(btn3);

        //add(cb1);
        //add(cb2);
        
    }

        public void actionPerformed(ActionEvent e){
            Button btn=(Button)e.getSource();
            if(btn==btn2){
                tf1.setText("");
                tf2.setText("");
            }

            else if(btn==btn3){
                System.exit(0);
            }
            else if(btn==btn1){
                double n1=Double.parseDouble(tf1.getText());//身高
                double n2=Double.parseDouble(tf2.getText());//體重
                double sum =n2/((n1/100)*(n1/100));
                ta.append("\nＢＭＩ: ");
                String sum_S=String.format("%.2f",sum);
                ta.append(sum_S+"\n");
                if (sum<18.5)
                    ta.append("你的ＢＭＩ太小過輕拉～");
                else if(sum>18.5&&sum<22.5 )
                    ta.append("你的ＢＭＩ非常正常呀～～");
                else if(sum>22.5 )
                    ta.append("你的ＢＭＩ太大過重拉～～～");
                //String sum_s=sum;
                //double avg=sum/3.0;
                //String msg="國文"+n1+"英文"+n2+"數學"+n3+"總分"+sum+"平均"+avg+((avg>=60)?" 及格":" 不及格");
                //lb.setText(msg);
                //System.out.println(msg);
                //ta.append("總分："+sum+"平均："+avg+"\n");
                //ta.append((avg>=60)?"及格":"不及格");
            }

            
        }
} 


/********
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
**********/
    
