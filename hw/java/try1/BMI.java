package Tool;
//jefpan 2022/9/7, first
import java.awt.*;
import java.awt.event.*;
public class BMI extends Frame implements ActionListener{

	Label lb1 = new Label("請輸入身高(cm)");
	Label lb2 = new Label("請輸入體重(kg)");
	
	TextField tf1 = new TextField();
	TextField tf2 = new TextField();
	
	public Button btn1 = new Button("Calculate");
	public Button btn2 = new Button("Delete");
	
	TextArea ta = new TextArea("BMI計算如下:\n",10,10,TextArea.SCROLLBARS_VERTICAL_ONLY);
	public BMI(){
		setBounds(100,100,500,400);
		setTitle("BMI開始計算~~");
		setVisible(true);
		setLayout(null);
		
		
		lb1.setBounds(50, 50, 90, 30);
		lb2.setBounds(50,110,90,30);
		
		tf1.setBounds(150, 50, 150, 30);
		tf2.setBounds(150, 110, 150, 30);
		
		btn1.setBounds(350, 50, 70, 30);
		btn2.setBounds(350,110,70,30);
		
		ta.setBounds(50,150,420,200);
		ta.setEditable(false);
		
		add(lb1);
		add(lb2);
		add(tf1);
		add(tf2);
		add(btn1);
		add(btn2);
		add(ta);
	}
	@Override
	public void actionPerformed(ActionEvent e) {
		// TODO Auto-generated method stub
		Button btn = (Button)e.getSource();
		
		if(btn==btn1){
			double num1 = (Double.parseDouble(tf1.getText()))/100;
			int num2 = Integer.parseInt(tf2.getText());
			String msg;
			double result = num2/(num1*num1);
			
			if(result>=24)
				msg="過重";
			else if(result>=18.5)
				msg="正常";	
			else 
				msg="過輕";
			ta.append("您的BMI是:"+Double.toString(result));
			ta.append("\n"+"您的體重:"+msg);
		}else if(btn == btn2){
			tf1.setText("");
			tf2.setText("");
		}
	}
    

    

}