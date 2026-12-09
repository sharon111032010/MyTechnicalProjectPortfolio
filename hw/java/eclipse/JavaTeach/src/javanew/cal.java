package javanew;
import java.awt.*;
import java.awt.event.*;
import java.awt.Color;
public class cal extends Frame implements ActionListener{
    Button btn1=new Button("1");
    Button btn2=new Button("2");
    Button btn3=new Button("3");
    Button btn4=new Button("4");
    Button btn5=new Button("5");
    Button btn6=new Button("6");
    Button btn7=new Button("7");
    Button btn8=new Button("8");
    Button btn9=new Button("9");
    Button btn0=new Button("0");
    Button btnAdd=new Button("+");
    Button btnDus=new Button("-");
    Button btnTake=new Button("*");
    Button btnDiv=new Button("/");
    Button btnEqual=new Button("=");
    Button btnEnd=new Button("end");
    Button btnDelete=new Button("刪除");

    Label lb=new Label("",Label.RIGHT);

    //TextArea ta=new TextArea("",10,10,TextArea.SCRDDLL_BARS_VERTICAL_ONLY);

    public cal(int x,int y,int w,int h,String title,Color color){
        setSize(w,h);
        setLocation(x,y);
        this.setTitle(title);
        this.setBackground(color);
        this.setVisible(true);
        setLayout(null);

        //ta.setText(" 大神 ");
        //ta.setAlignment(Label.CENTER);
        lb.setSize(200,50);
        lb.setBackground(new Color(245,245,245));
        lb.setLocation(50,60);

        btn1.setBounds(50,120,50,30);
        btn2.setBounds(100,120,50,30);
        btn3.setBounds(150,120,50,30);
        btn4.setBounds(50,150,50,30);
        btn5.setBounds(100,150,50,30);
        btn6.setBounds(150,150,50,30);
        btn7.setBounds(50,180,50,30);
        btn8.setBounds(100,180,50,30);
        btn9.setBounds(150,180,50,30);
        btn0.setBounds(100,210,50,30);
        
        btnAdd.setBounds(150,210,50,30);
        btnDus.setBounds(200,120,50,30);
        btnTake.setBounds(200,150,50,30);
        btnDiv.setBounds(200,180,50,30);
        btnEqual.setBounds(200,210,50,30);
        btnEnd.setBounds(125,235,50,30);
        btnDelete.setBounds(50,210,50,30);

        //ta.setBounds(70,290,165,200);
        //https://tw.yahoo.comta.setEditable(false);

        add(lb);

        add(btn1);
        add(btn2);
        add(btn3);
        add(btn4);
        add(btn5);
        add(btn6);
        add(btn7);
        add(btn8);
        add(btn9);
        add(btn0);
        
        add(btnAdd);
        add(btnDus);
        add(btnTake);
        add(btnDiv);
        add(btnEqual);
        add(btnEnd);
        add(btnDelete);
        
    }


        public void actionPerformed(ActionEvent e){
            Button btn=(Button)e.getSource();
            if(btn==btn1){
                //String s1=ta.getText();
                lb.setText(lb.getText()+"1");
                btn0.setEnabled(true);
            }else if(btn==btn2){
                lb.setText(lb.getText()+"2");
                btn0.setEnabled(true);
            }else if(btn==btn3){
                lb.setText(lb.getText()+"3");
                btn0.setEnabled(true);
            }else if(btn==btn4){
                lb.setText(lb.getText()+"4");
                btn0.setEnabled(true);
                
            }else if(btn==btn5){
                lb.setText(lb.getText()+"5");
                btn0.setEnabled(true);
                
            }else if(btn==btn6){
                lb.setText(lb.getText()+"6");
                btn0.setEnabled(true);
                
            }else if(btn==btn7){
                lb.setText(lb.getText()+"7");
                btn0.setEnabled(true);
                
            }else if(btn==btn8){
                lb.setText(lb.getText()+"8");
                btn0.setEnabled(true);
                
            }else if(btn==btn9){
                lb.setText(lb.getText()+"9");
                btn0.setEnabled(true);
                
            }else if(btn==btn0){
                lb.setText(lb.getText()+"0");
                
            }else if(btn==btnAdd){
                    lb.setText(lb.getText()+"+");
                    btnDus.setEnabled(false);
                    btnTake.setEnabled(false);
                    btnDiv.setEnabled(false);
                    btnAdd.setEnabled(false);

            }else if(btn==btnDus){
                    lb.setText(lb.getText()+"-");
                    btnTake.setEnabled(false);
                    btnDiv.setEnabled(false);
                    btnAdd.setEnabled(false);
            }else if(btn==btnTake){
                    lb.setText(lb.getText()+"*");
                    btnTake.setEnabled(false);
                    btnDus.setEnabled(false);
                    btnAdd.setEnabled(false);
                    btnDiv.setEnabled(false);
            }else if(btn==btnDiv){
                    lb.setText(lb.getText()+"/");
                    btn0.setEnabled(false);
                    btnDus.setEnabled(false);
                    btnTake.setEnabled(false);
                    btnAdd.setEnabled(false);
                    btnDiv.setEnabled(false);
            }else if(btn==btnEnd){
                System.exit(0);
            /*}else if(btn==btn){
                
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
                */

            }else if(btn==btnDelete){
                lb.setText("");

            }else if(btn==btnEqual){
                if(lb.getText().indexOf("*")!=-1){
                int i1 = Integer.parseInt(lb.getText().substring(0,lb.getText().indexOf("*")));
                int i2 = Integer.parseInt(lb.getText().substring((lb.getText().indexOf("*"))+1,(lb.getText().length())));
                int sum=i1*i2;
                String sum_1= Integer.toString(sum);
                lb.setText(sum_1);
                }
                if(lb.getText().indexOf("/")!=-1){
                int i1 = Integer.parseInt(lb.getText().substring(0,lb.getText().indexOf("/")));
                int i2 = Integer.parseInt(lb.getText().substring((lb.getText().indexOf("/"))+1,(lb.getText().length())));
                int sum=i1/i2;
                String sum_1= Integer.toString(sum);
                lb.setText(sum_1);
                btn0.setEnabled(true);
                }
                if(lb.getText().indexOf("+")!=-1){
                //StringUtils.substringBefore(lb.setText,"+"); 
                //String s1=lb.setText();
                //int a = s1.indexOf("+");
                //lb.setText(lb.getText()+"=");
                //if((lb.getText().substring(0,lb.getText().indexOf("+")))!=-1){
                //System.out.println(lb.getText().substring(0,lb.getText().indexOf("+")));
                
                //String str=lb.getText();
                
                //System.out.println(lb.getText().indexOf("+")); 
                //System.out.println(s1);
                //System.out.println((lb.getText().length())-1);
                //System.out.println(s2);
                int i1 = Integer.parseInt(lb.getText().substring(0,lb.getText().indexOf("+")));
                System.out.println(i1);
                int i2 = Integer.parseInt(lb.getText().substring((lb.getText().indexOf("+"))+1,(lb.getText().length())));
                //String s3= Integer.toString(i1);
                //String s4= Integer.toString(i2);
                System.out.println(i2);
                int sum=i1+i2;
                String sum_1= Integer.toString(sum);
                lb.setText(sum_1);
                }//if +
                
                if(lb.getText().indexOf("-")!=-1){
                int i1 = Integer.parseInt(lb.getText().substring(0,lb.getText().indexOf("-")));
                int i2 = Integer.parseInt(lb.getText().substring((lb.getText().indexOf("-"))+1,(lb.getText().length())));
                int sum=i1-i2;
                String sum_1= Integer.toString(sum);
                lb.setText(sum_1);
                }
                    btnAdd.setEnabled(true);
                    btnDus.setEnabled(true);
                    btnTake.setEnabled(true);
                    btnDiv.setEnabled(true);
                    btn0.setEnabled(true);

            }
        }
} 

